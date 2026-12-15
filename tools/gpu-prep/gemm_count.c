// LD_PRELOAD interposer: counts dgemm_ calls, flops and time by size bucket and shape.
// Lock-free: one table per OpenMP thread (thread number < MAXT), merged at report time.
// Build with plain gcc, NOT the Cray cc wrapper (that pulls in darshan, MPI, CUDA):
//   /usr/bin/gcc -O2 -fPIC -shared -fopenmp -o libgemmcount.so gemm_count.c -ldl
// Output: $GEMMCOUNT_OUT (default stderr) at exit and every 60 s (written by thread 0).
#define _GNU_SOURCE
#include <dlfcn.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <omp.h>

typedef void (*dgemm_t)(const char*, const char*, const int*, const int*, const int*,
  const double*, const double*, const int*, const double*, const int*,
  const double*, double*, const int*);
static dgemm_t real_dgemm = 0;

#define NB 16
#define HS 2048
#define MAXT 260
typedef struct {
  double t_b[NB], fl_b[NB], t_par[NB]; long n_b[NB], n_par[NB];
  int hk[HS][3]; long hn[HS]; double ht[HS];
  char pad[64];
} tstat_t;
static tstat_t* S = 0;
static double last_dump = 0;
static void report(void);

static double now(){ struct timespec ts; clock_gettime(CLOCK_MONOTONIC,&ts); return ts.tv_sec+1e-9*ts.tv_nsec; }

__attribute__((constructor)) static void init(void){ S = (tstat_t*)calloc(MAXT, sizeof(tstat_t)); }

void dgemm_(const char* ta, const char* tb, const int* m, const int* n, const int* k,
  const double* al, const double* A, const int* lda, const double* B, const int* ldb,
  const double* be, double* C, const int* ldc) {
  if (!real_dgemm) real_dgemm = (dgemm_t)dlsym(RTLD_NEXT, "dgemm_");
  double t0 = now();
  real_dgemm(ta,tb,m,n,k,al,A,lda,B,ldb,be,C,ldc);
  double dt = now()-t0;
  int tid = omp_get_thread_num(); if (tid >= MAXT-1) tid = MAXT-1;   // last slot may race; only for >259 threads
  tstat_t* s = &S[tid];
  int mx = *m; if (*n>mx) mx=*n; if (*k>mx) mx=*k;
  int b = 0; while ((1<<(b+1)) <= mx && b<NB-1) b++;
  s->t_b[b]+=dt; s->fl_b[b]+=2.0*(double)(*m)*(double)(*n)*(double)(*k); s->n_b[b]++;
  if (omp_in_parallel()) { s->t_par[b]+=dt; s->n_par[b]++; }
  unsigned h = ((unsigned)(*m)*73856093u ^ (unsigned)(*n)*19349663u ^ (unsigned)(*k)*83492791u) % HS;
  for (int p=0;p<64;p++){ int q=(h+p)%HS;
    if (s->hn[q]==0){ s->hk[q][0]=*m; s->hk[q][1]=*n; s->hk[q][2]=*k; }
    if (s->hk[q][0]==*m && s->hk[q][1]==*n && s->hk[q][2]==*k){ s->hn[q]++; s->ht[q]+=dt; break; } }
  if (tid==0 && !omp_in_parallel()) { double tn=t0+dt; if (last_dump==0) last_dump=tn; if (tn-last_dump>60){ last_dump=tn; report(); } }
}

__attribute__((destructor)) static void report_at_exit(void){ report(); }

#define TS 8192
static void report(void){
  if (!S) return;
  double t_b[NB]={0}, fl_b[NB]={0}, t_par[NB]={0}; long n_b[NB]={0}, n_par[NB]={0};
  static int gk[TS][3]; static long gn[TS]; static double gt[TS]; static char taken[TS];
  memset(gn,0,sizeof gn); memset(gt,0,sizeof gt); memset(taken,0,sizeof taken);
  for (int t=0;t<MAXT;t++){ tstat_t* s=&S[t];
    for (int b=0;b<NB;b++){ t_b[b]+=s->t_b[b]; fl_b[b]+=s->fl_b[b]; t_par[b]+=s->t_par[b]; n_b[b]+=s->n_b[b]; n_par[b]+=s->n_par[b]; }
    for (int q=0;q<HS;q++) if (s->hn[q]>0) {
      unsigned h = ((unsigned)s->hk[q][0]*73856093u ^ (unsigned)s->hk[q][1]*19349663u ^ (unsigned)s->hk[q][2]*83492791u) % TS;
      for (int p=0;p<TS;p++){ int r=(h+p)%TS;
        if (gn[r]==0){ gk[r][0]=s->hk[q][0]; gk[r][1]=s->hk[q][1]; gk[r][2]=s->hk[q][2]; }
        if (gk[r][0]==s->hk[q][0] && gk[r][1]==s->hk[q][1] && gk[r][2]==s->hk[q][2]){ gn[r]+=s->hn[q]; gt[r]+=s->ht[q]; break; } } } }
  double T=0,F=0; long N=0; for(int b=0;b<NB;b++){T+=t_b[b];F+=fl_b[b];N+=n_b[b];}
  if (N==0) return;   // wrapper processes (/usr/bin/time) that never call dgemm write nothing
  const char* fn = getenv("GEMMCOUNT_OUT"); FILE* f = fn? fopen(fn,"w"): stderr; if(!f) f=stderr;
  fprintf(f,"# dgemm summary: calls=%ld  sum_thread_time=%.3f s  flops=%.4e\n",N,T,F);
  fprintf(f,"# bucket(maxdim) calls  sum_time_s  GFlop  GF/s_per_call  calls_in_omp_parallel time_in_omp_parallel\n");
  for(int b=0;b<NB;b++) if(n_b[b]) fprintf(f,"%5d-%-6d %10ld %10.3f %10.2f %8.2f %10ld %10.3f\n",1<<b,(1<<(b+1))-1,n_b[b],t_b[b],fl_b[b]*1e-9,t_b[b]>0?fl_b[b]*1e-9/t_b[b]:0,n_par[b],t_par[b]);
  fprintf(f,"# top shapes by time: m n k calls time_s\n");
  for(int r=0;r<40;r++){ int best=-1; for(int q=0;q<TS;q++) if(gn[q]>0 && !taken[q] && (best<0||gt[q]>gt[best])) best=q;
    if(best<0) break; fprintf(f,"%6d %6d %6d %10ld %10.3f\n",gk[best][0],gk[best][1],gk[best][2],gn[best],gt[best]); taken[best]=1; }
  if (f!=stderr) fclose(f);
}

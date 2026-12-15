// LD_PRELOAD interposer: counts dgemm_ calls, flops and time by size bucket.
// Build with plain gcc, NOT the Cray cc wrapper (that pulls in darshan, MPI, CUDA and distorts timings):
//        /usr/bin/gcc -O2 -fPIC -shared -o libgemmcount.so gemm_count.c -ldl -fopenmp
// Output: summary on stderr at exit (or to $GEMMCOUNT_OUT).
#define _GNU_SOURCE
#include <dlfcn.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <omp.h>
#include <math.h>

typedef void (*dgemm_t)(const char*, const char*, const int*, const int*, const int*,
  const double*, const double*, const int*, const double*, const int*,
  const double*, double*, const int*);
static dgemm_t real_dgemm = 0;

#define NB 16   // bucket by log2(max(m,n,k))
static double t_b[NB], fl_b[NB]; static long n_b[NB];
static double t_nested[NB]; static long n_nested[NB];
static double t_all = 0;
// top shapes (rough): keep counts in a small hash
#define HS 4096
static int hk[HS][3]; static long hn[HS]; static double ht[HS];

static void report(void);
static double last_dump = 0;
static double now(){ struct timespec ts; clock_gettime(CLOCK_MONOTONIC,&ts); return ts.tv_sec+1e-9*ts.tv_nsec; }

void dgemm_(const char* ta, const char* tb, const int* m, const int* n, const int* k,
  const double* al, const double* A, const int* lda, const double* B, const int* ldb,
  const double* be, double* C, const int* ldc) {
  if (!real_dgemm) real_dgemm = (dgemm_t)dlsym(RTLD_NEXT, "dgemm_");
  double t0 = now();
  real_dgemm(ta,tb,m,n,k,al,A,lda,B,ldb,be,C,ldc);
  double dt = now()-t0;
  int mx = *m; if (*n>mx) mx=*n; if (*k>mx) mx=*k;
  int b = 0; while ((1<<(b+1)) <= mx && b<NB-1) b++;
  double fl = 2.0*(double)(*m)*(double)(*n)*(double)(*k);
  int inpar = omp_in_parallel();
  #pragma omp critical(gemmcount)
  {
    t_b[b]+=dt; fl_b[b]+=fl; n_b[b]++;
    if (inpar){ t_nested[b]+=dt; n_nested[b]++; }
    unsigned h = ((unsigned)(*m)*73856093u ^ (unsigned)(*n)*19349663u ^ (unsigned)(*k)*83492791u) % HS;
    for (int p=0;p<HS;p++){ int q=(h+p)%HS; if (hn[q]==0){hk[q][0]=*m;hk[q][1]=*n;hk[q][2]=*k;}
      if (hk[q][0]==*m&&hk[q][1]==*n&&hk[q][2]==*k){hn[q]++;ht[q]+=dt;break;} }
    // periodic dump so that runs killed by a time limit still leave a profile
    double tn = t0+dt; if (last_dump==0) last_dump=tn;
    if (tn-last_dump > 60) { last_dump=tn; report(); }
  }
}

__attribute__((destructor)) static void report_at_exit(void){ report(); }
static void report(void){
  // Preloading also hits wrapper processes (/usr/bin/time); only report from the process that called dgemm.
  double T=0, F=0; long N=0; for(int b=0;b<NB;b++){T+=t_b[b];F+=fl_b[b];N+=n_b[b];}
  if (N==0) return;
  const char* fn = getenv("GEMMCOUNT_OUT"); FILE* f = fn? fopen(fn,"w"): stderr; if(!f) f=stderr;
  fprintf(f,"# dgemm summary: calls=%ld  sum_thread_time=%.3f s  flops=%.4e\n",N,T,F);
  fprintf(f,"# bucket(maxdim) calls  sum_time_s  GFlop  GF/s_per_call  calls_in_omp_parallel time_in_omp_parallel\n");
  for(int b=0;b<NB;b++) if(n_b[b]) fprintf(f,"%5d-%-6d %10ld %10.3f %10.2f %8.2f %10ld %10.3f\n",1<<b,(1<<(b+1))-1,n_b[b],t_b[b],fl_b[b]*1e-9,t_b[b]>0?fl_b[b]*1e-9/t_b[b]:0,n_nested[b],t_nested[b]);
  // top 25 shapes by time
  fprintf(f,"# top shapes by time: m n k calls time_s\n");
  static char taken[HS]; for(int q=0;q<HS;q++) taken[q]=0;
  for(int r=0;r<40;r++){ int best=-1; for(int q=0;q<HS;q++) if(hn[q]>0 && !taken[q] && (best<0||ht[q]>ht[best])) best=q;
    if(best<0) break; fprintf(f,"%6d %6d %6d %10ld %10.3f\n",hk[best][0],hk[best][1],hk[best][2],hn[best],ht[best]); taken[best]=1; }
  if (f!=stderr) fclose(f);
}

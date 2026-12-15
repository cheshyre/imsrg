#!/bin/bash
# Compare a build-check output with the reference values. Usage: check.sh out.txt
f=$1; ok=1
get(){ grep -m1 "$1" $f | grep -oE -- "-?[0-9]+\.[0-9]+" | head -1; }
EHF=$(grep -m1 "EHF" $f | grep -oE -- "-?[0-9]+\.[0-9]+" | head -1)
CORE=$(grep -m1 "Core Energy" $f | grep -oE -- "-?[0-9]+\.[0-9]+" | head -1)
TZ=$(grep -m1 "OBDM_trace_Z" $f | grep -oE -- "-?[0-9]+\.[0-9]+" | head -1)
R2=$(grep -m1 "R2_p1_IMSRG" $f | grep -oE -- "-?[0-9]+\.[0-9]+" | head -1)
awk -v e=$EHF -v c=$CORE -v t=$TZ -v r=$R2 'BEGIN{
 d1=e+104.7160805; d2=c+142.649636; d3=t-7.9999999998; d4=r-53.786476645;
 ok=(d1<1e-5&&d1>-1e-5&&d2<1e-5&&d2>-1e-5&&d3<1e-7&&d3>-1e-7&&d4<1e-6&&d4>-1e-6);
 printf "EHF=%s (d=%.2e) Core=%s (d=%.2e) OBDM_Z=%s (d=%.1e) R2p=%s (d=%.1e) -> %s\n",e,d1,c,d2,t,d3,r,d4,ok?"PASS":"FAIL"}'

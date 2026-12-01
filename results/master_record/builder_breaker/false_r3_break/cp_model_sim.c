// # SCRIPT: CP_MODEL_SIM
// Like-for-like simulation of the fixed-point compound-Poisson model (characteristic 2), to put the large-deviation
// prefactor back into the round-3 "inferred rate" reading. Each simulated image: antipodal marks e_i form a Poisson
// process of rate 1 (units of the mean gap mu) on (-W/2, W/2); each spawns the doubling chain x = 2e, 4e, 8e, ...
// inside (-W, W) (the exact map of round 2: odd positions near 0 are doubles of antipodal marks, even positions are
// doubles of positions near 0). For every m = 0..MMAX the best bubble through 0 holding exactly m marks has length
// t_m = max over splits (i on the left, m-i on the right) of |left wall| + right wall. Over M images we keep the maximum
// t_m for each m; the excess is k - m - sqrt(v - t_m mu) with the real (v, k) of the family, so the model's best excess
// and its inferred rate ln M / t_m are read exactly as the real searches are (same M, same bubble rule).
// Usage: ./cp_model_sim M seed v k   -> prints m, best t_m, excess
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#define MMAX 110
#define W 220.0
static uint64_t s=88172645463325252ULL; static double ur(void){ s^=s<<13; s^=s>>7; s^=s<<17; return (s>>11)*(1.0/9007199254740992.0); }
static int poiss(double lam){ // normal approx is fine for lam ~ 220; use exact sum of exponentials for accuracy
  int n=0; double t=-log(1.0-ur()); while(t<lam){ n++; t+=-log(1.0-ur()); } return n; }
static int cmpd(const void*a,const void*b){ double x=*(double*)a,y=*(double*)b; return (x>y)-(x<y); }
int main(int argc,char**argv){
  long long M=atoll(argv[1]); s^=(uint64_t)atoll(argv[2])*0x9E3779B97F4A7C15ULL; double v=atof(argv[3]), k=atof(argv[4]); double mu=v/k;
  static double best[MMAX+1]; for(int m=0;m<=MMAX;m++) best[m]=0;
  static double L[4000],R[4000];
  for(long long it=0; it<M; it++){
    int nl=0,nr=0; int n=poiss(W); // antipodal marks uniform on (-W/2, W/2)
    for(int i=0;i<n;i++){ double e=(ur()-0.5)*W; double x=2*e;
      while(fabs(x)<W){ if(x>0){ if(nr<4000) R[nr++]=x; } else { if(nl<4000) L[nl++]=-x; } x*=2; } }
    qsort(L,nl,sizeof(double),cmpd); qsort(R,nr,sizeof(double),cmpd);
    for(int m=0;m<=MMAX;m++){ double b=0;
      for(int i=0;i<=m;i++){ int j=m-i; if(i>=nl||j>=nr) continue; double t=L[i]+R[j]; if(t>b) b=t; }
      if(b>best[m]) best[m]=b; }
  }
  for(int m=0;m<=MMAX;m++){ double t=best[m]; double e=k-m-sqrt(v-t*mu); printf("%d %.4f %.4f\n",m,t,e); }
  return 0;
}

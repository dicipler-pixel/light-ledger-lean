// # SCRIPT: ORBIT_MODEL_SIM
// Item 3: the like-for-like model WITH the corrected orbit thinning. Each simulated image is a random union of N full
// x2 orbits drawn without replacement from the n orbits of Z_v (exactly the symmetric null "rinv"), but only the
// window (-110 mu, 110 mu) around the fixed point is materialised: the input file lists every position of that window
// with the index (0..D-1) of the orbit it lies on. For each image, N distinct orbits are drawn from n; those with index
// below D put all their window positions in the image. Then, exactly as in the round-3-break compound-Poisson model and
// the real searches, the best bubble through 0 holding m marks (m = 0..110) is kept over M images, and the excess
// k - m - sqrt(v - t mu) is printed with the real (v, k). The fixed point, the halved density beyond each wall (push),
// the forced echo 2b (pull) and the orbit returns all come from the orbit structure itself; nothing is put in by hand.
// Usage: ./orbit_model_sim window_file M seed   -> lines: m t_m excess
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
#define MMAX 110
static uint64_t s=88172645463325252ULL; static uint64_t xr(void){ s^=s<<13; s^=s>>7; s^=s<<17; return s; }
static int cmpd(const void*a,const void*b){ double x=*(double*)a,y=*(double*)b; return (x>y)-(x<y); }
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); long long M=atoll(argv[2]); s^=(uint64_t)atoll(argv[3])*0x9E3779B97F4A7C15ULL;
  long long n,N,D,P; double v,k; if(fscanf(f,"%lld %lld %lld %lld %lf %lf",&n,&N,&D,&P,&v,&k)!=6) return 1;
  double mu=v/k;
  long long *start=calloc(D+1,sizeof(long long)); double *pos=malloc(sizeof(double)*P);
  long long *oi=malloc(sizeof(long long)*P); double *pp=malloc(sizeof(double)*P);
  for(long long i=0;i<P;i++){ if(fscanf(f,"%lld %lf",&oi[i],&pp[i])!=2) return 2; start[oi[i]+1]++; }
  for(long long d=0;d<D;d++) start[d+1]+=start[d];
  long long *fill=calloc(D,sizeof(long long));
  for(long long i=0;i<P;i++){ long long d=oi[i]; pos[start[d]+fill[d]++]=pp[i]/mu; }
  static double best[MMAX+1]; static double L[20000],R[20000]; long long *drawn=malloc(sizeof(long long)*N);
  for(long long it=0;it<M;it++){
    int nd=0, nl=0, nr=0;
    while(nd<N){ long long z=xr()%n; int dup=0; for(int j=0;j<nd;j++) if(drawn[j]==z){dup=1;break;} if(!dup) drawn[nd++]=z; }
    for(int j=0;j<nd;j++){ long long d=drawn[j]; if(d>=D) continue;
      for(long long e=start[d];e<start[d+1];e++){ double x=pos[e]; if(x>0){ if(nr<20000) R[nr++]=x; } else { if(nl<20000) L[nl++]=-x; } } }
    qsort(L,nl,sizeof(double),cmpd); qsort(R,nr,sizeof(double),cmpd);
    for(int m=0;m<=MMAX;m++){ double b=0; for(int i=0;i<=m;i++){ int j=m-i; if(i>=nl||j>=nr) continue; double t=L[i]+R[j]; if(t>b) b=t; } if(b>best[m]) best[m]=b; }
  }
  for(int m=0;m<=MMAX;m++){ double t=best[m]; printf("%d %.4f %.4f\n",m,t,k-m-sqrt(v-t*mu)); }
  return 0;
}

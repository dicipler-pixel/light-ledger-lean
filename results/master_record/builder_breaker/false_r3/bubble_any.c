// SCRIPT: BUBBLE_ANY
// Full-breadth bubble search on any p-invariant modular Sidon set (Singer or Bose translate D' with p*D' = D').
// Reads: v p MM, then the k marks on stdin. Sweeps every distinct image u*D' (u a unit, modulo <p> and -1),
// and for every m = 0..MM the longest open arc holding exactly m marks (the bubble), its excess
// k - m - sqrt(v - L_m), and whether the best bubble contains the multiplier fixed point 0.
// Output: one line per m (best L, excess, u, contains-0), then the overall best. This matches the
// Rokicki-Dogon search breadth ("derived rulers within 110 marks", all images) for one prime power.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef long long ll;
static int cnt[16384]; static int *tmpb;
static void rsort(int *a,int n){ for(int pass=0;pass<2;pass++){ int sh=14*pass; memset(cnt,0,sizeof(cnt));
  for(int i=0;i<n;i++) cnt[(a[i]>>sh)&16383]++; int s=0; for(int i=0;i<16384;i++){int c=cnt[i];cnt[i]=s;s+=c;}
  for(int i=0;i<n;i++) tmpb[cnt[(a[i]>>sh)&16383]++]=a[i]; memcpy(a,tmpb,sizeof(int)*n);} }
int main(int argc,char**argv){
  ll v; int p,MM; if(scanf("%lld %d %d",&v,&p,&MM)!=3) return 1;
  int cap=1<<20; int *D=malloc(sizeof(int)*cap); int k=0; while(k<cap && scanf("%d",&D[k])==1) k++;
  tmpb=malloc(sizeof(int)*k); int *x=malloc(sizeof(int)*k);
  if(MM>k-2) MM=k-2;
  ll *bestL=calloc(MM+1,sizeof(ll)); ll *bestu=calloc(MM+1,sizeof(ll)); int *has0=calloc(MM+1,sizeof(int)); ll *bests=calloc(MM+1,sizeof(ll));
  ll ordp=1; { ll t=p%v; while(t!=1){ t=t*p%v; ordp++; } }
  unsigned char *mark=calloc(v,1); ll nimg=0;
  for(ll u=1; u<v; u++){
    if(mark[u]) continue;
    { ll g=v,h=u; while(h){ll t=g%h; g=h; h=t;} if(g!=1) continue; }
    ll w=u; for(ll j=0;j<ordp;j++){ mark[w]=1; mark[v-w]=1; w=w*p%v; }
    for(int i=0;i<k;i++) x[i]=(int)((ll)u*D[i]%v);
    rsort(x,k); nimg++;
    for(int m=0;m<=MM;m++){
      ll best=0; ll bs=0;
      for(int i=0;i<k;i++){ int j=i+m+1; ll d=(j<k)?(ll)x[j]-x[i]:(ll)x[j-k]+v-x[i]; if(d>best){best=d;bs=i;} }
      best-=1;
      if(best>bestL[m]){ bestL[m]=best; bestu[m]=u; int j=bs+m+1; has0[m]= (j>=k); bests[m]=x[bs]; }
    }
  }
  double eb=-1e9; int mb=0;
  printf("images %lld k %d v %lld ordp %lld\n",nimg,k,v,ordp);
  for(int m=0;m<=MM;m++){ double e=k-m-sqrt((double)(v-bestL[m])); if(e>eb){eb=e;mb=m;}
    printf("m %d L %lld excess %.4f u %lld contains_fixed_point %d\n",m,bestL[m],e,bestu[m],has0[m]); }
  printf("BEST m %d excess %.4f L %lld t %.2f contains_fixed_point %d\n",mb,eb,bestL[mb],(double)bestL[mb]*k/v,has0[mb]);
  return 0;
}

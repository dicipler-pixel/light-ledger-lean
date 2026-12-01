// SCRIPT: DEFICIENCY_EYE
// Long-scale deficiency eye (for target T2): for window lengths L = q*2^j/4 (j=0..), up to v/2,
// record over all distinct dilate images the largest DEFICIT  kL/v - (fewest marks in any arc of length L),
// and the excess that cutting the complementary arc gives: k - minc - sqrt(v-L).  Same run on random k-subsets.
// Derived from SINGER_BUBBLE_EYE (same Singer construction and verification).
// Builds the Singer perfect difference set D in Z_v (v=q^2+q+1, k=q+1) for a prime power q,
// verifies it is a perfect difference set, then sweeps every distinct dilate image uD
// (units u modulo the multiplier group <p> and reflection -1) and records, for m = 0..MM,
// the longest open arc that holds exactly m marks ("bubble with m marks inside",
// measured from the two outside marks).  Cutting that bubble leaves k-m marks in a ruler of
// length N = v - L, so h(N) >= k - m and the excess k - m - sqrt(N) is recorded.
// The same sweep is run on the same number of uniformly random k-subsets of Z_v
// (the random model) so every reading has a like-for-like baseline.
// Optional occupancy eye (OCC=1): full window-count histograms at L = t*v/k, t=1..10.
// Usage: ./singer_bubble_eye q p m seed occ [dump]   (dump: print D only and exit)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#define MM 24
typedef long long ll;
static int P, Mdeg, Q;
static int *gexp, *glog; // GF(Q) tables, element encoded as base-P integer
static int addq(int a,int b){ if(Mdeg==1) return (a+b)%P; int r=0,pw=1; while(a||b){ r+=((a%P+b%P)%P)*pw; a/=P;b/=P;pw*=P;} return r;}
static int mulq(int a,int b){ if(!a||!b) return 0; if(Mdeg==1) return (int)((ll)a*b%P); return gexp[(glog[a]+glog[b])%(Q-1)];}
static int negq(int a){ if(Mdeg==1) return (P-a)%P; int r=0,pw=1; while(a){ r+=((P-a%P)%P)*pw; a/=P; pw*=P;} return r;}
static void build_gf(void){
  gexp=malloc(sizeof(int)*2*Q); glog=malloc(sizeof(int)*Q);
  if(Mdeg==1){ return; }
  // find primitive polynomial x^m = sum c_i x^i over GF(P): represent field elements as digit vectors
  int *c=calloc(Mdeg,sizeof(int)); int *st=calloc(Mdeg,sizeof(int)); int *nx=calloc(Mdeg,sizeof(int));
  for(int code=1; code<Q; code++){
    int t=code; for(int i=0;i<Mdeg;i++){c[i]=t%P;t/=P;}
    if(c[0]==0) continue;
    memset(st,0,sizeof(int)*Mdeg); st[0]=1; int ok=1;
    for(int e=1;e<Q-1;e++){ // multiply by x
      int top=st[Mdeg-1];
      for(int i=Mdeg-1;i>0;i--) nx[i]=(st[i-1]+top*c[i])%P; nx[0]=(top*c[0])%P;
      memcpy(st,nx,sizeof(int)*Mdeg);
      int one=(st[0]==1); for(int i=1;i<Mdeg;i++) if(st[i]) one=0;
      if(one){ok=0;break;}
    }
    if(!ok) continue;
    // fill tables
    memset(st,0,sizeof(int)*Mdeg); st[0]=1;
    for(int e=0;e<Q-1;e++){
      int enc=0,pw=1; for(int i=0;i<Mdeg;i++){enc+=st[i]*pw;pw*=P;}
      gexp[e]=enc; glog[enc]=e;
      int top=st[Mdeg-1];
      for(int i=Mdeg-1;i>0;i--) nx[i]=(st[i-1]+top*c[i])%P; nx[0]=(top*c[0])%P;
      memcpy(st,nx,sizeof(int)*Mdeg);
    }
    for(int e=Q-1;e<2*Q;e++) gexp[e]=gexp[e-(Q-1)];
    free(c);free(st);free(nx); return;
  }
  fprintf(stderr,"no primitive poly\n"); exit(1);
}
static uint64_t rs=88172645463325252ULL; static uint64_t xr(void){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static ll V; static int K;
static int *tmpa,*tmpb; static int cnt[8192];
static void rsort(int *a,int n){ // radix sort 2 passes of 13 bits (v < 2^26)
  for(int pass=0;pass<2;pass++){ int sh=13*pass; memset(cnt,0,sizeof(cnt));
    for(int i=0;i<n;i++) cnt[(a[i]>>sh)&8191]++;
    int s=0; for(int i=0;i<8192;i++){int c=cnt[i];cnt[i]=s;s+=c;}
    for(int i=0;i<n;i++) tmpb[cnt[(a[i]>>sh)&8191]++]=a[i];
    memcpy(a,tmpb,sizeof(int)*n);} }
#define NL 40
static int nL; static ll Ls[NL];
typedef struct { double maxdef[NL]; ll minc[NL]; double sumdef[NL]; ll n; ll argu[NL]; } Stat;
static void process(int *x, Stat *S, ll u, int occ, unsigned char *ind, int *pre){
  (void)occ;(void)ind;(void)pre;
  rsort(x,K);
  for(int j=0;j<nL;j++){ ll L=Ls[j]; int best=K; int e=0;
    // arcs [x_i, x_i+L) : count marks with two pointers on the doubled list
    for(int i=0;i<K;i++){ if(e<i) e=i; while(e<i+K){ ll xe = (e<K)? x[e] : (ll)x[e-K]+V; if(xe < (ll)x[i]+L) e++; else break; } int c=e-i; if(c<best) best=c; }
    // an arc starting just after a mark can hold one fewer: arcs (x_i, x_i+L] also checked
    int best2=K; e=0;
    for(int i=0;i<K;i++){ if(e<i+1) e=i+1; while(e<i+1+K){ ll xe = (e<K)? x[e] : (ll)x[e-K]+V; if(xe <= (ll)x[i]+L) e++; else break; } int c=e-(i+1); if(c<best2) best2=c; }
    if(best2<best) best=best2;
    double def=(double)K*L/V - best; if(def>S->maxdef[j]){S->maxdef[j]=def; S->minc[j]=best; S->argu[j]=u;} S->sumdef[j]+=def; }
  S->n++;
}
int main(int argc,char**argv){
  int q=atoi(argv[1]); P=atoi(argv[2]); Mdeg=atoi(argv[3]); rs^=(uint64_t)atoll(argv[4])*0x9E3779B97F4A7C15ULL; int occ=atoi(argv[5]);
  Q=q; build_gf(); V=(ll)q*q+q+1; K=q+1;
  tmpa=malloc(sizeof(int)*K); tmpb=malloc(sizeof(int)*K);
  // find cubic x^3 = c0 + c1 x + c2 x^2 whose root has projective order exactly V
  int *D=malloc(sizeof(int)*K); int found=0; ll tries=0;
  while(!found){ tries++;
    int c0=1+xr()%(q-1); if(Mdeg>1) c0=gexp[xr()%(q-1)]; int c1=xr()%q, c2=xr()%q;
    int a0=1,a1=0,a2=0; int nd=0; int bad=0;
    for(ll i=0;i<V;i++){
      if(i>0 && a1==0 && a2==0){bad=1;break;}
      if(a2==0){ if(nd>=K){bad=1;break;} D[nd++]=(int)i; }
      int n0=mulq(a2,c0), n1=addq(a0,mulq(a2,c1)), n2=addq(a1,mulq(a2,c2)); a0=n0;a1=n1;a2=n2;
    }
    if(bad) continue;
    if(!(a1==0&&a2==0)) continue;
    if(nd!=K) continue;
    found=1;
  }
  // verify perfect difference set
  unsigned char *seen=calloc(V,1); int okd=1;
  for(int i=0;i<K;i++) for(int j=0;j<K;j++) if(i!=j){ ll d=((ll)D[i]-D[j]+V)%V; if(seen[d]){okd=0;} seen[d]=1; }
  for(ll d=1; d<V; d++) if(!seen[d]) okd=0;
  free(seen);
  if(!okd){fprintf(stderr,"not a perfect difference set q=%d\n",q); return 1;}
  if(argc>6){ for(int i=0;i<K;i++) printf("%d%s",D[i],i<K-1?" ":"\n"); return 0; }
  { nL=0; double L=q/4.0; while(L<=V/2.0 && nL<NL){ Ls[nL++]=(ll)llround(L); L*=1.41421356; } }
  // multiplier orbit of p
  ll ordp=1; { ll t=P%V; while(t!=1){ t=t*P%V; ordp++; } }
  unsigned char *mark=calloc(V,1); int *x=malloc(sizeof(int)*K);
  Stat *S=calloc(1,sizeof(Stat)), *R=calloc(1,sizeof(Stat));
  unsigned char *ind = occ? malloc(V):NULL; int *pre = occ? malloc(sizeof(int)*(2*V+1)):NULL;
  ll nimg=0;
  for(ll u=1; u<V; u++){
    if(mark[u]) continue;
    ll a=u,b=0; { ll g=V, h=u; while(h){ll t=g%h; g=h; h=t;} if(g!=1) continue; }
    ll w=u; for(ll j=0;j<ordp;j++){ mark[w]=1; mark[V-w]=1; w=w*P%V; }
    for(int i=0;i<K;i++) x[i]=(int)((ll)u*D[i]%V);
    process(x,S,u,occ,ind,pre); nimg++;
    (void)a;(void)b;
  }
  // random model: same number of images
  unsigned char *bm=calloc(V,1);
  for(ll s=0;s<nimg;s++){
    int n=0; while(n<K){ ll r=xr()%V; if(!bm[r]){bm[r]=1;x[n++]=(int)r;} }
    for(int i=0;i<K;i++) bm[x[i]]=0;
    process(x,R,s,occ,ind,pre);
  }
  printf("{\"q\":%d,\"v\":%lld,\"k\":%d,\"nimg\":%lld,\"L\":[",q,V,K,nimg);
  for(int j=0;j<nL;j++) printf("%lld%s",Ls[j],j<nL-1?",":"");
  printf("]");
  for(int z=0;z<2;z++){ Stat *T= z?R:S; printf(",\"%s\":{\"maxdef\":[",z?"rand":"singer");
    for(int j=0;j<nL;j++) printf("%.3f%s",T->maxdef[j],j<nL-1?",":"");
    printf("],\"minc\":["); for(int j=0;j<nL;j++) printf("%lld%s",T->minc[j],j<nL-1?",":"");
    printf("],\"meandef\":["); for(int j=0;j<nL;j++) printf("%.3f%s",T->sumdef[j]/T->n,j<nL-1?",":"");
    printf("]}"); }
  printf("}\n");
  return 0;
}

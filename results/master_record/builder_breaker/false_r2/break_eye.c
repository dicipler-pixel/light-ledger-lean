// SCRIPT: BREAK_EYE
// Breaker's independent eye for Erdos 30, false side, round 1.
// Builds a dense modular Sidon set from scratch (own field code, own hyperplane, own families):
//   S = Singer perfect difference set  (v = q^2+q+1, k = q+1), line = {i : a1 + a2 = 0} in basis 1, alpha, alpha^2
//   B = Bose-Chowla set                (v = q^2-1,   k = q),   {a : alpha^a - alpha in GF(q)}
//   R = Ruzsa set                      (v = p(p-1),  k = p-1), q = p prime
// Verifies the Sidon property mod v from the definition, finds the translate fixed by the multiplier p
// (sum-zero translate, valid when gcd(k,v)=1), and sweeps every distinct dilate image.
// Modes:
//   full : all images; fixed-point gap, both walls signed, orbit marks 2b,4b,8b, gap-conditioned outer walls,
//          m-bubble maxima, long-window deficits; same statistics on uniform random k-subsets (same count).
//   fp   : fixed-point-only search for big q: per image only marks within W mean gaps of 0; best bubble through 0.
//   occ  : window-count factorial moments j=1..4 and vacancy at L = t*v/k, t=1..6, all images and positions.
//   dump : print the invariant translate D' and exit.
// Usage: ./break_eye FAM q p m mode seed [W or maxImg]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
typedef long long ll;
static int P, MD, Q;
static int *gexp, *glog; static unsigned short *addt;
static uint64_t rs=0x243F6A8885A308D3ULL; static uint64_t xr(void){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static inline int addq(int a,int b){ if(P==2) return a^b; if(MD==1) return (a+b)%P; return addt[(ll)a*Q+b]; }
static inline int mulq(int a,int b){ if(!a||!b) return 0; return gexp[glog[a]+glog[b]]; }
static void build_gf(void){
  gexp=malloc(sizeof(int)*2*Q); glog=malloc(sizeof(int)*Q);
  int *c=calloc(MD,sizeof(int)), *st=calloc(MD,sizeof(int)), *nx=calloc(MD,sizeof(int));
  // primitive polynomial x^MD = sum c_i x^i over GF(P); for MD==1 find a primitive root
  for(int code=1; code<Q; code++){
    int t=code; for(int i=0;i<MD;i++){c[i]=t%P;t/=P;}
    if(c[0]==0) continue;
    memset(st,0,sizeof(int)*MD); st[0]=1; int ok=1;
    for(int e=1;e<Q-1;e++){
      int top=st[MD-1];
      if(MD==1){ nx[0]=(st[0]*c[0])%P; }
      else { for(int i=MD-1;i>0;i--) nx[i]=(st[i-1]+top*c[i])%P; nx[0]=(top*c[0])%P; }
      memcpy(st,nx,sizeof(int)*MD);
      int one=(st[0]==1); for(int i=1;i<MD;i++) if(st[i]) one=0;
      if(one){ok=0;break;}
    }
    if(!ok) continue;
    memset(st,0,sizeof(int)*MD); st[0]=1;
    for(int e=0;e<Q-1;e++){
      int enc=0,pw=1; for(int i=0;i<MD;i++){enc+=st[i]*pw;pw*=P;}
      gexp[e]=enc; glog[enc]=e;
      int top=st[MD-1];
      if(MD==1){ nx[0]=(st[0]*c[0])%P; }
      else { for(int i=MD-1;i>0;i--) nx[i]=(st[i-1]+top*c[i])%P; nx[0]=(top*c[0])%P; }
      memcpy(st,nx,sizeof(int)*MD);
    }
    for(int e=Q-1;e<2*Q;e++) gexp[e]=gexp[e-(Q-1)];
    break;
  }
  if(P!=2 && MD>1){ addt=malloc(sizeof(unsigned short)*(size_t)Q*Q);
    for(int a=0;a<Q;a++) for(int b=0;b<Q;b++){ int r=0,pw=1,x=a,y=b; for(int i=0;i<MD;i++){ r+=((x%P+y%P)%P)*pw; x/=P;y/=P;pw*=P;} addt[(ll)a*Q+b]=r; } }
}
static ll V; static int K; static char FAM;
static int *tmpb; static int cnt[16384];
static void rsort(int *a,int n){ for(int pass=0;pass<2;pass++){ int sh=14*pass; memset(cnt,0,sizeof(cnt));
    for(int i=0;i<n;i++) cnt[(a[i]>>sh)&16383]++;
    int s=0; for(int i=0;i<16384;i++){int c=cnt[i];cnt[i]=s;s+=c;}
    for(int i=0;i<n;i++) tmpb[cnt[(a[i]>>sh)&16383]++]=a[i];
    memcpy(a,tmpb,sizeof(int)*n);} }
static ll gcdll(ll a,ll b){ while(b){ll t=a%b;a=b;b=t;} return a<0?-a:a; }
static ll inv(ll a,ll m){ ll g=m,x=0,x1=1,aa=a%m; if(aa<0)aa+=m; ll b=aa; while(b){ ll qq=g/b,t=g-qq*b; g=b; b=t; t=x-qq*x1; x=x1; x1=t; } return ((x%m)+m)%m; }
static int *build_set(void){
  int *D=malloc(sizeof(int)*(K+5));
  if(FAM=='S'){
    for(ll tries=1;;tries++){
      int c0=gexp[xr()%(Q-1)], c1=xr()%Q, c2=xr()%Q;
      int a0=1,a1=0,a2=0,nd=0,bad=0;
      for(ll i=0;i<V;i++){
        if(i>0 && a1==0 && a2==0){bad=1;break;}
        if(addq(a1,a2)==0){ if(nd>=K){bad=1;break;} D[nd++]=(int)i; }
        int n0=mulq(a2,c0), n1=addq(a0,mulq(a2,c1)), n2=addq(a1,mulq(a2,c2)); a0=n0;a1=n1;a2=n2;
      }
      if(bad || !(a1==0&&a2==0) || nd!=K) continue;
      fprintf(stderr,"singer cubic found after %lld tries\n",tries); return D;
    }
  } else if(FAM=='B'){
    for(ll tries=1;;tries++){
      int c0=gexp[xr()%(Q-1)], c1=xr()%Q; int a0=1,a1=0,nd=0,bad=0;
      for(ll i=0;i<V;i++){
        if(i>0 && a0==1 && a1==0){bad=1;break;}
        if(a1==1){ if(nd>=K){bad=1;break;} D[nd++]=(int)i; }
        int n0=mulq(a1,c0), n1=addq(a0,mulq(a1,c1)); a0=n0;a1=n1;
      }
      if(bad || !(a0==1&&a1==0) || nd!=K) continue;
      fprintf(stderr,"bose quadratic found after %lld tries\n",tries); return D;
    }
  } else { // Ruzsa, P prime
    int g=0; for(int c=2;c<P;c++){ ll t=1; int ok=1; for(int e=1;e<P-1;e++){ t=t*c%P; if(t==1){ok=0;break;} } if(ok){g=c;break;} }
    ll t=1; for(int i=0;i<P-1;i++){ // x = i mod (P-1), x = g^i mod P
      ll x=-1; for(ll y=i;y<V;y+=P-1) if(y%P==t){x=y;break;}
      D[i]=(int)x; t=t*g%P; }
    return D;
  }
}
static int cmpint(const void*a,const void*b){ int x=*(int*)a,y=*(int*)b; return (x>y)-(x<y); }
#define MM 24
#define NB 48
typedef struct {
  ll n; double sG0,sG02,sYm,sYp,sYmYp,sYm2,sYp2,sOL,sOR; ll n0; ll id_viol;
  double orbL[5],orbR[5]; ll orbN[5];
  double sSB; ll hitsMax; double expHits;
  ll Lmax[MM+1]; ll argu[MM+1]; int c0[MM+1];
  double outer_sum[NB]; ll outer_n[NB];
  double defmax[3]; ll Gmax; ll Gmax_u; int Gmax_c0;
  double sG0_fp_over_sb;
} Stat;
static int *x; static ll Lwin[3];
static void process(Stat *S, ll u, int zero_in, int invariant, int k){
  rsort(x,k); double mu=(double)V/k;
  // gaps g[i] = x[i+1]-x[i], wrap gap at i=k-1
  ll G=0; int gi=-1; double sb=0;
  for(int i=0;i<k;i++){ ll g=(i<k-1)? (ll)x[i+1]-x[i] : (ll)x[0]+V-x[k-1]; sb+=(double)g*g; if(g>G){G=g;gi=i;} }
  S->sSB += sb/V/mu; // size-biased mean gap in mean gaps
  if(G>S->Gmax){S->Gmax=G;S->Gmax_u=u;S->Gmax_c0=(gi==k-1);}
  S->expHits += (double)G/V; if(gi==k-1 && !(zero_in&&x[0]==0)) S->hitsMax++;
  if(zero_in && x[0]==0){ // flanking gaps of the mark 0
    double r=(double)x[1]/mu, l=(double)(V-x[k-1])/mu; S->sYm+=l; S->sYp+=r; S->sYm2+=l*l; S->sYp2+=r*r; S->sYmYp+=l*r; S->n0++;
  } else {
    ll Ym=V-x[k-1], Yp=x[0]; double g0=(double)(Ym+Yp)/mu;
    S->sG0+=g0; S->sG02+=g0*g0; S->sYm+=Ym/mu; S->sYp+=Yp/mu; S->sYmYp+=(Ym/mu)*(Yp/mu); S->sYm2+=(Ym/mu)*(Ym/mu); S->sYp2+=(Yp/mu)*(Yp/mu);
    S->sOL += (double)(x[k-1]-x[k-2])/mu; S->sOR += (double)(x[1]-x[0])/mu;
    S->sG0_fp_over_sb += g0/(sb/V/mu);
    if(invariant && P==2){ // exact identity: gap covering (v+1)/2 has length (Ym+Yp)/2
      ll z=(V-1)/2; int lo=0,hi=k-1; while(lo<hi){ int md=(lo+hi+1)/2; if(x[md]<=z) lo=md; else hi=md-1; }
      ll gz = (lo<k-1? x[lo+1]:x[0]+V) - x[lo];
      if(2*gz != Ym+Yp) S->id_viol++;
      // orbit marks of the right wall b=Yp and left wall -Ym: 2^j b, j=1..4 (signed, two-sided gaps)
      for(int side=0;side<2;side++){ ll w = side? (V-Ym):Yp; // mark position
        for(int j=1;j<=4;j++){ w=(2*w)%V; // find w in x
          int a=0,bq=k-1; while(a<bq){ int md=(a+bq)/2; if(x[md]<w) a=md+1; else bq=md; }
          if(x[a]!=w){ continue; }
          ll gl = (a>0? (ll)x[a]-x[a-1] : (ll)x[0]+V-x[k-1]); ll gr=(a<k-1? (ll)x[a+1]-x[a] : (ll)x[0]+V-x[a]);
          // orient: for the left wall the "inner" side is to the right; record as inner/outer
          if(side==0){ S->orbL[j]+=gl/mu; S->orbR[j]+=gr/mu; } else { S->orbL[j]+=gr/mu; S->orbR[j]+=gl/mu; }
          S->orbN[j]++; } }
    }
  }
  // gap-conditioned outer walls, excluding the wrap gap (which holds 0)
  for(int i=0;i<k-1;i++){ ll g=x[i+1]-x[i]; int b=(int)(g/mu); if(b>=NB) b=NB-1;
    ll gl=(i>0? (ll)x[i]-x[i-1] : (ll)x[0]+V-x[k-1]); ll gr=(i+2<k? (ll)x[i+2]-x[i+1] : (ll)x[0]+V-x[k-1]);
    S->outer_sum[b]+=(gl+gr)/(2*mu); S->outer_n[b]++; }
  // m-bubbles
  for(int m=0;m<=MM && m<=k-2;m++){ ll best=0; int bc=0;
    for(int i=0;i<k;i++){ int j=i+m+1; ll d=(j<k)? (ll)x[j]-x[i] : (ll)x[j-k]+V-x[i]; if(d>best){best=d;bc=(j>=k);} }
    best-=1; if(best>S->Lmax[m]){S->Lmax[m]=best;S->argu[m]=u;S->c0[m]=bc;} }
  // long-window deficits: min marks in (x_i, x_i+L]
  for(int w=0;w<3;w++){ ll L=Lwin[w]; int j=0; int mn=k;
    for(int i=0;i<k;i++){ if(j<i+1) j=i+1; while(j<i+k){ ll xj = (j<k)? x[j] : (ll)x[j-k]+V; if(xj - x[i] <= L) j++; else break; } int c=j-i-1; if(c<mn) mn=c; }
    double def=(double)L*k/V - mn; if(def>S->defmax[w]) S->defmax[w]=def; }
  S->n++;
}
static void print_stat(const char*name, Stat *S){
  double mu=(double)V/K; ll nz = S->n - S->n0;
  printf("\"%s\":{\"n\":%lld,\"Gmax\":%lld,\"Gmax_u\":%lld,\"Gmax_at0\":%d,\"mean_sizebiased\":%.4f,",name,S->n,S->Gmax,S->Gmax_u,S->Gmax_c0,S->sSB/S->n);
  if(nz>0){ double mG=S->sG0/nz, mm=S->sYm/nz, mp=S->sYp/nz;
    double cov=S->sYmYp/nz-mm*mp, vm=S->sYm2/nz-mm*mm, vp=S->sYp2/nz-mp*mp;
    printf("\"G0_mean\":%.4f,\"G0_sd\":%.4f,\"Ym\":%.4f,\"Yp\":%.4f,\"corr\":%.4f,\"outerL\":%.4f,\"outerR\":%.4f,\"G0_over_sb\":%.4f,\"id_viol\":%lld,",mG,sqrt(S->sG02/nz-mG*mG),mm,mp,cov/sqrt(vm*vp),S->sOL/nz,S->sOR/nz,S->sG0_fp_over_sb/nz,S->id_viol);
    printf("\"orb_inner\":["); for(int j=1;j<=4;j++) printf("%.4f%s",S->orbN[j]?S->orbL[j]/S->orbN[j]:-1,j<4?",":""); printf("],");
    printf("\"orb_outer\":["); for(int j=1;j<=4;j++) printf("%.4f%s",S->orbN[j]?S->orbR[j]/S->orbN[j]:-1,j<4?",":""); printf("],");
    printf("\"orbN\":[%lld,%lld,%lld,%lld],",S->orbN[1],S->orbN[2],S->orbN[3],S->orbN[4]);
  } else { double mm=S->sYm/S->n0, mp=S->sYp/S->n0; printf("\"flankL\":%.4f,\"flankR\":%.4f,",mm,mp); }
  printf("\"hitsMax\":%lld,\"expHits\":%.2f,",S->hitsMax,S->expHits);
  printf("\"Lmax\":["); for(int m=0;m<=MM;m++) printf("%lld%s",S->Lmax[m],m<MM?",":""); printf("],");
  printf("\"argu\":["); for(int m=0;m<=MM;m++) printf("%lld%s",S->argu[m],m<MM?",":""); printf("],");
  printf("\"c0\":["); for(int m=0;m<=MM;m++) printf("%d%s",S->c0[m],m<MM?",":""); printf("],");
  printf("\"outer_by_bin\":["); for(int b=0;b<NB;b++) printf("[%lld,%.4f]%s",S->outer_n[b],S->outer_n[b]?S->outer_sum[b]/S->outer_n[b]:0,b<NB-1?",":""); printf("],");
  printf("\"defmax\":[%.3f,%.3f,%.3f]}",S->defmax[0],S->defmax[1],S->defmax[2]);
}
int main(int argc,char**argv){
  FAM=argv[1][0]; int q=atoi(argv[2]); P=atoi(argv[3]); MD=atoi(argv[4]); char*mode=argv[5]; rs^=(uint64_t)atoll(argv[6])*0x9E3779B97F4A7C15ULL;
  double extra = argc>7? atof(argv[7]) : 0;
  Q=q; build_gf();
  if(FAM=='S'){V=(ll)q*q+q+1;K=q+1;} else if(FAM=='B'){V=(ll)q*q-1;K=q;} else {V=(ll)q*(q-1);K=q-1;}
  int *D=build_set(); tmpb=malloc(sizeof(int)*(K+200)); x=malloc(sizeof(int)*(K+200));
  // Sidon check mod v from the definition
  { unsigned char *seen=calloc(V,1); ll dup=0, cover=0;
    for(int i=0;i<K;i++) for(int j=0;j<K;j++) if(i!=j){ ll d=((ll)D[i]-D[j]+V)%V; if(seen[d]) dup++; else cover++; seen[d]=1; }
    free(seen); if(dup){ fprintf(stderr,"NOT SIDON mod v: %lld repeated differences\n",dup); return 1; }
    fprintf(stderr,"Sidon mod v verified: %lld distinct nonzero differences of %lld residues\n",cover,V-1); }
  // invariant translate
  int invariant=0, zero_in=0; ll ordp=1;
  if(FAM!='R' && gcdll(K,V)==1){
    ll s=0; for(int i=0;i<K;i++) s=(s+D[i])%V; ll c=s*inv(K,V)%V;
    for(int i=0;i<K;i++) D[i]=(int)(((ll)D[i]-c+V)%V);
    unsigned char *in=calloc(V,1); for(int i=0;i<K;i++) in[D[i]]=1; invariant=1;
    for(int i=0;i<K;i++) if(!in[(ll)D[i]*P%V]) invariant=0;
    zero_in=in[0]; free(in);
    { ll t=P%V; while(t!=1){ t=t*P%V; ordp++; } }
  }
  qsort(D,K,sizeof(int),cmpint);
  fprintf(stderr,"invariant translate under x%d: %s; 0 in D': %d; ord_v(p)=%lld\n",P,invariant?"yes":"NO",zero_in,ordp);
  if(!strcmp(mode,"dump")){ for(int i=0;i<K;i++) printf("%d%s",D[i],i<K-1?" ":"\n"); return 0; }
  unsigned char *mark=calloc(V,1);
  double mu=(double)V/K;
  if(!strcmp(mode,"full")){
    Lwin[0]=(ll)(64*mu); Lwin[1]=(ll)(256*mu); Lwin[2]=V/2;
    Stat *S=calloc(1,sizeof(Stat)), *R=calloc(1,sizeof(Stat));
    ll nimg=0;
    ll maxImg = extra>0? (ll)extra : (ll)4e18; ll step=(ll)(0.6180339887*V); while(gcdll(step,V)!=1) step++;
    for(ll ii=1;ii<V && nimg<maxImg;ii++){ ll u = (maxImg<(ll)4e18)? (1+(ii-1)*step)%V : ii; if(u==0) continue; if(mark[u]) continue; if(gcdll(u,V)!=1) continue;
      ll w=u; ll ol = invariant? ordp:1; for(ll j=0;j<ol;j++){ mark[w]=1; mark[V-w]=1; w=w*P%V; }
      for(int i=0;i<K;i++) x[i]=(int)((ll)u*D[i]%V);
      process(S,u,zero_in,invariant,K); nimg++; }
    unsigned char *bm=calloc(V,1);
    for(ll s=0;s<nimg;s++){ int n=0; while(n<K){ ll r=xr()%V; if(!bm[r]){bm[r]=1;x[n++]=(int)r;} } for(int i=0;i<K;i++) bm[x[i]]=0; process(R,s,0,0,K); }
    // random multiplier-invariant baseline: random unions of x p orbits (0 excluded), total size close to K
    Stat *RI=calloc(1,sizeof(Stat)); ll nri=0;
    if(invariant){ int *orbrep=malloc(sizeof(int)*V); int *orbsz=malloc(sizeof(int)*V); ll no=0; memset(mark,0,V);
      for(ll a=1;a<V;a++){ if(mark[a]) continue; ll w=a; int sz=0; do{ mark[w]=1; sz++; w=w*P%V; } while(w!=a); orbrep[no]=(int)a; orbsz[no]=sz; no++; }
      for(ll s=0;s<nimg;s++){ int n=0; memset(bm,0,V);
        while(n<K){ ll o=xr()%no; if(bm[orbrep[o]]) continue; if(n+orbsz[o]>K+ordp/2){ if(n>=K-ordp/2) break; else continue; } ll w=orbrep[o]; do{ bm[w]=1; x[n++]=(int)w; w=w*P%V; } while(w!=orbrep[o]); }
        process(RI,s,0,1,n); nri++; } }
    printf("{\"fam\":\"%c\",\"q\":%d,\"p\":%d,\"v\":%lld,\"k\":%d,\"ordp\":%lld,\"invariant\":%d,\"zero_in\":%d,\"nimg\":%lld,",FAM,q,P,V,K,ordp,invariant,zero_in,nimg);
    print_stat("set",S); printf(","); print_stat("rand",R); if(nri){ printf(","); print_stat("rinv",RI);} printf("}\n");
  } else if(!strcmp(mode,"fp")){
    double W = (extra>0? extra:60)*mu; int cap=4096; int *loc=malloc(sizeof(int)*cap);
    #define FM 60
    double best[FM+1]; ll bu[FM+1]; ll bL[FM+1]; for(int m=0;m<=FM;m++){best[m]=-1e9;bu[m]=0;bL[m]=0;}
    ll nimg=0; double sumG0=0;
    for(ll u=1;u<V;u++){ if(mark[u]) continue; if(gcdll(u,V)!=1) continue;
      ll w=u; for(ll j=0;j<ordp;j++){ mark[w]=1; mark[V-w]=1; w=w*P%V; }
      int n=0; for(int i=0;i<K;i++){ ll y=(ll)u*D[i]%V; if(y>V/2) y-=V; if(y>-W && y<W){ if(n<cap) loc[n++]=(int)y; } }
      qsort(loc,n,sizeof(int),cmpint);
      int z=0; while(z<n && loc[z]<0) z++; // loc[z] first >=0
      int zi = (z<n && loc[z]==0); int fpos = z+zi; // first >0
      if(z>0 && fpos<n) sumG0 += (double)(loc[fpos]-loc[z-1])/mu;
      for(int i=z-1;i>=0;i--) for(int j=fpos;j<n;j++){ int m=(z-1-i)+(j-fpos)+zi; if(m>FM) break;
          ll L=(ll)loc[j]-loc[i]-1; double e=K-m-sqrt((double)(V-L)); if(e>best[m]){best[m]=e;bu[m]=u;bL[m]=L;} }
      nimg++; }
    printf("{\"fam\":\"%c\",\"q\":%d,\"v\":%lld,\"k\":%d,\"nimg\":%lld,\"zero_in\":%d,\"G0_mean\":%.4f,\"best\":[",FAM,q,V,K,nimg,zero_in,sumG0/nimg);
    for(int m=0;m<=FM;m++) printf("[%d,%.4f,%lld,%lld]%s",m,best[m],bu[m],bL[m],m<FM?",":""); printf("]}\n");
  } else if(!strcmp(mode,"occ")){
    ll maxImg = extra>0? (ll)extra : (ll)1e18; double mom[6][5]; double vac[6]; memset(mom,0,sizeof(mom)); memset(vac,0,sizeof(vac));
    int *pre=malloc(sizeof(int)*(2*V+2)); unsigned char *ind=malloc(V); ll cells=0; ll nimg=0;
    for(int rr=0; rr<2; rr++){ // rr=0 set images, rr=1 random
      memset(mom,0,sizeof(mom)); memset(vac,0,sizeof(vac)); cells=0; memset(mark,0,V); ll done=0;
      unsigned char *bm=calloc(V,1);
      ll step=(ll)(0.6180339887*V); while(gcdll(step,V)!=1) step++;
      for(ll ii=1;ii<V && done<(rr? nimg: maxImg);ii++){ ll u=(1+(ii-1)*step)%V; if(u==0) continue;
        if(!rr){ if(mark[u]) continue; if(gcdll(u,V)!=1) continue; ll w=u; ll ol=invariant?ordp:1; for(ll j=0;j<ol;j++){ mark[w]=1; mark[V-w]=1; w=w*P%V; }
          for(int i=0;i<K;i++) x[i]=(int)((ll)u*D[i]%V); }
        else { int n=0; while(n<K){ ll r=xr()%V; if(!bm[r]){bm[r]=1;x[n++]=(int)r;} } for(int i=0;i<K;i++) bm[x[i]]=0; }
        memset(ind,0,V); for(int i=0;i<K;i++) ind[x[i]]=1; pre[0]=0; for(ll i=0;i<2*V;i++) pre[i+1]=pre[i]+ind[i%V];
        for(int t=1;t<=6;t++){ ll L=llround((double)t*V/K); for(ll a=0;a<V;a++){ double c=pre[a+L]-pre[a]; double f=1; for(int j=1;j<=4;j++){ f*= (c-j+1); mom[t-1][j]+=f; } if(c==0) vac[t-1]+=1; } }
        cells+=V; done++; }
      if(!rr) nimg=done;
      printf("{\"fam\":\"%c\",\"q\":%d,\"v\":%lld,\"k\":%d,\"which\":\"%s\",\"nimg\":%lld,\"rows\":[",FAM,q,V,K,rr?"rand":"set",done);
      for(int t=1;t<=6;t++){ ll L=llround((double)t*V/K); printf("{\"t\":%d,\"L\":%lld,\"m\":[%.6g,%.6g,%.6g,%.6g],\"vac\":%.6g}%s",t,L,mom[t-1][1]/cells,mom[t-1][2]/cells,mom[t-1][3]/cells,mom[t-1][4]/cells,vac[t-1]/cells,t<6?",":""); }
      printf("]}\n"); }
  }
  return 0;
}

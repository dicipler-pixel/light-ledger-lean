#include <bits/stdc++.h>
using namespace std; using i128=__int128_t;
static atomic<bool> overflow_flag{false};
static i128 abs128(i128 x){if(x==numeric_limits<i128>::min()){overflow_flag.store(true);return numeric_limits<i128>::max();}return x<0?-x:x;}
static i128 gcd128(i128 a,i128 b){a=abs128(a);b=abs128(b);while(b){i128 r=a%b;a=b;b=r;}return a;}
static string str128(i128 x){if(x==0)return "0";bool neg=x<0;if(neg)x=-x;string s;while(x){s.push_back(char('0'+x%10));x/=10;}if(neg)s.push_back('-');reverse(s.begin(),s.end());return s;}
static void normalise_row(i128 a[7]){i128 g=0;for(int j=0;j<7;j++)g=gcd128(g,a[j]);if(g>1)for(int j=0;j<7;j++)a[j]/=g;}
static i128 mul_i128(i128 a,i128 b){i128 z;if(__builtin_mul_overflow(a,b,&z))overflow_flag.store(true);return z;}
static i128 sub_i128(i128 a,i128 b){i128 z;if(__builtin_sub_overflow(a,b,&z))overflow_flag.store(true);return z;}
static constexpr int N=16,NS=1<<N,FULL=NS-1;
static int f[N][N],total_f[N],h[NS][N],phi[NS];
static inline int cross(int A,int B){int z=0;while(B){int x=__builtin_ctz((unsigned)B);B&=B-1;z+=h[A][x];}return z;}
struct KKT { bool consistent,unique,negative_lambda,all_positive,needs_lp; int rank; string lam,w; };
// Exact integer Gauss-Jordan. No floating point is used.
static KKT solve_kkt(const int G[5][5]){
 i128 a[6][7]={};
 for(int i=0;i<5;i++){for(int j=0;j<5;j++)a[i][j]=G[i][j];a[i][5]=-1;a[i][6]=0;}
 for(int j=0;j<5;j++)a[5][j]=1;a[5][5]=0;a[5][6]=1;
 int pivcol[6],rank=0;
 for(int col=0;col<6;col++){
  int p=rank;while(p<6&&a[p][col]==0)p++;
  if(p==6)continue;
  if(p!=rank)for(int j=0;j<7;j++)swap(a[p][j],a[rank][j]);
  normalise_row(a[rank]);
  for(int i=0;i<6;i++)if(i!=rank&&a[i][col]!=0){i128 q=a[i][col],pv=a[rank][col];for(int j=0;j<7;j++)a[i][j]=sub_i128(mul_i128(pv,a[i][j]),mul_i128(q,a[rank][j]));normalise_row(a[i]);}
  pivcol[rank++]=col;
 }
 for(int i=rank;i<6;i++)if(a[i][6]!=0)return {false,false,false,false,false,rank,"",""};
 i128 rhs[6],den[6];int colrow[6];fill(colrow,colrow+6,-1);
 for(int r=0;r<rank;r++){rhs[r]=a[r][6];den[r]=a[r][pivcol[r]];colrow[pivcol[r]]=r;}
 auto frac=[&](int col,pair<i128,i128>&out){int r=colrow[col];if(r<0){out={0,1};return;}out={rhs[r],den[r]};};
 pair<i128,i128> wl[6];for(int j=0;j<6;j++)frac(j,wl[j]);
 auto neg=[&](pair<i128,i128> z){return (z.first<0)!=(z.second<0) && z.first!=0;};
 auto pos=[&](pair<i128,i128> z){return (z.first<0)==(z.second<0) && z.first!=0;};
 bool lamneg=neg(wl[5]),allpos=true;for(int j=0;j<5;j++)if(!pos(wl[j]))allpos=false;
 stringstream ss,sw;ss<<str128(wl[5].first)<<"/"<<str128(wl[5].second);for(int j=0;j<5;j++)sw<<str128(wl[j].first)<<"/"<<str128(wl[j].second)<<(j==4?"":",");
 bool unique=(rank==6); return {true,unique,lamneg,allpos,lamneg&&!unique,rank,ss.str(),sw.str()};
}

static inline bool connected5(const int G[5][5]){
 int seen=1,front=1;
 while(front){int i=__builtin_ctz((unsigned)front);front&=front-1;
  for(int j=0;j<5;j++)if(i!=j&&G[i][j]<0&&!(seen>>j&1)){seen|=1<<j;front|=1<<j;}
 } return seen==31;
}
struct Stats {uint64_t tests=0,uniq=0,sing=0,inco=0,neg=0,bad=0,lp=0;};
static void check_one(const int M[5],Stats &s){
 int G[5][5];for(int i=0;i<5;i++)for(int j=0;j<5;j++)G[i][j]=(i==j?phi[M[i]]:cross(M[i],M[j]));
 auto z=solve_kkt(G);s.tests++;if(!z.consistent){s.inco++;return;}if(z.unique)s.uniq++;else s.sing++;
 if(z.negative_lambda){s.neg++;if(z.needs_lp){s.lp++;
  #pragma omp critical
  {cout<<"UNRESOLVED_SINGULAR masks=";for(int i=0;i<5;i++)cout<<M[i]<<",";cout<<" lambda="<<z.lam<<"\n";}
 }else if(z.unique&&z.all_positive){s.bad++;
  #pragma omp critical
  {cout<<"NEGATIVE_INTERIOR masks=";for(int i=0;i<5;i++)cout<<M[i]<<",";cout<<" centre="<<(FULL^(M[0]|M[1]|M[2]|M[3]|M[4]))<<" lambda="<<z.lam<<" w="<<z.w<<"\n";}
 }}
}
static void setup(){
 int n1=0,n2=0;
 for(int x=0;x<N;x++)for(int y=0;y<N;y++){int z=x^y;if(!z)f[x][y]=0;else{int det=((z&1)&((z>>3)&1))^(((z>>1)&1)&((z>>2)&1));f[x][y]=det?-9:10;if(x<y)(det?n2:n1)++;}}
 if(n1!=72||n2!=48){cerr<<"FAIL pair census "<<n1<<" "<<n2<<"\n";exit(2);}
 for(int x=0;x<N;x++){total_f[x]=0;for(int y=0;y<N;y++)total_f[x]+=f[x][y];if(total_f[x]!=36){cerr<<"FAIL row sum\n";exit(2);}}
 phi[0]=0;for(int S=1;S<NS;S++){int b=S&-S,x=__builtin_ctz((unsigned)b),T=S^b;for(int y=0;y<N;y++)h[S][y]=h[T][y]+f[y][x];phi[S]=phi[T]+total_f[x]-2*h[T][x];}
 for(int A=1;A<FULL;A++){int ca=FULL^A,z=cross(A,ca);if(z!=phi[A]||z<24){cerr<<"FAIL phi at "<<A<<" "<<z<<" "<<phi[A]<<"\n";exit(2);}}
 mt19937 rng(123456);for(int t=0;t<10000;t++){int A=rng()&FULL,B=rng()&FULL,z=0;for(int x=0;x<N;x++)if(A>>x&1)for(int y=0;y<N;y++)if(B>>y&1)z+=f[x][y];if(z!=cross(A,B)){cerr<<"FAIL cross\n";exit(2);}}
 // Direct original distance evaluation cross-check of the Gram formula.
 for(int t=0;t<5000;t++){
  int M[5]={};for(int x=0;x<N;x++){int v=rng()%6;if(v)M[v-1]|=1<<x;}int use=M[0]|M[1]|M[2]|M[3]|M[4],G[5][5];for(int i=0;i<5;i++)for(int j=0;j<5;j++)G[i][j]=(i==j?phi[M[i]]:cross(M[i],M[j]));
  int w[5];for(int j=0;j<5;j++)w[j]=rng()%7;long long qg=0,qd=0,s1=0,s2=0;
  for(int i=0;i<5;i++)for(int j=0;j<5;j++)qg+=(long long)w[i]*w[j]*G[i][j];
  for(int x=0;x<N;x++)for(int y=x+1;y<N;y++){int ix=0,iy=0;for(int j=0;j<5;j++){if(M[j]>>x&1)ix=j+1;if(M[j]>>y&1)iy=j+1;}long long d=(ix? w[ix-1]:0)+(iy?w[iy-1]:0);if(ix==iy)d=0;qd+=(long long)f[x][y]*d*d;if(f[x][y]==10)s1+=d*d;else s2+=d*d;}
  if(qg!=qd||qd!=10*s1-9*s2||((use)&FULL)!=use){cerr<<"FAIL direct Q identity t="<<t<<" gram="<<qg<<" direct="<<qd<<"\n";exit(2);}
 }
 cerr<<"SETUP PASS: 72/48 classes, row sums 36, all Phi>=24, 10000 exact cross checks, 5000 direct-Q checks\n";
}
int main(){
 setup();vector<vector<int>> neg(NS);long long negpairs=0;
 for(int A=1;A<NS;A++){int ca=FULL^A;for(int B=ca;B;B=(B-1)&ca)if(cross(A,B)<0){neg[A].push_back(B);negpairs++;}}
 cerr<<"Negative ordered disjoint pairs="<<negpairs<<"\n";
 // Sector 1: at least one negative triangle. Numeric order A<B<C chooses each
 // triangle once; D<E removes permutation of the two other leaves. Multiple
 // triangles in one placement merely cause harmless repetition.
 uint64_t triangles=0,assign=0,conn=0,disconn=0;Stats ts;
 #pragma omp parallel
 {uint64_t tl=0,al=0,cl=0,dl=0;Stats sl;
  #pragma omp for schedule(dynamic,8)
  for(int A=1;A<NS;A++){int ca=FULL^A;
   for(int B=ca;B;B=(B-1)&ca){if(B<=A)continue;int ab=cross(A,B);if(ab>=0)continue;int r=ca^B;
    for(int C=r;C;C=(C-1)&r){if(C<=B)continue;int ac=cross(A,C);if(ac<0&&cross(B,C)<0){
     tl++;int rem=r^C;
     for(int D=rem;D;D=(D-1)&rem){int rem2=rem^D;
      for(int E=rem2;E;E=(E-1)&rem2){if(E<=D)continue;al++;int M[5]={A,B,C,D,E},G[5][5];
       for(int i=0;i<5;i++)for(int j=0;j<5;j++)G[i][j]=(i==j?phi[M[i]]:cross(M[i],M[j]));
       if(!connected5(G)){dl++;continue;}cl++;check_one(M,sl);
      }
     }
    }
    }
   }
  }
  #pragma omp critical
  {triangles+=tl;assign+=al;conn+=cl;disconn+=dl;ts.tests+=sl.tests;ts.uniq+=sl.uniq;ts.sing+=sl.sing;ts.inco+=sl.inco;ts.neg+=sl.neg;ts.bad+=sl.bad;ts.lp+=sl.lp;}
 }
 cout<<"TRIANGLE triangles="<<triangles<<" assignments="<<assign<<" connected="<<conn<<" disconnected="<<disconn<<" KKT="<<ts.tests<<" unique="<<ts.uniq<<" singular_consistent="<<ts.sing<<" inconsistent="<<ts.inco<<" negative_lambda="<<ts.neg<<" negative_positive="<<ts.bad<<" singular_needing_LP="<<ts.lp<<"\n";
 // Sector 2: an exact negative C5. A is the smallest mask, and B<E fixes
 // orientation. All ten pair signs are checked, so there are no omissions or
 // duplicates within this sector.
 uint64_t cycles=0;Stats cs;
 #pragma omp parallel
 {uint64_t cl=0;Stats sl;
  #pragma omp for schedule(dynamic,16)
  for(int A=1;A<NS;A++){
   for(int B:neg[A]){if(B<=A)continue;int used=A|B;
    for(int C:neg[B]){if(C<=A||(C&used)||cross(A,C)<0)continue;int used2=used|C;
     for(int D:neg[C]){if(D<=A||(D&used2)||cross(A,D)<0||cross(B,D)<0)continue;int used3=used2|D;
      for(int E:neg[D]){if(E<=B||(E&used3)||cross(E,A)>=0||cross(B,E)<0||cross(C,E)<0)continue;
       int M[5]={A,B,C,D,E};cl++;check_one(M,sl);
      }
     }
    }
   }
  }
  #pragma omp critical
  {cycles+=cl;cs.tests+=sl.tests;cs.uniq+=sl.uniq;cs.sing+=sl.sing;cs.inco+=sl.inco;cs.neg+=sl.neg;cs.bad+=sl.bad;cs.lp+=sl.lp;}
 }
 cout<<"C5 placements="<<cycles<<" KKT="<<cs.tests<<" unique="<<cs.uniq<<" singular_consistent="<<cs.sing<<" inconsistent="<<cs.inco<<" negative_lambda="<<cs.neg<<" negative_positive="<<cs.bad<<" singular_needing_LP="<<cs.lp<<"\n";
 if(triangles!=141568||assign!=478493088||conn!=28503536){cout<<"INCOMPLETE: triangle census mismatch\n";return 2;}
 if(overflow_flag.load()){cout<<"INCOMPLETE: guarded 128-bit overflow\n";return 2;}
 if(ts.bad||cs.bad||ts.lp||cs.lp){cout<<"INCOMPLETE: unresolved or negative case\n";return 1;}
 cout<<"PASS: every connected negative graph is covered; no negative full-simplex stationary point exists.\n";
}

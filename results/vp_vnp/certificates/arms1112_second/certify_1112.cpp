// Exhaustive exact certificate for the six-vertex tree with arms (1,1,1,2).
// Build: g++ -O3 -march=native -fopenmp certify_1112.cpp -o certify_1112
// Run:   OMP_NUM_THREADS=4 ./certify_1112 triangle   (or path)
//
// All acceptance decisions use integer arithmetic. The integer types are not
// used to approximate rational arithmetic: the determinant formulas and their
// bounds are documented in results/proof.md.
#include <algorithm>
#include <array>
#include <atomic>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <omp.h>
#include <string>

static constexpr int N=16, NS=1<<N, FULL=NS-1;
static int f[N][N],h[NS][N],phi[NS];
static inline int cross(int A,int B){
 int z=0;while(B){int x=__builtin_ctz((unsigned)B);B&=B-1;z+=h[A][x];}return z;
}
static void init_tables(){
 for(int x=0;x<N;x++)for(int y=0;y<N;y++){
  int z=x^y;if(!z)f[x][y]=0;else{
   int det=((z&1)&((z>>3)&1))^(((z>>1)&1)&((z>>2)&1));
   f[x][y]=det?-9:10;
  }
 }
 for(int x=0;x<N;x++){
  int total=0;for(int y=0;y<N;y++)total+=f[x][y];
  // Phi(S) is accumulated below using total row sums = 36.
  h[0][x]=0; (void)total;
 }
 for(int S=1;S<NS;S++){
  int b=S&-S,x=__builtin_ctz((unsigned)b),T=S^b;
  int total=0;for(int y=0;y<N;y++){h[S][y]=h[T][y]+f[y][x];total+=f[x][y];}
  phi[S]=phi[T]+total-2*h[T][x];
 }
}

static void selftest_tables_and_direct_q(){
 int n1=0,n2=0;
 for(int x=0;x<N;x++)for(int y=x+1;y<N;y++){
  n1+=(f[x][y]==10);n2+=(f[x][y]==-9);
 }
 if(n1!=72||n2!=48){fprintf(stderr,"rank-class self-test failed\n");exit(2);}
 for(int S=1;S<NS;S++){
  int direct=0;for(int x=0;x<N;x++)for(int y=x+1;y<N;y++)
   if(((S>>x)^(S>>y))&1)direct+=f[x][y];
  if(phi[S]!=direct){fprintf(stderr,"Phi self-test failed at %d\n",S);exit(2);}
 }
 uint32_t z=1112;
 for(int trial=0;trial<1000;trial++){
  int lab[N],w[5];
  for(int i=0;i<N;i++){z=1664525*z+1013904223;lab[i]=z%6;}
  for(int i=0;i<5;i++){z=1664525*z+1013904223;w[i]=(z%11)-5;}
  int b[6]={};for(int i=0;i<N;i++)b[lab[i]]|=1<<i;
  int sp[5]={b[1],b[2],b[3],b[4]|b[5],b[5]},G[5][5];
  for(int i=0;i<5;i++)G[i][i]=phi[sp[i]];
  for(int i=0;i<5;i++)for(int j=i+1;j<5;j++)G[i][j]=G[j][i]=(i==3&&j==4)?cross(sp[4],FULL^sp[3]):cross(sp[i],sp[j]);
  int parent[6]={-1,0,0,0,0,4},level[6]={0,1,1,1,1,2},depth[6];
  depth[0]=0;depth[1]=w[0];depth[2]=w[1];depth[3]=w[2];depth[4]=w[3];depth[5]=w[3]+w[4];
  int d[6][6];
  for(int i=0;i<6;i++)for(int j=0;j<6;j++){
   int x=i,y=j;while(level[x]>level[y])x=parent[x];while(level[y]>level[x])y=parent[y];
   while(x!=y){x=parent[x];y=parent[y];}
   d[i][j]=depth[i]+depth[j]-2*depth[x];
  }
  int qd=0,qg=0;for(int x=0;x<N;x++)for(int y=x+1;y<N;y++)qd+=f[x][y]*d[lab[x]][lab[y]]*d[lab[x]][lab[y]];
  for(int i=0;i<5;i++)for(int j=0;j<5;j++)qg+=G[i][j]*w[i]*w[j];
  if(qd!=qg){fprintf(stderr,"direct-distance/Gram self-test failed at trial %d: %d != %d\n",trial,qd,qg);exit(2);}
 }
}

struct Stats {
 uint64_t generated=0,nonempty=0,disconnected=0,signed_ok=0,kkt=0;
 uint64_t no_stationary=0,nonpositive_w=0,singular=0,zero_lambda=0,negative=0;
 uint64_t skipped_triangle=0,wrong_sector=0,failures=0;
};
static Stats stats[16][16]; // [sector][OpenMP thread], no shared counter writes
static FILE *singular_file=nullptr;
static FILE *negative_file=nullptr;
static FILE *audit_file=nullptr;

// Bareiss' fraction-free algorithm. All minors fit int64 (see proof);
// products before exact division use int128.
static inline int64_t det5(const int G[5][5],int replace_row=-1){
 int64_t a[5][5];
 for(int i=0;i<5;i++)for(int j=0;j<5;j++)a[i][j]=(i==replace_row?1:G[i][j]);
 int64_t previous=1;int sign=1;
 for(int k=0;k<4;k++){
  int p=k;while(p<5&&a[p][k]==0)p++;
  if(p==5)return 0;
  if(p!=k){for(int j=k;j<5;j++)std::swap(a[p][j],a[k][j]);sign=-sign;}
  int64_t pivot=a[k][k];
  for(int i=k+1;i<5;i++)for(int j=k+1;j<5;j++){
   __int128 num=(__int128)a[i][j]*pivot-(__int128)a[i][k]*a[k][j];
   if(previous!=1)num/=previous;
   a[i][j]=(int64_t)num;
  }
  for(int i=k+1;i<5;i++){a[i][k]=0;a[k][i]=a[k][i];}
  previous=pivot;
 }
 return sign*a[4][4];
}

// One elimination gives det(G) and, for nonsingular G, v=adj(G)*ones.
// Bareiss transforms [G|ones] to [U|r], and U*v=det(G)*r is then
// back-solved exactly. All quotients are integers.
static int64_t det_and_v(const int G[5][5],int64_t v[5]){
 int64_t a[5][5],r[5];
 for(int i=0;i<5;i++){r[i]=1;for(int j=0;j<5;j++)a[i][j]=G[i][j];}
 int64_t previous=1;int sign=1;
 for(int k=0;k<4;k++){
  int p=k;while(p<5&&a[p][k]==0)p++;
  if(p==5){for(int i=0;i<5;i++)v[i]=0;return 0;}
  if(p!=k){for(int j=k;j<5;j++)std::swap(a[p][j],a[k][j]);std::swap(r[p],r[k]);sign=-sign;}
  int64_t pivot=a[k][k];
  for(int i=k+1;i<5;i++){
   int64_t old=a[i][k];
   for(int j=k+1;j<5;j++){
    __int128 num=(__int128)a[i][j]*pivot-(__int128)old*a[k][j];
    if(previous!=1)num/=previous;a[i][j]=(int64_t)num;
   }
   __int128 num=(__int128)r[i]*pivot-(__int128)old*r[k];
   if(previous!=1)num/=previous;r[i]=(int64_t)num;a[i][k]=0;
  }
  previous=pivot;
 }
 int64_t det=sign*a[4][4];
 if(det==0){for(int i=0;i<5;i++)v[i]=0;return 0;}
 for(int i=4;i>=0;i--){
  __int128 num=(__int128)det*r[i];
  for(int j=i+1;j<5;j++)num-=(__int128)a[i][j]*v[j];
  if(a[i][i]==0||num%a[i][i]!=0){fprintf(stderr,"adjugate back-solve divisibility failure\n");exit(2);}
  v[i]=(int64_t)(num/a[i][i]);
 }
 return det;
}

static int64_t det5_permutations(const int G[5][5],int replace_row=-1){
 int p[5]={0,1,2,3,4};int64_t total=0;
 do{
  int inv=0;for(int i=0;i<5;i++)for(int j=i+1;j<5;j++)inv+=(p[i]>p[j]);
  int64_t term=(inv&1)?-1:1;
  for(int i=0;i<5;i++)term*=(i==replace_row?1:G[i][p[i]]);
  total+=term;
 }while(std::next_permutation(p,p+5));
 return total;
}
static void selftest_determinants(){
 uint32_t z=8128;
 for(int trial=0;trial<200;trial++){
  int G[5][5];for(int i=0;i<5;i++)for(int j=0;j<5;j++){
   z=1664525*z+1013904223;G[i][j]=(int)(z%41)-20;
  }
  for(int r=-1;r<5;r++)if(det5(G,r)!=det5_permutations(G,r)){
   fprintf(stderr,"Bareiss mismatch at trial %d row %d: %lld != %lld\n",trial,r,
    (long long)det5(G,r),(long long)det5_permutations(G,r));exit(2);
  }
  int64_t vv[5],det=det_and_v(G,vv);
  if(det!=det5_permutations(G)){
   fprintf(stderr,"combined determinant mismatch at trial %d\n",trial);exit(2);
  }
  int GT[5][5];for(int i=0;i<5;i++)for(int j=0;j<5;j++)GT[i][j]=G[j][i];
  if(det!=0)for(int i=0;i<5;i++)if(vv[i]!=det5_permutations(GT,i)){
   fprintf(stderr,"combined adjugate mismatch at trial %d column %d: %lld != %lld\n",trial,i,
    (long long)vv[i],(long long)det5_permutations(GT,i));exit(2);
  }
 }
}

static inline bool negative_connected(const int G[5][5]){
 int seen=1,front=1;
 while(front){int i=__builtin_ctz((unsigned)front);front&=front-1;
  for(int j=0;j<5;j++)if(i!=j&&G[i][j]<0&&!(seen>>j&1)){seen|=1<<j;front|=1<<j;}
 }
 return seen==31;
}

// Constraints from negative entries: nested D--V needs equal signs;
// every other negative entry needs unequal signs.
static inline bool signing_sat(const int G[5][5]){
 int p[5]={0,1,2,3,4},par[5]={0,0,0,0,0};
 // par[v] = sign(v) xor sign(parent[v]); trees have height at most five.
 auto find=[&](int a){int root=a,x=0;while(p[root]!=root){x^=par[root];root=p[root];}
  return std::pair<int,int>(root,x);
 };
 for(int i=0;i<5;i++)for(int j=i+1;j<5;j++)if(G[i][j]<0){
  auto ri=find(i),rj=find(j);int want=((i==3&&j==4)?0:1);
  if(ri.first==rj.first){if((ri.second^rj.second)!=want)return false;continue;}
  p[ri.first]=rj.first;par[ri.first]=ri.second^rj.second^want;
 }
 return true;
}

static void selftest_signing(){
 for(int edges=0;edges<(1<<10);edges++){
  int G[5][5]={},b=0;
  for(int i=0;i<5;i++)for(int j=i+1;j<5;j++){
   G[i][j]=G[j][i]=((edges>>b)&1)?-1:0;b++;
  }
  bool brute=false;
  for(int signs=0;signs<32&&!brute;signs++){
   bool ok=true;
   for(int i=0;i<5&&ok;i++)for(int j=i+1;j<5;j++)if(G[i][j]<0){
    bool si=(signs>>i)&1,sj=(signs>>j)&1;
    bool same=(si==sj),want_same=(i==3&&j==4);
    if(same!=want_same){ok=false;break;}
   }
   if(ok)brute=true;
  }
  if(brute!=signing_sat(G)){
   fprintf(stderr,"signing self-test mismatch on graph %d\n",edges);exit(2);
  }
  if(!brute&&negative_connected(G)){
   bool cover=false;
   // Disjoint split triangles: at most one of nodes 3=D,4=V.
   for(int i=0;i<5;i++)for(int j=i+1;j<5;j++)for(int k=j+1;k<5;k++)
    if((i>=3)+(j>=3)+(k>=3)<=1&&G[i][j]<0&&G[i][k]<0&&G[j][k]<0)cover=true;
   int arms[3]={0,1,2};
   // Mixed triangle after contracting the negative nested edge.
   if(G[3][4]<0)for(int x=0;x<3;x++)for(int y=0;y<3;y++)if(x!=y&&G[x][y]<0){
    if(G[x][3]<0&&G[x][4]>=0&&G[y][4]<0&&G[y][3]>=0)cover=true;
   }
   // C5 on D-X-V-Y-Z-D with nonadjacent D,V.
   if(G[3][4]>=0)do{
    int X=arms[0],Y=arms[1],Z=arms[2];
    if(G[3][X]<0&&G[X][4]<0&&G[4][Y]<0&&G[Y][Z]<0&&G[Z][3]<0)cover=true;
   }while(std::next_permutation(arms,arms+3));
   if(!cover){fprintf(stderr,"sector coverage failed on graph %d\n",edges);exit(2);}
  }
 }
}

static void log_instance(FILE *out,const char *kind,int sector,const int sp[5],const int G[5][5],
                         int64_t det=0,int64_t den=0,const int64_t v[5]=nullptr){
 #pragma omp critical
 {
  fprintf(out,"%s sector=%d splits=%d,%d,%d,%d,%d G=",kind,sector,sp[0],sp[1],sp[2],sp[3],sp[4]);
  for(int i=0;i<5;i++)for(int j=0;j<5;j++)fprintf(out,"%d%c",G[i][j],(i==4&&j==4)?' ':',');
  if(v){fprintf(out,"det=%lld V=%lld v=",(long long)det,(long long)den);
   for(int i=0;i<5;i++)fprintf(out,"%lld%c",(long long)v[i],i==4?'\n':',');}
  else fprintf(out,"\n");
  fflush(out);
 }
}

// sp=(A,B,C,D=U+V,V); all six blocks nonempty is checked by callers.
static inline void process(int sector,const int sp[5]){
 Stats &st=stats[sector][omp_get_thread_num()];st.generated++;
 int block[5]={sp[0],sp[1],sp[2],sp[3]^sp[4],sp[4]};
 bool valid=((sp[3]&sp[4])==sp[4]);
 for(int i=0;i<5;i++){if(!block[i])valid=false;
  for(int j=i+1;j<5;j++)if(block[i]&block[j])valid=false;}
 if(!valid){st.failures++;
  #pragma omp critical
  {fprintf(negative_file,"INVALID_PLACEMENT sector=%d splits=%d,%d,%d,%d,%d\n",
           sector,sp[0],sp[1],sp[2],sp[3],sp[4]);}
  return;
 }
 int G[5][5];for(int i=0;i<5;i++)G[i][i]=phi[sp[i]];
 for(int i=0;i<5;i++)for(int j=i+1;j<5;j++){
  int z=(i==3&&j==4)?cross(sp[4],FULL^sp[3]):cross(sp[i],sp[j]);
  G[i][j]=G[j][i]=z;
 }
 // The k<=5 theorem proves every disconnected component on <=4 edges;
 // nonnegative cross-component entries only increase Q on the orthant.
 if(!negative_connected(G)){st.disconnected++;return;}
 if(signing_sat(G)){st.signed_ok++;return;}
 st.kkt++;
 if(st.kkt%100000==0)log_instance(audit_file,"KKT",sector,sp,G);
 int64_t vv[5],V=0,det=det_and_v(G,vv);for(int i=0;i<5;i++)V+=vv[i];
 if(det!=0){
  // Independent substitution into every original linear equation. This,
  // rather than a floating solve, justifies both weights and lambda.
  for(int i=0;i<5;i++){
   __int128 lhs=0;for(int j=0;j<5;j++)lhs+=(__int128)G[i][j]*vv[j];
   if(lhs!=det){st.failures++;log_instance(negative_file,"EQUATION_FAILURE",sector,sp,G,det,V,vv);break;}
  }
 }
 if(det==0){st.singular++;log_instance(singular_file,"SINGULAR",sector,sp,G);return;}
 if(V==0){st.no_stationary++;return;} // sigma=0 with invertible G.
 bool pos=true;for(int i=0;i<5;i++)if(vv[i]==0||((vv[i]>0)!=(V>0)))pos=false;
 if(!pos){st.nonpositive_w++;return;}
 if((det>0)==(V>0))return; // lambda=det/V >=0; det cannot be zero here after branch.
 st.negative++;log_instance(negative_file,"NEGATIVE",sector,sp,G,det,V,vv);
}

static void run_triangles(int firstA,int lastA,bool centre_empty){
 uint64_t triples=0;double start=omp_get_wtime();
 #pragma omp parallel for schedule(dynamic,2) reduction(+:triples)
 for(int A=firstA;A<=lastA;A++){
  int ca=FULL^A;
  for(int B=ca;B;B=(B-1)&ca){
   if(!(A<B))continue;int ab=cross(A,B);if(ab>=0)continue;
   int r=ca^B;
   for(int C=r;C;C=(C-1)&r){
    if(!(B<C))continue;if(cross(A,C)>=0||cross(B,C)>=0)continue;
    triples++;int M[3]={A,B,C};
    // Sector 0: the three short arms are A<B<C. U,V,centre partition rest.
    int rem=FULL^(A|B|C);
    for(int U=rem;U;U=(U-1)&rem){int r2=rem^U;
     if(centre_empty){
      if(r2){int sp[5]={A,B,C,rem,r2};process(0,sp);}
     }else for(int V=r2;V;V=(V-1)&r2){int centre=r2^V;if(!centre)continue;
      int sp[5]={A,B,C,U|V,V};process(0,sp);
     }}
    // Sectors 1..3: unique D in the negative triangle; other two are arms.
    for(int di=0;di<3;di++){
     int D=M[di],X=M[(di+1)%3],Y=M[(di+2)%3];if(X>Y)std::swap(X,Y);
     int outside=FULL^(D|X|Y);
     for(int V=D;V;V=(V-1)&D){int U=D^V;if(!U)continue;
      if(centre_empty){
       if(outside){int sp[5]={X,Y,outside,D,V};process(1+di,sp);}
      }else for(int R=outside;R;R=(R-1)&outside){int centre=outside^R;if(!centre)continue;
       int sp[5]={X,Y,R,D,V};process(1+di,sp);
      }}
    }
    // Sectors 4..6: unique V in the negative triangle; other two are arms.
    for(int vi=0;vi<3;vi++){
     int V=M[vi],X=M[(vi+1)%3],Y=M[(vi+2)%3];if(X>Y)std::swap(X,Y);
     int outside=FULL^(V|X|Y);
     for(int U=outside;U;U=(U-1)&outside){int r2=outside^U;
      if(centre_empty){
       if(r2){int sp[5]={X,Y,r2,U|V,V};process(4+vi,sp);}
      }else for(int R=r2;R;R=(R-1)&r2){int centre=r2^R;if(!centre)continue;
       int sp[5]={X,Y,R,U|V,V};process(4+vi,sp);
      }}
    }
   }
  }
 }
 fprintf(stderr,"triangle enumeration: triples=%llu seconds=%.3f\n",(unsigned long long)triples,omp_get_wtime()-start);
}

static void run_paths(int firstA,int lastA,bool centre_empty){
 uint64_t cores=0;double start=omp_get_wtime();
 #pragma omp parallel for schedule(dynamic,2) reduction(+:cores)
 for(int P1=firstA;P1<=lastA;P1++){
  int c1=FULL^P1;
  for(int P2=c1;P2;P2=(P2-1)&c1){
   int ab=cross(P1,P2);if(ab>=0)continue;int c2=c1^P2;
   for(int P3=c2;P3;P3=(P3-1)&c2){
    int bc=cross(P2,P3);if(bc>=0)continue;int ac=cross(P1,P3),c3=c2^P3;
    for(int P4=c3;P4;P4=(P4-1)&c3){
     int cd=cross(P3,P4);if(cd>=0)continue;cores++;
     int bd=cross(P2,P4),outside=c3^P4;
     // Mixed sector U=P1,X=P2,Y=P3,V=P4. Every defining sign
     // is independent of the remaining arm/centre split.
     bool mixed=(ab+bd<0&&bd>=0&&ac+cd>=0&&
                 cross(P4,FULL^P1^P4)<0);
     int p2outside=cross(P2,outside);
     auto do_R=[&](int R){
      if(mixed){
       int sp[5]={P2,P3,R,P1|P4,P4};process(7,sp);
      }
      // C5 sector X=P1,V=P2,Y=P3,Z=P4,U=R. The three core
      // path edges are negative; these are the other cycle conditions.
      int rp1=cross(R,P1),rp4=cross(R,P4);
      if(ab+rp1<0&&bd+rp4<0&&
         ab+bc+bd+p2outside-cross(R,P2)>=0){
       int sp[5]={P1,P3,P4,R|P2,P2};process(8,sp);
      }
     };
     if(centre_empty){
      if(outside)do_R(outside);
     }else for(int R=outside;R;R=(R-1)&outside){
      int centre=outside^R;if(!centre)continue;do_R(R);
     }
    }
   }
  }
 }
 fprintf(stderr,"path enumeration: cores=%llu seconds=%.3f\n",(unsigned long long)cores,omp_get_wtime()-start);
}

static Stats aggregate[9];
static void init_stats(){for(auto &row:stats)for(auto &s:row)s=Stats();}
static void print_stats(){
 for(auto &s:aggregate)s=Stats();
 for(int sec=0;sec<9;sec++)for(int thr=0;thr<16;thr++){
  auto &a=aggregate[sec];const auto &s=stats[sec][thr];
  #define ADD(field) a.field+=s.field
  ADD(generated);ADD(nonempty);ADD(disconnected);ADD(signed_ok);ADD(kkt);
  ADD(no_stationary);ADD(nonpositive_w);ADD(singular);ADD(zero_lambda);
  ADD(negative);ADD(skipped_triangle);ADD(wrong_sector);ADD(failures);
  #undef ADD
 }
 Stats total;
 for(auto&s:aggregate){total.generated+=s.generated;total.disconnected+=s.disconnected;
  total.signed_ok+=s.signed_ok;total.kkt+=s.kkt;total.no_stationary+=s.no_stationary;
  total.nonpositive_w+=s.nonpositive_w;total.singular+=s.singular;total.zero_lambda+=s.zero_lambda;
  total.negative+=s.negative;total.skipped_triangle+=s.skipped_triangle;total.wrong_sector+=s.wrong_sector;total.failures+=s.failures;}
 for(int sec=0;sec<9;sec++){auto&s=aggregate[sec];fprintf(stderr,"sector %d generated=%llu disconnected=%llu signed_ok=%llu kkt=%llu singular=%llu negative=%llu skipped_triangle=%llu wrong_sector=%llu\n",sec,(unsigned long long)s.generated,(unsigned long long)s.disconnected,(unsigned long long)s.signed_ok,(unsigned long long)s.kkt,(unsigned long long)s.singular,(unsigned long long)s.negative,(unsigned long long)s.skipped_triangle,(unsigned long long)s.wrong_sector);}
 fprintf(stderr,"TOTAL generated=%llu disconnected=%llu signed_ok=%llu kkt=%llu no_stationary=%llu nonpositive_w=%llu singular=%llu zero_lambda=%llu negative=%llu skipped_triangle=%llu wrong_sector=%llu failures=%llu\n",
  (unsigned long long)total.generated,(unsigned long long)total.disconnected,(unsigned long long)total.signed_ok,(unsigned long long)total.kkt,
  (unsigned long long)total.no_stationary,(unsigned long long)total.nonpositive_w,(unsigned long long)total.singular,
  (unsigned long long)total.zero_lambda,(unsigned long long)total.negative,(unsigned long long)total.skipped_triangle,(unsigned long long)total.wrong_sector,
  (unsigned long long)total.failures);
}

int main(int argc,char**argv){
 if(argc<2||(std::string(argv[1])!="triangle"&&std::string(argv[1])!="path"&&std::string(argv[1])!="emptycentre")){
  fprintf(stderr,"usage: %s triangle|path|emptycentre\n",argv[0]);return 2;
 }
 std::string mode=argv[1];
 int first=argc>2?atoi(argv[2]):1,last=argc>3?atoi(argv[3]):FULL;
 if(first<1||last>FULL||first>last){fprintf(stderr,"bad mask range\n");return 2;}
 init_tables();init_stats();selftest_tables_and_direct_q();selftest_determinants();selftest_signing();
 if(mode=="triangle"){
  singular_file=fopen("results/singular_triangle.txt","w");negative_file=fopen("results/negative_triangle.txt","w");
  audit_file=fopen("results/kkt_audit_triangle.txt","w");
 }else if(mode=="path"){
  singular_file=fopen("results/singular_path.txt","w");negative_file=fopen("results/negative_path.txt","w");
  audit_file=fopen("results/kkt_audit_path.txt","w");
 }else{
  singular_file=fopen("results/singular_emptycentre.txt","w");negative_file=fopen("results/negative_emptycentre.txt","w");
  audit_file=fopen("results/kkt_audit_emptycentre.txt","w");
 }
 if(!singular_file||!negative_file||!audit_file){perror("output");return 2;}
 // Determinant identity self-test: star3 extended with two zero-like blocks is
 // not used; test all identity matrix cofactors directly.
 int I[5][5]={{1,0,0,0,0},{0,1,0,0,0},{0,0,1,0,0},{0,0,0,1,0},{0,0,0,0,1}};
 if(det5(I)!=1){fprintf(stderr,"det self-test failed\n");return 2;}
 for(int i=0;i<5;i++)if(det5(I,i)!=1){fprintf(stderr,"adjugate self-test failed\n");return 2;}
 if(mode=="triangle")run_triangles(first,last,false);
 else if(mode=="path")run_paths(first,last,false);
 else{run_triangles(first,last,true);run_paths(first,last,true);}
 print_stats();fclose(singular_file);fclose(negative_file);
 uint64_t bad=0;for(auto &s:aggregate)bad+=s.negative+s.failures+s.singular;
 fclose(audit_file);
 return bad?1:0;
}

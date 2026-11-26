// Exact certificate for the exceptional empty-centre case of arms (1,1,1,2).
// Here R is empty and X1,X2,X3,U,V all have nonempty fibres. Cell 0 is
// normalized to short leaf X1, leaving 72*2=144 residual actions.
// Build: g++ -O3 -fopenmp -std=c++17 b1112_empty_centre.cpp -o b1112_empty_centre
// Run:   ./b1112_empty_centre > b1112_empty_centre.out
// No floating point is used. See b1112_proof.md.
#include <algorithm>
#include <array>
#include <atomic>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <numeric>
#include <string>
#include <vector>
#ifdef _OPENMP
#include <omp.h>
#endif

using namespace std;
using i64 = long long;
using i128 = __int128_t;

static string s128(i128 x) {
    if (x == 0) return "0";
    bool neg = x < 0; if (neg) x = -x;
    string s;
    while (x) { s.push_back(char('0' + x % 10)); x /= 10; }
    if (neg) s.push_back('-');
    reverse(s.begin(), s.end()); return s;
}

// The grid is indexed by row,column in 0..3.  The cell (0,0) is matrix 0.
static int cell_id[4][4];
static int cells[16][2];
static int block1[9], block2[6], pos_block1[16], pos_block2[16];

struct Action {
    array<uint8_t,16> src;  // new position i takes old position src[i]
    array<uint8_t,6> lab;   // followed by this label permutation
};

static vector<Action> actions;
static array<array<uint8_t,6>,6> leaf_perms;

static void make_grid() {
    const int U[4] = {0,6,11,13};
    const int V[4] = {0,7,9,14};
    // Internally we use cell ids 0..15 in row-major order, not matrix integer ids.
    for (int r=0;r<4;r++) for (int c=0;c<4;c++) {
        int id=4*r+c; cell_id[r][c]=id; cells[id][0]=r; cells[id][1]=c;
    }
    // Nine cells differing in both coordinates from cell zero (rank-one partners).
    int n=0;
    for (int r=1;r<4;r++) for (int c=1;c<4;c++) block1[n++]=cell_id[r][c];
    // Six cells sharing the row or column of cell zero (rank-two partners).
    n=0;
    for (int c=1;c<4;c++) block2[n++]=cell_id[0][c];
    for (int r=1;r<4;r++) block2[n++]=cell_id[r][0];
    fill(begin(pos_block1),end(pos_block1),255);
    fill(begin(pos_block2),end(pos_block2),255);
    for(int i=0;i<9;i++)pos_block1[block1[i]]=i;
    for(int i=0;i<6;i++)pos_block2[block2[i]]=i;
}

static void perms4_rec(int at, array<int,4>& p, array<bool,4>& used,
                       vector<array<int,4>>& out) {
    if(at==4){out.push_back(p);return;}
    for(int x=0;x<4;x++)if(!used[x]){
        used[x]=true;p[at]=x;perms4_rec(at+1,p,used,out);used[x]=false;
    }
}

static void perms3_rec(int at, array<int,3>& p, array<bool,3>& used,
                       vector<array<int,3>>& out) {
    if(at==3){out.push_back(p);return;}
    for(int x=0;x<3;x++)if(!used[x]){
        used[x]=true;p[at]=x;perms3_rec(at+1,p,used,out);used[x]=false;
    }
}

static void make_actions() {
    vector<array<int,4>> p4; array<int,4> a4{}; array<bool,4> u4{};
    perms4_rec(0,a4,u4,p4);
    vector<array<int,3>> p3; array<int,3> a3{}; array<bool,3> u3{};
    perms3_rec(0,a3,u3,p3);
    // Residual stabilizer of cell zero: row and column perms fixing zero, plus transpose.
    vector<array<int,16>> geo;
    for(auto const& rp:p4)if(rp[0]==0)for(auto const& cp:p4)if(cp[0]==0) {
        // Action on a map is (sigma.x)_(r,c)=x_(rp[r],cp[c]); so src=rp,cp.
        array<int,16> p{};
        for(int r=0;r<4;r++)for(int c=0;c<4;c++)p[cell_id[r][c]]=cell_id[rp[r]][cp[c]];
        geo.push_back(p);
    }
    int base=geo.size();
    for(int k=0;k<base;k++) {
        auto p=geo[k]; array<int,16> q{};
        for(int r=0;r<4;r++)for(int c=0;c<4;c++)q[cell_id[r][c]]=p[cell_id[c][r]];
        geo.push_back(q);
    }
    if(geo.size()!=72){fprintf(stderr,"bad stabilizer size %zu\n",geo.size());exit(2);}
    int leaf_index=0;
    for(auto const& q:p3) {
        leaf_perms[leaf_index++]={0,uint8_t(q[0]+1),uint8_t(q[1]+1),uint8_t(q[2]+1),4,5};
    }
    for(auto const& p:geo)for(auto const& lp:leaf_perms) {
        if(lp[1]!=1)continue; // residual stabilizer of the normalized label cell0=X1
        Action a{}; for(int i=0;i<16;i++)a.src[i]=p[i];a.lab=lp;actions.push_back(a);
    }
    if(actions.size()!=144){fprintf(stderr,"bad residual action count\n");exit(2);}
}

struct FirstRep { uint32_t enc; vector<uint16_t> stab; };
static vector<FirstRep> first_reps;

static void digits_of(uint32_t code,int n,uint8_t* d) {
    // Label zero is forbidden; base-5 digits represent labels X1,X2,X3,U,V = 1..5.
    for(int i=n-1;i>=0;i--){d[i]=1+code%5;code/=5;}
}

static void build_first_reps() {
    const uint32_t total=1953125; // 5^9
    uint64_t raw=0;
    for(uint32_t code=0;code<total;code++) {
        uint8_t d[9];digits_of(code,9,d);
        vector<uint16_t> stab; bool canonical=true;
        for(uint16_t k=0;k<actions.size();k++) {
            auto const& a=actions[k];int cmp=0;
            for(int i=0;i<9;i++) {
                int pos=block1[i], src=a.src[pos];
                int j=pos_block1[src];
                // Cell zero stays in no block; every other source is in block one.
                int old=(j==255?0:d[j]);
                int nd=a.lab[old];
                if(nd<d[i]){cmp=-1;break;} if(nd>d[i]){cmp=1;break;}
            }
            if(cmp<0){canonical=false;break;}
            if(cmp==0)stab.push_back(k);
        }
        if(canonical){first_reps.push_back({code,move(stab)});raw++;}
    }
    fprintf(stderr,"canonical first blocks: %zu\n",first_reps.size());
}

struct Stats {
    uint64_t second_raw=0,surjective=0,canonical=0,folded=0,kkt=0,nonsingular=0;
    uint64_t singular_consistent=0,singular_inconsistent=0,unknown=0,counterexamples=0;
};
static vector<Stats> all_stats;

// Path masks on the five edges: 0,1,2 short arms; 3 centre--U; 4 U--V.
static uint8_t path_mask(int u,int v) {
    static const uint8_t e[6]={1,2,4,24,16,0}; // vertex 1,2,3; 4; 5; centre.
    if(u==v)return 0;
    // Paths to centre, then xor gives the path between any two vertices.
    static const uint8_t tocentre[6]={0,1,2,4,8,24};
    return tocentre[u]^tocentre[v];
}

struct PairUpdate { uint8_t n; array<uint8_t,12> ix; };
static PairUpdate pair_update[6][6];
static int matrix_pair[120][2], matrix_weight[120];

static void init_pairs() {
    for(int u=0;u<6;u++)for(int v=u+1;v<6;v++) {
        int pm=path_mask(u,v);PairUpdate pu{};pu.n=0;
        for(int a=0;a<5;a++)if(pm>>a&1)for(int b=a;b<5;b++)if(pm>>b&1)
            pu.ix[pu.n++]=5*a+b;
        pair_update[u][v]=pair_update[v][u]=pu;
    }
    int n=0;
    for(int i=0;i<16;i++)for(int j=i+1;j<16;j++) {
        matrix_pair[n][0]=i;matrix_pair[n][1]=j;
        bool same=(cells[i][0]==cells[j][0])||(cells[i][1]==cells[j][1]);
        matrix_weight[n]=same?-9:10;n++;
    }
}

static void make_gram(const array<uint8_t,16>& lab,i64 g[5][5]) {
    int agg[6][6]{};
    for(int k=0;k<120;k++) {
        int u=lab[matrix_pair[k][0]],v=lab[matrix_pair[k][1]];
        if(u==v)continue;if(u>v)swap(u,v);
        agg[u][v]+=matrix_weight[k];
    }
    for(int a=0;a<5;a++)for(int b=0;b<5;b++)g[a][b]=0;
    for(int u=0;u<6;u++)for(int v=u+1;v<6;v++) {
        int z=agg[u][v];if(!z)continue;
        auto const& pu=pair_update[u][v];
        for(int k=0;k<pu.n;k++) {
            int ix=pu.ix[k],a=ix/5,b=ix%5;g[a][b]+=z;if(a!=b)g[b][a]+=z;
        }
    }
}

struct DSU {
    int p[5],par[5];
    DSU(){for(int i=0;i<5;i++){p[i]=i;par[i]=0;}}
    pair<int,int> find(int x){if(p[x]==x)return{x,0};auto z=find(p[x]);par[x]^=z.second;p[x]=z.first;return{p[x],par[x]};}
    bool join(int a,int b,int wanted){ // sign(a) xor sign(b) = wanted
        auto x=find(a),y=find(b);if(x.first==y.first)return (x.second^y.second)==wanted;
        p[x.first]=y.first;par[x.first]=x.second^y.second^wanted;return true;
    }
};

static bool folding_proves(i64 const g[5][5]) {
    DSU d;
    for(int a=0;a<5;a++)for(int b=a+1;b<5;b++)if(g[a][b]<0) {
        bool nested=(a==3&&b==4);
        int wanted=nested?0:1; // negative nested needs equal, disjoint needs unequal.
        if(!d.join(a,b,wanted))return false;
    }
    return true;
}

struct Rat {
    i64 n,d; // d>0, always reduced; arithmetic products are reduced in 128 bits before casting.
    Rat(i128 nn=0,i128 dd=1){reduce(nn,dd);}
    static i128 gcd128(i128 a,i128 b){
        if(a<0)a=-a;if(b<0)b=-b;while(b){i128 t=a%b;a=b;b=t;}return a;
    }
    void reduce(i128 nn,i128 dd){
        if(dd<0){nn=-nn;dd=-dd;}i128 z=gcd128(nn,dd);if(!z)z=1;
        nn/=z;dd/=z;
        if(nn>INT64_MAX||nn<INT64_MIN||dd>INT64_MAX){fprintf(stderr,"rational overflow\n");exit(3);}
        n=(i64)nn;d=(i64)dd;
    }
};
static Rat add(Rat a,Rat b){return Rat((i128)a.n*b.d+(i128)b.n*a.d,(i128)a.d*b.d);}
static Rat sub(Rat a,Rat b){return add(a,Rat(-b.n,b.d));}
static Rat mul(Rat a,Rat b){return Rat((i128)a.n*b.n,(i128)a.d*b.d);}
static Rat divr(Rat a,Rat b){return mul(a,Rat(b.d,b.n));}

struct KKTResult {
    bool consistent,unique,positive,negative_lambda;
    array<Rat,6> w; // particular solution, free vars zero
};

static KKTResult solve_kkt(i64 const g[5][5]) {
    Rat a[6][7];
    for(int i=0;i<5;i++) {
        for(int j=0;j<5;j++)a[i][j]=Rat(g[i][j]);
        a[i][5]=Rat(-1);a[i][6]=Rat(0);
    }
    for(int j=0;j<5;j++)a[5][j]=Rat(1);a[5][5]=Rat(0);a[5][6]=Rat(1);
    int rank=0,pivot[6];fill(begin(pivot),end(pivot),-1);
    for(int col=0;col<6&&rank<6;col++) {
        int p=rank;while(p<6&&a[p][col].n==0)p++;if(p==6)continue;
        if(p!=rank)for(int j=0;j<7;j++)swap(a[p][j],a[rank][j]);
        Rat piv=a[rank][col];
        for(int j=0;j<7;j++)a[rank][j]=divr(a[rank][j],piv);
        for(int i=0;i<6;i++)if(i!=rank&&a[i][col].n!=0) {
            Rat f=a[i][col];
            for(int j=0;j<7;j++)a[i][j]=sub(a[i][j],mul(f,a[rank][j]));
        }
        pivot[col]=rank;rank++;
    }
    for(int i=rank;i<6;i++) {
        bool zero=true;for(int j=0;j<6;j++)if(a[i][j].n)zero=false;
        if(zero&&a[i][6].n)return {false,false,false,false,{}};
    }
    KKTResult r;r.consistent=true;r.unique=(rank==6);r.positive=true;r.negative_lambda=false;
    for(int i=0;i<6;i++)r.w[i]=Rat(0);
    for(int col=0;col<6;col++)if(pivot[col]>=0)r.w[col]=a[pivot[col]][6];
    r.negative_lambda=(r.w[5].n<0);
    for(int i=0;i<5;i++)if(r.w[i].n<=0)r.positive=false;
    return r;
}

// Independent determinant-based KKT test.  Every intermediate is an exact minor;
// the 128-bit temporaries are divided exactly back into 64-bit minors.
static i64 determinant6(i64 const in[6][6]) {
    i64 a[6][6];memcpy(a,in,sizeof(a));i64 prev=1;int sign=1;
    for(int k=0;k<5;k++) {
        int p=k;while(p<6&&a[p][k]==0)p++;if(p==6)return 0;
        if(p!=k){for(int j=0;j<6;j++)swap(a[p][j],a[k][j]);sign=-sign;}
        i64 pivot=a[k][k];
        for(int i=k+1;i<6;i++)for(int j=k+1;j<6;j++) {
            i128 z=(i128)a[i][j]*pivot-(i128)a[i][k]*a[k][j];
            if(z%prev){fprintf(stderr,"Bareiss exact division failed\n");exit(4);}
            a[i][j]=(i64)(z/prev);
        }
        prev=pivot;
    }
    return sign*a[5][5];
}

static KKTResult solve_kkt_cramer(i64 const g[5][5]) {
    i64 m[6][6]{};
    for(int i=0;i<5;i++)for(int j=0;j<5;j++)m[i][j]=g[i][j];
    for(int i=0;i<5;i++)m[i][5]=-1;
    for(int j=0;j<4;j++)m[5][j]=1;
    m[5][4]=1;
    i64 det=determinant6(m);
    if(det==0)return solve_kkt(g);
    KKTResult r;r.consistent=true;r.unique=true;r.positive=true;r.negative_lambda=false;
    i64 rhs[6]={0,0,0,0,0,1};
    for(int col=0;col<6;col++) {
        i64 a[6][6];memcpy(a,m,sizeof(a));for(int i=0;i<6;i++)a[i][col]=rhs[i];
        i64 num=determinant6(a);r.w[col]=Rat(num,det);
        if(col<5&&(num==0||((num<0)!=(det<0))))r.positive=false;
    }
    r.negative_lambda=(r.w[5].n<0);
    return r;
}

static void print_witness(const array<uint8_t,16>& lab,i64 const g[5][5],KKTResult const& r) {
    #pragma omp critical
    {
        printf("NEGATIVE_INTERIOR_STATIONARY_LABELS ");for(int i=0;i<16;i++)printf("%d",lab[i]);
        printf("\nGRAM ");for(int i=0;i<5;i++)for(int j=0;j<5;j++)printf("%lld%s",g[i][j],(i==4&&j==4)?"\n":" ");
        printf("KKT ");
        for(int i=0;i<6;i++)printf("%lld/%lld%s",r.w[i].n,r.w[i].d,i==5?"\n":" ");
        fflush(stdout);
    }
}

static void process_first(size_t fi,Stats& st) {
    auto const& fr=first_reps[fi];uint8_t d1[9];digits_of(fr.enc,9,d1);
    array<uint8_t,16> lab{};lab[0]=1;
    unsigned seen=2; // label 1 is already present at cell zero; label 0 must stay absent
    for(int i=0;i<9;i++){lab[block1[i]]=d1[i];seen|=1u<<d1[i];}
    unsigned missing=((63u)^seen)&63u;
    int need=__builtin_popcount(missing);
    (void)need;
    uint8_t d2[6];
    for(uint32_t code=0;code<15625;code++) {
        st.second_raw++;
        // Surjectivity can be checked from the seen bits without constructing all labels first.
        unsigned s=seen;uint32_t z=code;
        for(int i=5;i>=0;i--){d2[i]=1+z%5;z/=5;s|=1u<<d2[i];}
        if(s!=62u)continue;st.surjective++; // all and only labels 1,2,3,4,5 occur
        bool canonical=true;
        for(uint16_t kk:fr.stab) {
            auto const& a=actions[kk];int cmp=0;
            for(int i=0;i<6;i++) {
                int pos=block2[i],src=a.src[pos],j=pos_block2[src];
                if(j==255){fprintf(stderr,"block action error\n");exit(2);}
                int nd=a.lab[d2[j]];
                if(nd<d2[i]){cmp=-1;break;}if(nd>d2[i]){cmp=1;break;}
            }
            if(cmp<0){canonical=false;break;}
        }
        if(!canonical)continue;
        st.canonical++;
        for(int i=0;i<6;i++)lab[block2[i]]=d2[i];
        i64 g[5][5];make_gram(lab,g);
        if(folding_proves(g)){st.folded++;continue;}
        st.kkt++;
#ifdef CRAMER_AUDIT
        KKTResult r=solve_kkt_cramer(g);
#else
        KKTResult r=solve_kkt(g);
#endif
        if(!r.consistent){st.singular_inconsistent++;continue;}
        if(!r.unique)st.singular_consistent++;else st.nonsingular++;
        if(!r.negative_lambda)continue;
        if(r.unique) {
            if(r.positive){st.counterexamples++;print_witness(lab,g,r);}
        } else {
            // Positive solutions in an affine family are handled separately.  Never count this as proved.
            st.unknown++;print_witness(lab,g,r);
        }
    }
}

int main(int argc,char**argv) {
    size_t limit=SIZE_MAX;if(argc>1)limit=strtoull(argv[1],nullptr,10);
    make_grid();make_actions();init_pairs();build_first_reps();
    size_t N=min(limit,first_reps.size());
    int nt=1;
    #ifdef _OPENMP
    nt=omp_get_max_threads();
    #endif
    all_stats.resize(nt);
    fprintf(stderr,"threads %d, processing %zu first-block reps\n",nt,N);
    #pragma omp parallel for schedule(dynamic,1)
    for(size_t i=0;i<N;i++) {
        int tid=0;
        #ifdef _OPENMP
        tid=omp_get_thread_num();
        #endif
        process_first(i,all_stats[tid]);
        if((i+1)%100==0) {
            #pragma omp critical
            fprintf(stderr,"completed %zu/%zu\n",i+1,N);
        }
    }
    Stats s;for(auto const& x:all_stats) {
        uint64_t const* a=(uint64_t const*)&x;uint64_t* b=(uint64_t*)&s;
        for(size_t i=0;i<sizeof(Stats)/sizeof(uint64_t);i++)b[i]+=a[i];
    }
    printf("FIRST_BLOCK_REPS %zu\n",first_reps.size());
    printf("PROCESSED_FIRST_REPS %zu\n",N);
    printf("SECOND_RAW %llu\n",(unsigned long long)s.second_raw);
    printf("SURJECTIVE_SECOND_RAW %llu\n",(unsigned long long)s.surjective);
    printf("CANONICAL_SURJECTIVE %llu\n",(unsigned long long)s.canonical);
    printf("FOLDING_PROVED %llu\n",(unsigned long long)s.folded);
    printf("KKT_TESTED %llu\n",(unsigned long long)s.kkt);
    printf("KKT_UNIQUE_NONNEGATIVE_LAMBDA_OR_NONPOSITIVE %llu\n",(unsigned long long)s.nonsingular);
    printf("KKT_SINGULAR_CONSISTENT %llu\n",(unsigned long long)s.singular_consistent);
    printf("KKT_INCONSISTENT_OR_ZERO_ROWS %llu\n",(unsigned long long)s.singular_inconsistent);
    printf("UNRESOLVED_SINGULAR_NEGATIVE_LAMBDA %llu\n",(unsigned long long)s.unknown);
    printf("NEGATIVE_INTERIOR_STATIONARY_POINTS %llu\n",(unsigned long long)s.counterexamples);
    return (s.unknown||s.counterexamples)?1:0;
}

// Independent exact audit of the five-vertex star K_{1,4}.
// Enumerate every ordered placement containing a negative triangle ABC and a
// fourth nonempty leg D attached to it by a negative entry.  A<B<C removes
// the six triangle orders.  Every connected non-bipartite negative graph on
// four legs has this form.  Proper faces are covered by the four-vertex star
// certificate; this program checks the full interior KKT system exactly.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <set>
#include <tuple>

static constexpr int N=16, NS=1<<N, FULL=NS-1;
static int f[N][N], total_f[N];
static int h[NS][N];
static int phi[NS];

static inline int cross(int A,int B) {
    int z=0;
    while(B) { int x=__builtin_ctz((unsigned)B); B&=B-1; z+=h[A][x]; }
    return z;
}

static long long determinant(const std::array<std::array<long long,5>,5>& in,int n) {
    long long a[5][5];
    for(int i=0;i<n;i++) for(int j=0;j<n;j++) a[i][j]=in[i][j];
    long long prev=1, sign=1;
    for(int k=0;k<n-1;k++) {
        int p=k;
        while(p<n && a[p][k]==0) p++;
        if(p==n) return 0;
        if(p!=k) { for(int j=k;j<n;j++) std::swap(a[p][j],a[k][j]); sign=-sign; }
        long long pivot=a[k][k];
        for(int i=k+1;i<n;i++) for(int j=k+1;j<n;j++) {
            long long num=a[i][j]*pivot-a[i][k]*a[k][j];
            if(num%prev) { std::fprintf(stderr,"Bareiss divisibility failure\n"); std::exit(3); }
            a[i][j]=num/prev;
        }
        for(int i=k+1;i<n;i++) a[i][k]=0;
        prev=pivot;
    }
    return n==1 ? a[0][0] : sign*a[n-1][n-1];
}

struct Border {
    std::array<std::array<long long,5>,5> m{};
    explicit Border(const int G[4][4]) {
        for(int i=0;i<4;i++) {
            for(int j=0;j<4;j++) m[i][j]=G[i][j];
            m[i][4]=-1; m[4][i]=1;
        }
        m[4][4]=0;
    }
};

int main() {
    for(int x=0;x<N;x++) for(int y=0;y<N;y++) {
        int z=x^y;
        if(!z) f[x][y]=0;
        else {
            int det=((z&1)&((z>>3)&1))^(((z>>1)&1)&((z>>2)&1));
            f[x][y]=det?-9:10;
        }
    }
    int n1=0,n2=0;
    for(int x=0;x<N;x++) {
        total_f[x]=0;
        for(int y=0;y<N;y++) total_f[x]+=f[x][y];
        for(int y=x+1;y<N;y++) (f[x][y]==10?n1:n2)++;
    }
    if(n1!=72 || n2!=48) return 4;
    for(int x=0;x<N;x++) h[0][x]=0;
    phi[0]=0;
    for(int S=1;S<NS;S++) {
        int bit=S&-S,x=__builtin_ctz((unsigned)bit),T=S^bit;
        for(int y=0;y<N;y++) h[S][y]=h[T][y]+f[y][x];
        phi[S]=phi[T]+total_f[x]-2*h[T][x];
    }
    // Direct brute-force self-test of both precomputed tables.
    for(int S=0;S<NS;S++) {
        for(int x=0;x<N;x++) {
            int z=0; for(int y=0;y<N;y++) if((S>>y)&1) z+=f[x][y];
            if(z!=h[S][x]) return 5;
        }
        int z=0;
        for(int x=0;x<N;x++) for(int y=x+1;y<N;y++)
            if(((S>>x)^(S>>y))&1) z+=f[x][y];
        if(z!=phi[S]) return 6;
    }
    std::printf("selftest PASS: rank pairs=(%d,%d)\n",n1,n2);
    std::fflush(stdout);

    uint64_t triangles=0,candidates=0,stationary=0,nonnegative_lambda=0;
    uint64_t singular=0;
    std::set<std::array<int,10>> singular_grams;
    #pragma omp parallel for schedule(dynamic,8) reduction(+:triangles,candidates,stationary,nonnegative_lambda,singular)
    for(int A=1;A<NS;A++) {
        int compA=FULL^A;
        for(int B=compA;B;B=(B-1)&compA) {
            if(A>=B) continue;
            int AB=cross(A,B); if(AB>=0) continue;
            int R=compA^B;
            for(int C=R;C;C=(C-1)&R) {
                if(B>=C) continue;
                int AC=cross(A,C); if(AC>=0) continue;
                int BC=cross(B,C); if(BC>=0) continue;
                triangles++;
                int RD=R^C;
                for(int D=RD;D;D=(D-1)&RD) {
                    int AD=cross(A,D),BD=cross(B,D),CD=cross(C,D);
                    if(AD>=0 && BD>=0 && CD>=0) continue;
                    candidates++;
                    int G[4][4]={{phi[A],AB,AC,AD},{AB,phi[B],BC,BD},
                                 {AC,BC,phi[C],CD},{AD,BD,CD,phi[D]}};
                    Border bor(G); auto base=bor.m;
                    long long det=determinant(base,5);
                    if(det==0) {
                        singular++;
                        std::array<int,10> key={G[0][0],G[0][1],G[0][2],G[0][3],G[1][1],
                                               G[1][2],G[1][3],G[2][2],G[2][3],G[3][3]};
                        #pragma omp critical
                        singular_grams.insert(key);
                        continue;
                    }
                    long long rhs[5]={0,0,0,0,1},sol[5];
                    for(int col=0;col<5;col++) {
                        auto mm=base; for(int i=0;i<5;i++) mm[i][col]=rhs[i];
                        sol[col]=determinant(mm,5);
                    }
                    bool pos=true;
                    for(int i=0;i<4;i++) if(sol[i]==0 || ((sol[i]>0)!=(det>0))) pos=false;
                    if(!pos) continue;
                    stationary++;
                    // w_i=sol[i]/det, lambda=sol[4]/det, Q(w)=lambda.
                    if(sol[4]==0 || ((sol[4]>0)==(det>0))) {
                        nonnegative_lambda++;
                    } else {
                        #pragma omp critical
                        {
                            std::printf("COUNTEREXAMPLE A=%d B=%d C=%d D=%d\n",A,B,C,D);
                            std::printf("G=");
                            for(int i=0;i<4;i++) for(int j=0;j<4;j++) std::printf("%d%c",G[i][j],(i==3&&j==3)?'\n':' ');
                            std::printf("border_det=%lld w_numerators=%lld,%lld,%lld,%lld lambda_numerator=%lld\n",
                                        det,sol[0],sol[1],sol[2],sol[3],sol[4]);
                        }
                        std::exit(2);
                    }
                }
            }
        }
    }
    std::printf("negative triangles (A<B<C): %llu\n",(unsigned long long)triangles);
    std::printf("connected non-bipartite representatives (triangle multiplicities retained): %llu\n",(unsigned long long)candidates);
    std::printf("strictly interior full-face stationary points: %llu; lambda>=0: %llu\n",
                (unsigned long long)stationary,(unsigned long long)nonnegative_lambda);
    std::printf("singular bordered systems: %llu; distinct singular Grams: %zu\n",
                (unsigned long long)singular,singular_grams.size());
    for(auto const& k:singular_grams) {
        for(int i=0;i<10;i++) std::printf("%d%c",k[i],i==9?'\n':' ');
    }
    bool ok=stationary==nonnegative_lambda && singular_grams.empty();
    std::printf("CERTIFICATE (modulo proper-face/star4 and folding arguments): %s\n",ok?"PASS":"NEEDS SINGULAR AUDIT");
    return ok?0:1;
}

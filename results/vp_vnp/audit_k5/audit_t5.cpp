// Independent exact audit of the five-vertex T tree.
// Root at the degree-three centre. A is the outer split of the length-two arm,
// B>A is the whole length-two arm, and C,D are the two other leaf splits.
// Full interior KKT checks cover the three minimal frustration patterns:
// I: AC,AD,CD<0; II: BC,BD,CD<0; III: AB,AC,CD,BD<0.
// All other placements are proved by folding. Proper faces are trees on <=4 vertices.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <set>

static constexpr int N=16,NS=1<<N,FULL=NS-1;
static int f[N][N],total_f[N],h[NS][N],phi[NS];
static std::set<std::array<int,14>> singular_records;

static inline int cross(int A,int B) {
    int z=0; while(B) { int x=__builtin_ctz((unsigned)B); B&=B-1; z+=h[A][x]; } return z;
}
static long long determinant(const std::array<std::array<long long,5>,5>& in,int n) {
    long long a[5][5]; for(int i=0;i<n;i++) for(int j=0;j<n;j++) a[i][j]=in[i][j];
    long long prev=1,sign=1;
    for(int k=0;k<n-1;k++) {
        int p=k; while(p<n && a[p][k]==0) p++; if(p==n) return 0;
        if(p!=k) { for(int j=k;j<n;j++) std::swap(a[p][j],a[k][j]); sign=-sign; }
        long long pivot=a[k][k];
        for(int i=k+1;i<n;i++) for(int j=k+1;j<n;j++) {
            long long num=a[i][j]*pivot-a[i][k]*a[k][j];
            if(num%prev) { std::fprintf(stderr,"Bareiss divisibility failure\n"); std::exit(3); }
            a[i][j]=num/prev;
        }
        prev=pivot;
    }
    return n==1?a[0][0]:sign*a[n-1][n-1];
}
// Return 0=no positive interior stationary point, 1=lambda>=0, 2=singular,
// 3=lambda<0 (an exact witness is printed).
static int full_kkt(int A,int B,int C,int D) {
    int AC=cross(A,C),AD=cross(A,D),BC=cross(B,C),BD=cross(B,D),CD=cross(C,D);
    int AB=cross(A,FULL^B);
    int G[4][4]={{phi[A],AB,AC,AD},{AB,phi[B],BC,BD},{AC,BC,phi[C],CD},{AD,BD,CD,phi[D]}};
    std::array<std::array<long long,5>,5> base{};
    for(int i=0;i<4;i++) { for(int j=0;j<4;j++) base[i][j]=G[i][j]; base[i][4]=-1; base[4][i]=1; }
    long long det=determinant(base,5);
    if(det==0) {
        std::array<int,14> key={A,B,C,D,G[0][0],G[0][1],G[0][2],G[0][3],G[1][1],G[1][2],G[1][3],G[2][2],G[2][3],G[3][3]};
        #pragma omp critical
        singular_records.insert(key);
        return 2;
    }
    long long rhs[5]={0,0,0,0,1},sol[5];
    for(int col=0;col<5;col++) {
        auto mm=base; for(int i=0;i<5;i++) mm[i][col]=rhs[i];
        sol[col]=determinant(mm,5);
    }
    bool pos=true; for(int i=0;i<4;i++) if(sol[i]==0 || ((sol[i]>0)!=(det>0))) pos=false;
    if(!pos) return 0;
    if(sol[4]==0 || ((sol[4]>0)==(det>0))) return 1;
    #pragma omp critical
    {
        std::printf("COUNTEREXAMPLE splits A=%d B=%d C=%d D=%d\n",A,B,C,D);
        std::printf("G="); for(int i=0;i<4;i++) for(int j=0;j<4;j++) std::printf("%d%c",G[i][j],(i==3&&j==3)?'\n':' ');
        std::printf("border_det=%lld w_numerators=%lld,%lld,%lld,%lld lambda_numerator=%lld\n",det,sol[0],sol[1],sol[2],sol[3],sol[4]);
    }
    return 3;
}
static void initialize() {
    for(int x=0;x<N;x++) for(int y=0;y<N;y++) {
        int z=x^y; if(!z) f[x][y]=0; else {
            int det=((z&1)&((z>>3)&1))^(((z>>1)&1)&((z>>2)&1)); f[x][y]=det?-9:10;
        }
    }
    int n1=0,n2=0;
    for(int x=0;x<N;x++) { total_f[x]=0; for(int y=0;y<N;y++) total_f[x]+=f[x][y]; for(int y=x+1;y<N;y++) (f[x][y]==10?n1:n2)++; }
    if(n1!=72||n2!=48) std::exit(4);
    for(int x=0;x<N;x++) h[0][x]=0; phi[0]=0;
    for(int S=1;S<NS;S++) { int bit=S&-S,x=__builtin_ctz((unsigned)bit),T=S^bit;
        for(int y=0;y<N;y++) h[S][y]=h[T][y]+f[y][x]; phi[S]=phi[T]+total_f[x]-2*h[T][x]; }
    for(int S=0;S<NS;S++) {
        for(int x=0;x<N;x++) { int z=0; for(int y=0;y<N;y++) if((S>>y)&1) z+=f[x][y]; if(z!=h[S][x]) std::exit(5); }
        int z=0; for(int x=0;x<N;x++) for(int y=x+1;y<N;y++) if(((S>>x)^(S>>y))&1) z+=f[x][y]; if(z!=phi[S]) std::exit(6);
    }
    std::printf("selftest PASS: rank pairs=(%d,%d)\n",n1,n2); std::fflush(stdout);
}
int main() {
    initialize();
    uint64_t all_candidates=0,all_stationary=0,all_singular=0;
    for(int phase=1;phase<=3;phase++) {
        uint64_t candidates=0,stationary=0,singular=0;
        if(phase==1) {
            // I: AC,AD,CD<0. B=A|U, with U arbitrary outside A,C,D.
            #pragma omp parallel for schedule(dynamic,8) reduction(+:candidates,stationary,singular)
            for(int A=1;A<NS;A++) {
                int RA=FULL^A;
                for(int C=RA;C;C=(C-1)&RA) {
                    int AC=cross(A,C); if(AC>=0) continue;
                    int RC=RA^C;
                    for(int D=RC;D;D=(D-1)&RC) {
                        if(C>=D || cross(A,D)>=0 || cross(C,D)>=0) continue;
                        int RU=RC^D;
                        for(int U=RU;;U=(U-1)&RU) {
                            int B=A|U; candidates++;
                            int r=full_kkt(A,B,C,D);
                            if(r==1) stationary++; else if(r==2) singular++; else if(r==3) std::exit(2);
                            if(U==0) break;
                        }
                    }
                }
            }
        } else if(phase==2) {
            // II: BC,BD,CD<0. A is any subset of B.
            #pragma omp parallel for schedule(dynamic,8) reduction(+:candidates,stationary,singular)
            for(int B=1;B<NS;B++) {
                int RB=FULL^B;
                for(int C=RB;C;C=(C-1)&RB) {
                    int BC=cross(B,C); if(BC>=0) continue;
                    int RC=RB^C;
                    for(int D=RC;D;D=(D-1)&RC) {
                        if(C>=D || cross(B,D)>=0 || cross(C,D)>=0) continue;
                        for(int A=B;;A=(A-1)&B) {
                            candidates++; int r=full_kkt(A,B,C,D);
                            if(r==1) stationary++; else if(r==2) singular++; else if(r==3) std::exit(2);
                            if(A==0) break;
                        }
                    }
                }
            }
        } else {
            // III: AB,AC,CD,BD<0. Put E=B^c, so AB=G(A,E).
            #pragma omp parallel for schedule(dynamic,8) reduction(+:candidates,stationary,singular)
            for(int A=1;A<NS;A++) {
                int RA=FULL^A;
                for(int E=RA;E;E=(E-1)&RA) {
                    if(cross(A,E)>=0) continue;
                    int B=FULL^E;
                    for(int C=E;C;C=(C-1)&E) {
                        if(cross(A,C)>=0) continue;
                        int RD=E^C;
                        for(int D=RD;D;D=(D-1)&RD) {
                            if(cross(C,D)>=0 || cross(B,D)>=0) continue;
                            candidates++; int r=full_kkt(A,B,C,D);
                            if(r==1) stationary++; else if(r==2) singular++; else if(r==3) std::exit(2);
                        }
                    }
                }
            }
        }
        std::printf("phase %d: candidates=%llu interior_lambda_nonnegative=%llu singular=%llu\n",phase,
            (unsigned long long)candidates,(unsigned long long)stationary,(unsigned long long)singular);
        std::fflush(stdout); all_candidates+=candidates; all_stationary+=stationary; all_singular+=singular;
    }
    std::printf("TOTAL candidates=%llu interior_lambda_nonnegative=%llu singular=%llu distinct singular records=%zu\n",
        (unsigned long long)all_candidates,(unsigned long long)all_stationary,(unsigned long long)all_singular,singular_records.size());
    FILE* fp=std::fopen("audit_t5_singular.txt","w");
    for(auto const& k:singular_records) { for(int i=0;i<14;i++) std::fprintf(fp,"%d%c",k[i],i==13?'\n':' '); }
    std::fclose(fp);
    std::printf("NONSINGULAR CERTIFICATE: PASS\n");
    return 0;
}

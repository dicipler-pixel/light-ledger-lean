#include "exact_kkt.hpp"
#include <algorithm>
#include <array>
#include <atomic>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <mutex>
#ifdef _OPENMP
#include <omp.h>
#endif
static constexpr int N=16,NS=1<<N;
static int f[N][N],total_f[N],h[NS][N],phi[NS];
static inline int cross(int A,int B){int z=0;while(B){int x=__builtin_ctz((unsigned)B);B&=B-1;z+=h[A][x];}return z;}
#include "star_selftest.hpp"
static inline bool connected5(const int G[5][5]){
 int seen=1,front=1;
 while(front){int i=__builtin_ctz((unsigned)front);front&=front-1;
  for(int j=0;j<5;j++)if(i!=j&&G[i][j]<0&&!(seen>>j&1)){seen|=1<<j;front|=1<<j;}
 }
 return seen==31;
}
int main(int argc,char**argv){
 int firstA=argc>1?atoi(argv[1]):1,lastA=argc>2?atoi(argv[2]):NS-1;
 for(int x=0;x<N;x++)for(int y=0;y<N;y++){int z=x^y;if(!z)f[x][y]=0;else{int det=((z&1)&((z>>3)&1))^(((z>>1)&1)&((z>>2)&1));f[x][y]=det?-9:10;}}
 for(int x=0;x<N;x++){total_f[x]=0;for(int y=0;y<N;y++)total_f[x]+=f[x][y];}
 phi[0]=0;for(int S=1;S<NS;S++){int b=S&-S,x=__builtin_ctz((unsigned)b),T=S^b;for(int y=0;y<N;y++)h[S][y]=h[T][y]+f[y][x];phi[S]=phi[T]+total_f[x]-2*h[T][x];}
 verify_star_tables();
 uint64_t triples=0,assign=0,conn=0,solved=0,negcand=0,sing=0,bad=0,connfail=0;
 std::mutex outmu;
 #pragma omp parallel for schedule(dynamic,4) reduction(+:triples,assign,conn,solved,negcand,sing,bad,connfail)
 for(int A=firstA;A<=lastA;A++){
  int ca=(NS-1)^A;
  for(int B=ca;B;B=(B-1)&ca){if(!(A<B))continue;int ab=cross(A,B);if(ab>=0)continue;int r=ca^B;
   for(int C=r;C;C=(C-1)&r){if(!(B<C))continue;int ac=cross(A,C);if(ac>=0)continue;int bc=cross(B,C);if(bc>=0)continue;
    triples++;int rem=r^C;
    int base[3]={A,B,C};
    for(int D=rem;D;D=(D-1)&rem){
     int rem2=rem^D;int gd[3]={cross(A,D),cross(B,D),cross(C,D)};
     for(int E=rem2;E;E=(E-1)&rem2){if(!(D<E))continue;assign++;
      int G[5][5]={{phi[A],ab,ac,gd[0],cross(A,E)},
                   {ab,phi[B],bc,gd[1],cross(B,E)},
                   {ac,bc,phi[C],gd[2],cross(C,E)},
                   {gd[0],gd[1],gd[2],phi[D],cross(D,E)},
                   {0,0,0,0,phi[E]}};
      for(int i=0;i<4;i++)G[4][i]=G[i][4];G[4][3]=G[3][4];
      if(!connected5(G)){connfail++;continue;}conn++;
      Rat128 w[5],lam;int kr=exact_kkt(G,w,&lam);
      if(kr==3){bad++;continue;}if(kr==2){sing++;continue;}solved++;
      if(kr==1){negcand++;
       #pragma omp critical
       {printf("CANDIDATE masks=%d,%d,%d,%d,%d centre=%d lambda=",A,B,C,D,E,rem2^E);printrat(lam);
        printf(" w=");for(int i=0;i<5;i++){printf(" ");printrat(w[i]);}printf(" G=");for(int i=0;i<5;i++)for(int j=0;j<5;j++)printf("%d,",G[i][j]);printf("\n");fflush(stdout);}
      }
     }
    }
   }
  }
 }
 printf("DONE A=%d..%d triples=%llu assignments=%llu connected=%llu connfail=%llu solved=%llu singular=%llu negative_candidates=%llu arithmetic_failures=%llu\n",firstA,lastA,(unsigned long long)triples,(unsigned long long)assign,(unsigned long long)conn,(unsigned long long)connfail,(unsigned long long)solved,(unsigned long long)sing,(unsigned long long)negcand,(unsigned long long)bad);
 bool ok=(firstA==1&&lastA==NS-1&&negcand==0&&sing==0&&bad==0&&assign==conn+connfail&&conn==solved+sing+bad);printf("CERTIFICATE: %s\n",ok?"PASS":"FAIL");return ok?0:1;
}

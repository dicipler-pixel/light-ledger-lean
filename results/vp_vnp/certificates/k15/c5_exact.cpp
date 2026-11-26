#include "exact_kkt.hpp"
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <mutex>
#ifdef _OPENMP
#include <omp.h>
#endif
static constexpr int N=16,NS=1<<N,FULL=NS-1;
static int f[N][N],total_f[N],h[NS][N],phi[NS];
static inline int cross(int A,int B){int z=0;while(B){int x=__builtin_ctz((unsigned)B);B&=B-1;z+=h[A][x];}return z;}
#include "star_selftest.hpp"
int main(int argc,char**argv){
 int firstA=argc>1?atoi(argv[1]):1,lastA=argc>2?atoi(argv[2]):NS-1;
 for(int x=0;x<N;x++)for(int y=0;y<N;y++){int z=x^y;if(!z)f[x][y]=0;else{int det=((z&1)&((z>>3)&1))^(((z>>1)&1)&((z>>2)&1));f[x][y]=det?-9:10;}}
 for(int x=0;x<N;x++){total_f[x]=0;for(int y=0;y<N;y++)total_f[x]+=f[x][y];}
 phi[0]=0;for(int S=1;S<NS;S++){int b=S&-S,x=__builtin_ctz((unsigned)b),T=S^b;for(int y=0;y<N;y++)h[S][y]=h[T][y]+f[y][x];phi[S]=phi[T]+total_f[x]-2*h[T][x];}
 verify_star_tables();
 uint64_t pairs=0,triples=0,quads=0,cycles=0,solved=0,negcand=0,sing=0,bad=0;
 #pragma omp parallel for schedule(dynamic,4) reduction(+:pairs,triples,quads,cycles,solved,negcand,sing,bad)
 for(int A=firstA;A<=lastA;A++){
  int ra=FULL^A;
  for(int B=ra;B;B=(B-1)&ra){if(B<A)continue;int ab=cross(A,B);if(ab>=0)continue;pairs++;int rab=ra^B;
   for(int C=rab;C;C=(C-1)&rab){if(C<A)continue;int bc=cross(B,C);if(bc>=0||cross(A,C)<0)continue;triples++;int rc=rab^C;
    for(int D=rc;D;D=(D-1)&rc){if(D<A)continue;int cd=cross(C,D);if(cd>=0||cross(A,D)<0||cross(B,D)<0)continue;quads++;int rd=rc^D;
     for(int E=rd;E;E=(E-1)&rd){if(E<A||B>=E)continue;
      int ae=cross(A,E),de=cross(D,E);if(ae>=0||de>=0)continue;
      int be=cross(B,E),ce=cross(C,E);if(be<0||ce<0)continue;cycles++;
      int G[5][5]={{phi[A],ab,cross(A,C),cross(A,D),ae},{ab,phi[B],bc,cross(B,D),be},{cross(A,C),bc,phi[C],cd,ce},{cross(A,D),cross(B,D),cd,phi[D],de},{ae,be,ce,de,phi[E]}};
      Rat128 w[5],lam;int kr=exact_kkt(G,w,&lam);if(kr==3){bad++;continue;}if(kr==2){sing++;continue;}solved++;
      if(kr==1){negcand++;
       #pragma omp critical
       {printf("CANDIDATE masks=%d,%d,%d,%d,%d centre=%d lambda=",A,B,C,D,E,rd^E);printrat(lam);printf(" w=");for(int i=0;i<5;i++){printf(" ");printrat(w[i]);}printf(" G=");for(int i=0;i<5;i++)for(int j=0;j<5;j++)printf("%d,",G[i][j]);printf("\n");fflush(stdout);}
      }
     }
    }
   }
  }
 }
 printf("DONE A=%d..%d negAB=%llu paths3=%llu paths4=%llu C5=%llu solved=%llu singular=%llu negative_candidates=%llu arithmetic_failures=%llu\n",firstA,lastA,(unsigned long long)pairs,(unsigned long long)triples,(unsigned long long)quads,(unsigned long long)cycles,(unsigned long long)solved,(unsigned long long)sing,(unsigned long long)negcand,(unsigned long long)bad);
 bool ok=(firstA==1&&lastA==NS-1&&negcand==0&&sing==0&&bad==0&&cycles==solved+sing+bad);printf("CERTIFICATE: %s\n",ok?"PASS":"FAIL");return ok?0:1;
}

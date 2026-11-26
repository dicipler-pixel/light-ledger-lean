#pragma once
#include <cstdint>
#include <cstdio>
#include <utility>
using i128=__int128_t;
using u128=__uint128_t;
// 1=overflow, 2=a Bareiss division was not exact. Thread-local for OpenMP.
static thread_local int exact_arith_error=0;
static inline i128 cadd(i128 a,i128 b){i128 z;if(__builtin_add_overflow(a,b,&z))exact_arith_error=1;return z;}
static inline i128 csub(i128 a,i128 b){i128 z;if(__builtin_sub_overflow(a,b,&z))exact_arith_error=1;return z;}
static inline i128 cmul(i128 a,i128 b){i128 z;if(__builtin_mul_overflow(a,b,&z))exact_arith_error=1;return z;}
static inline i128 cneg(i128 a){i128 z;if(__builtin_sub_overflow((i128)0,a,&z))exact_arith_error=1;return z;}
static inline i128 cdiv_exact(i128 a,i128 b){if(b==-1&&(u128)a==((u128)1<<127)){exact_arith_error=1;return 0;}if(b==0||a%b!=0){exact_arith_error=2;return 0;}return a/b;}
struct Rat128{i128 n,d;};
static inline u128 abs128(i128 x){return x<0?(u128)cneg(x):(u128)x;}
static inline u128 gcd128u(u128 a,u128 b){while(b){u128 t=a%b;a=b;b=t;}return a;}
static inline Rat128 ratnorm(i128 n,i128 d){
 if(exact_arith_error)return {0,1};if(d==0){exact_arith_error=2;return {0,1};}
 if(d<0){n=cneg(n);d=cneg(d);}u128 g=gcd128u(abs128(n),abs128(d));
 if(exact_arith_error)return {0,1};if(g>1){n/=(i128)g;d/=(i128)g;}return {n,d};
}
static inline Rat128 rataddmul(const Rat128&a,i128 b,const Rat128&c){
 // a+b*c, checked and reduced at every operation.
 i128 n=cadd(cmul(a.n,c.d),cmul(cmul(b,c.n),a.d));
 i128 d=cmul(a.d,c.d);return ratnorm(n,d);
}
static inline void print128(i128 x){
 if(exact_arith_error){printf("ARITH_ERROR");return;}if(x==0){printf("0");return;}
 if(x<0){printf("-");x=-x;}char s[64];int n=0;while(x){s[n++]='0'+x%10;x/=10;}while(n)putchar(s[--n]);
}
static inline void printrat(const Rat128&x){print128(x.n);if(x.d!=1){printf("/");print128(x.d);}}
// B=[G,-1;1^T,0], B(w,lambda)=(0,1).
// 0 = unique solution, not (w>0 and lambda<0);
// 1 = unique solution with w>0 and lambda<0;
// 2 = singular; 3 = checked arithmetic failed (therefore UNKNOWN).
static inline int exact_kkt(const int G[5][5],Rat128 outw[5]=nullptr,Rat128*outlam=nullptr){
 exact_arith_error=0;i128 a[6][7]={};
 for(int i=0;i<5;i++){for(int j=0;j<5;j++)a[i][j]=G[i][j];a[i][5]=-1;}
 for(int j=0;j<5;j++)a[5][j]=1;a[5][6]=1;
 i128 prev=1;
 for(int k=0;k<5;k++){
  int p=k;while(p<6&&a[p][k]==0)p++;if(p==6)return 2;
  if(p!=k)for(int j=k;j<7;j++)std::swap(a[p][j],a[k][j]);
  i128 pivot=a[k][k];
  for(int i=k+1;i<6;i++){
   i128 lik=a[i][k];
   for(int j=k+1;j<7;j++)a[i][j]=cdiv_exact(csub(cmul(a[i][j],pivot),cmul(lik,a[k][j])),prev);
   a[i][k]=0;
  }
  if(exact_arith_error)return 3;prev=pivot;
 }
 if(a[5][5]==0)return 2;
 Rat128 x[6];for(int i=0;i<6;i++)x[i]={0,1};
 for(int i=5;i>=0;i--){
  Rat128 sum={0,1};for(int j=i+1;j<6;j++){sum=rataddmul(sum,a[i][j],x[j]);if(exact_arith_error)return 3;}
  x[i]=ratnorm(csub(cmul(a[i][6],sum.d),sum.n),cmul(sum.d,a[i][i]));
  if(exact_arith_error)return 3;
 }
 // Independently substitute into Bx=(0,1) before using any sign decision.
 for(int i=0;i<5;i++){
  Rat128 sum={0,1};for(int j=0;j<5;j++)sum=rataddmul(sum,G[i][j],x[j]);
  sum=rataddmul(sum,-1,x[5]);if(exact_arith_error)return 3;
  if(sum.n!=0){exact_arith_error=2;return 3;}
 }
 Rat128 sum={0,1};for(int j=0;j<5;j++)sum=rataddmul(sum,1,x[j]);
 if(exact_arith_error)return 3;if(sum.n!=sum.d){exact_arith_error=2;return 3;}
 bool positive=true;for(int i=0;i<5;i++)if(x[i].n<=0)positive=false;
 if(outw)for(int i=0;i<5;i++)outw[i]=x[i];if(outlam)*outlam=x[5];
 return positive&&x[5].n<0?1:0;
}

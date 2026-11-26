#include "exact_kkt.hpp"
#include <random>
#include <cstdlib>
static bool eq(const Rat128&a,const Rat128&b){return a.n*b.d==b.n*a.d;}
int main(){
 std::mt19937 rng(81723);int unique=0,sing=0,neg=0;
 for(int t=0;t<200000;t++){
  int G[5][5];for(int i=0;i<5;i++)for(int j=i;j<5;j++){int z=(int)(rng()%81)-40;if(i==j)z=1+rng()%60;G[i][j]=G[j][i]=z;}
  Rat128 w[5],lam;int r=exact_kkt(G,w,&lam);if(r==2){sing++;continue;}unique++;if(r==1)neg++;
  Rat128 xx[6];for(int i=0;i<5;i++)xx[i]=w[i];xx[5]=lam;
  int B[6][6]={};for(int i=0;i<5;i++){for(int j=0;j<5;j++)B[i][j]=G[i][j];B[i][5]=-1;}for(int j=0;j<5;j++)B[5][j]=1;
  for(int i=0;i<6;i++){Rat128 s={0,1};for(int j=0;j<6;j++)s=rataddmul(s,B[i][j],xx[j]);Rat128 want={i==5?1:0,1};if(!eq(s,want)){printf("BAD row t=%d i=%d\n",t,i);return 1;}}
 }
 printf("PASS random bordered systems: unique=%d singular=%d negative-positive=%d; every returned solution satisfies all six original equations exactly\n",unique,sing,neg);
}

#pragma once
// The including driver supplies N, NS, f, h, phi, cross.
static void verify_star_tables(){
 int n1=0,n2=0;
 for(int x=0;x<N;x++){int rowsum=0;for(int y=0;y<N;y++)rowsum+=f[x][y];if(rowsum!=36){printf("SELFTEST row sum failed\n");exit(1);}}
 for(int x=0;x<N;x++)for(int y=x+1;y<N;y++){
  if(f[x][y]==10)n1++;else if(f[x][y]==-9)n2++;else{printf("SELFTEST pair class failed\n");exit(1);}
 }
 if(n1!=72||n2!=48){printf("SELFTEST rank counts failed\n");exit(1);}
 int minphi=100000,maxphi=-100000;
 for(int S=0;S<NS;S++){
  for(int x=0;x<N;x++){int direct=0;for(int y=0;y<N;y++)if(S>>y&1)direct+=f[x][y];if(direct!=h[S][x]){printf("SELFTEST h failed S=%d x=%d\n",S,x);exit(1);}}
  int direct=0;for(int x=0;x<N;x++)for(int y=x+1;y<N;y++)if(((S>>x)^(S>>y))&1)direct+=f[x][y];
  if(direct!=phi[S]){printf("SELFTEST phi failed S=%d\n",S);exit(1);}
  if(S&&S!=NS-1){minphi=std::min(minphi,phi[S]);maxphi=std::max(maxphi,phi[S]);}
 }
 if(minphi!=24||maxphi!=336){printf("SELFTEST phi bounds failed\n");exit(1);}
 int maxcross=0;uint64_t paircount=0;
 for(int A=1;A<NS;A++){int ca=(NS-1)^A;for(int B=ca;B;B=(B-1)&ca){int ab=cross(A,B);if(ab!=cross(B,A)){printf("SELFTEST cross symmetry failed\n");exit(1);}maxcross=std::max(maxcross,std::abs(ab));paircount++;}}
 if(paircount!=42915650ULL||maxcross!=336){printf("SELFTEST cross bounds failed\n");exit(1);}
 printf("SELFTEST PASS: rank pairs=(%d,%d), row sums=36, direct h/phi tables exhaustive, min Phi=%d, max Phi=%d, ordered disjoint pairs=%llu, max |cross|=%d\n",n1,n2,minphi,maxphi,(unsigned long long)paircount,maxcross);
}

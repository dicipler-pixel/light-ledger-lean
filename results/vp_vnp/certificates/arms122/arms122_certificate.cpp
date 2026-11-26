#include <bits/stdc++.h>
using namespace std; using i128=__int128_t;
struct Perm{array<unsigned char,16> p;};
int qform(int x){int a=x>>3&1,b=x>>2&1,c=x>>1&1,d=x&1;return (a*d)^(b*c);}
vector<Perm> grp; vector<vector<int>>orbAt; int C[16][16]; static int K[1<<16];
int job=0,njobs=1; unsigned long long candidate=0,afterLeaf=0,foldok=0,pdok=0,stationaryok=0,singular=0,negative=0,zeroRow=0,dupRow=0; unsigned long long stopAfter=ULLONG_MAX;
int col[16],lowb[16],masks[5];
ofstream outSing,outNeg;
set<array<int,15>> singularSeen;
void make_group(){
 int im[720][16],nc=0;
 for(int code=0;code<65536;code++){
  int rows[4];for(int i=0;i<4;i++)rows[i]=(code>>(4*i))&15;
  int zimg[16]={};bool ok=true;
  for(int x=1;x<16;x++){int z=0;for(int i=0;i<4;i++)if(x>>i&1)z^=rows[i];zimg[x]=z;if(!z)ok=false;}
  if(!ok)continue;for(int x=0;x<16;x++)if(qform(zimg[x])!=qform(x)){ok=false;break;}
  if(ok)memcpy(im[nc++],zimg,sizeof(zimg));
 }
 if(nc!=72){cerr<<"linear group size "<<nc<<" not72\n";exit(2);} 
 for(int k=0;k<nc;k++)for(int t=0;t<16;t++){Perm p;for(int x=0;x<16;x++)p.p[x]=im[k][x]^t;grp.push_back(p);}
 for(int x=0;x<16;x++)for(int y=0;y<16;y++)C[x][y]=(x==y?0:(qform(x^y)?-9:10));
 // check invariance explicitly
 for(auto&p:grp)for(int x=0;x<16;x++)for(int y=0;y<16;y++)if(C[x][y]!=C[p.p[x]][p.p[y]]){cerr<<"BAD GROUP\n";exit(2);}
 memset(K,0,sizeof(K));static int sumc[1<<16][16];memset(sumc,0,sizeof(sumc));
 for(int m=1;m<1<<16;m++){int b=__builtin_ctz(m),z=m^(1<<b);K[m]=K[z]+36-2*sumc[z][b];for(int y=0;y<16;y++)sumc[m][y]=sumc[z][y]+C[b][y];}
}
void make_orbits(){vector<Perm>h=grp;for(int i=0;i<16;i++){
 vector<int>o;int seen=0;for(auto&p:h){int j=p.p[i];if(!(seen>>j&1)){seen|=1<<j;o.push_back(j);}}sort(o.begin(),o.end());orbAt.push_back(o);
 vector<Perm>hn;for(auto&p:h)if(p.p[i]==i)hn.push_back(p);h.swap(hn);
}}
// Splits are A, B+C, C, D+E, E. Only (1,2) and (3,4) are nested.
int rel5(int e,int f){
 return ((e==1&&f==2)||(e==2&&f==1)||(e==3&&f==4)||(e==4&&f==3))?1:-1;
}
bool foldable(int g[5][5]){
 int p[5],v[5];iota(p,p+5,0);fill(v,v+5,0);
 function<pair<int,int>(int)>find=[&](int x){if(p[x]==x)return pair<int,int>{x,0};auto z=find(p[x]);v[x]^=z.second;p[x]=z.first;return pair<int,int>{p[x],v[x]};};
 for(int e=0;e<5;e++)for(int f=e+1;f<5;f++)if(g[e][f]<0){int need=(rel5(e,f)==-1);auto[a,x]=find(e);auto[b,y]=find(f);if(a==b){if((x^y)!=need)return false;}else{p[a]=b;v[a]=x^y^need;}}
 return true;
}
i128 detmat(vector<vector<i128>> a){int n=a.size();i128 sign=1;
 for(int k=0;k<n-1;k++){
  if(a[k][k]==0){int r=k+1;while(r<n&&a[r][k]==0)r++;if(r==n)return 0;swap(a[r],a[k]);sign=-sign;}
  for(int i=k+1;i<n;i++)for(int j=k+1;j<n;j++)a[i][j]=(a[k][k]*a[i][j]-a[i][k]*a[k][j])/(k?a[k-1][k-1]:1);
  for(int i=k+1;i<n;i++)a[i][k]=0;
 }
 return n?sign*a[n-1][n-1]:1;
}
bool positiveDefinite5(int g[5][5]){
 // Sylvester for definiteness; leading zeros/singular fall through to KKT.
 vector<vector<i128>> a(5,vector<i128>(5));for(int i=0;i<5;i++)for(int j=0;j<5;j++)a[i][j]=g[i][j];
 for(int n=1;n<=5;n++){vector<vector<i128>>b(n,vector<i128>(n));for(int i=0;i<n;i++)for(int j=0;j<n;j++)b[i][j]=a[i][j];i128 d=detmat(b);if(d<=0)return false;}
 return true;
}
string str128(i128 x){if(!x)return"0";bool neg=x<0;if(neg)x=-x;string s;while(x){s.push_back('0'+x%10);x/=10;}if(neg)s.push_back('-');reverse(s.begin(),s.end());return s;}
string gramString(int g[5][5]){stringstream ss;ss<<col[0];for(int i=1;i<16;i++)ss<<','<<col[i];for(int i=0;i<5;i++)for(int j=i;j<5;j++)ss<<' '<<g[i][j];return ss.str();}
void stationary5(int g[5][5]){
 const int n=6;vector<vector<i128>>a(n,vector<i128>(n));vector<i128>b(n,0);b[5]=1;
 for(int i=0;i<5;i++){for(int j=0;j<5;j++)a[i][j]=g[i][j];a[i][5]=-1;a[5][i]=1;}a[5][5]=0;
 i128 d=detmat(a);
 if(d==0){
  singular++;
  array<int,15> key;int z=0;
  for(int i=0;i<5;i++)for(int j=i;j<5;j++)key[z++]=g[i][j];
  if(singularSeen.insert(key).second)outSing<<gramString(g)<<"\n";
  return;
 }
 bool pos=true;
 for(int k=0;k<5;k++){auto z=a;for(int i=0;i<6;i++)z[i][k]=b[i];i128 dn=detmat(z);if((d>0&&dn<=0)||(d<0&&dn>=0)){pos=false;break;}}
 auto z=a;for(int i=0;i<6;i++)z[i][5]=b[i];i128 dl=detmat(z);
 if((d>0&&dl<0)||(d<0&&dl>0)){
  if(pos){negative++;outNeg<<"lab/G "<<gramString(g)<<" det "<<str128(d)<<" lambdaNum "<<str128(dl)<<"\n";}
  else stationaryok++;
 }else stationaryok++;
}
void process(){
 afterLeaf++;
 if(afterLeaf%1000000==0)cerr<<"PROGRESS job "<<job<<" cand "<<candidate<<" leaf "<<afterLeaf<<" fold "<<foldok<<" pd "<<pdok<<" stat "<<stationaryok<<" zero "<<zeroRow<<" dup "<<dupRow<<" sing "<<singular<<" uniqueSing "<<singularSeen.size()<<" NEG "<<negative<<"\n";
 if(afterLeaf>=stopAfter){cerr<<"EARLY STOP\n";cerr<<"JOB "<<job<<" candidate "<<candidate<<" afterLeaf "<<afterLeaf<<" fold "<<foldok<<" pd "<<pdok<<" stationary "<<stationaryok<<" zero "<<zeroRow<<" dup "<<dupRow<<" singular "<<singular<<" NEG "<<negative<<"\n";outSing.close();outNeg.close();exit(0);}
 int g[5][5];for(int i=0;i<5;i++)for(int j=0;j<5;j++){int z=K[masks[i]]+K[masks[j]]-K[masks[i]^masks[j]];g[i][j]=z/2;}
 if(foldable(g)){foldok++;return;}
 bool zr=false;for(int i=0;i<5;i++){bool z=true;for(int j=0;j<5;j++)if(g[i][j])z=false;if(z)zr=true;}if(zr){zeroRow++;return;}
 // Identical rows are NOT a copositivity shortcut; retain those cases.
 if(positiveDefinite5(g)){pdok++;return;}
 stationary5(g);
 return;
}
bool leafCanonical(){
 // Interchange the two length-two arms: 2<->4 and 3<->5.
 for(int i=0;i<16;i++){
  int sw=col[i];if(sw==2)sw=4;else if(sw==4)sw=2;else if(sw==3)sw=5;else if(sw==5)sw=3;
  if(sw<col[i])return false;if(sw>col[i])return true;
 }
 return true;
}
void dfs(int i){
 if(i==16){candidate++;process();return;}
 int start=lowb[i],end=6;
 for(int v=start;v<end;v++){
  if(i==1){int pairindex=col[0]*6+v;if(pairindex%njobs!=job)continue;}
  int oldlo[16],oldm[5];for(int j=i+1;j<16;j++)oldlo[j]=lowb[j];memcpy(oldm,masks,sizeof(masks));
  for(int j:orbAt[i])if(j>i)lowb[j]=max(lowb[j],v);
  col[i]=v;
  static int cv[6]={0,1,2,6,8,24};int bits=cv[v];for(int e=0;e<5;e++)if(bits>>e&1)masks[e]|=1<<i;
  dfs(i+1);
  for(int j=i+1;j<16;j++)lowb[j]=oldlo[j];memcpy(masks,oldm,sizeof(masks));
 }
}
int main(int argc,char**argv){if(argc>1)job=atoi(argv[1]);if(argc>2)njobs=atoi(argv[2]);if(argc>3)stopAfter=strtoull(argv[3],0,10);make_group();make_orbits();outSing.open("singular_"+to_string(job)+".txt");outNeg.open("negative_"+to_string(job)+".txt");
 dfs(0);cerr<<"JOB "<<job<<" candidate "<<candidate<<" afterLeaf "<<afterLeaf<<" fold "<<foldok<<" pd "<<pdok<<" stationary "<<stationaryok<<" zero "<<zeroRow<<" dup "<<dupRow<<" singular "<<singular<<" NEG "<<negative<<"\n";
 outSing.close();outNeg.close();return 0;
}

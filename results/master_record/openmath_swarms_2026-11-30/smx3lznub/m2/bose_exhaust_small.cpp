#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using namespace std;
struct F { int x,y; };
static bool operator==(F a,F b){return a.x==b.x&&a.y==b.y;}
static int p,disc;
static F mul(F a,F b){return {(int)(((int64_t)a.x*b.x+(int64_t)disc*a.y%p*b.y)%p),(int)(((int64_t)a.x*b.y+(int64_t)a.y*b.x)%p)};}
static F pw(F a,int e){F r{1,0};while(e){if(e&1)r=mul(r,a);a=mul(a,a);e>>=1;}return r;}
static bool prime(int n){if(n<2)return false;for(int d=2;d*d<=n;++d)if(n%d==0)return false;return true;}
static vector<int> factors(int n){vector<int>q;for(int d=2;d*d<=n;++d)if(n%d==0){q.push_back(d);while(n%d==0)n/=d;}if(n>1)q.push_back(n);return q;}
static int modpow(int a,int e,int m){int64_t r=1,x=a;while(e){if(e&1)r=r*x%m;x=x*x%m;e>>=1;}return r;}
static bool sidon(const vector<int>&a){vector<int>d;for(int i=0;i<(int)a.size();++i)for(int j=0;j<i;++j)d.push_back(a[i]-a[j]);sort(d.begin(),d.end());return adjacent_find(d.begin(),d.end())==d.end();}
int main(int argc,char**argv){
 int qmax=argc>1?stoi(argv[1]):53;
 for(p=3;p<=qmax;p+=2)if(prime(p)&&p>=29){
  int v=p*p-1;disc=2;while(modpow(disc,(p-1)/2,p)!=p-1)++disc;auto fac=factors(v);
  int best=v,btx=0,bty=0,bu=0,generators=0,units=0;vector<int>bestw;
  for(int ty=0;ty<p;++ty)for(int tx=0;tx<p;++tx){if(tx==0&&ty==0)continue;F theta{tx,ty};bool primitive=true;for(int r:fac)if(pw(theta,v/r)==F{1,0})primitive=false;if(!primitive)continue;++generators;
   vector<int>a;F z{1,0};for(int i=0;i<v;++i){if(z.y==theta.y){int aa=(z.x-theta.x)%p;if(aa<0)aa+=p;a.push_back(i);}z=mul(z,theta);}if((int)a.size()!=p){cerr<<"bad size\n";return 2;}
   vector<int>b(p);for(int u=1;u<v;++u)if(gcd(u,v)==1){++units;for(int i=0;i<p;++i)b[i]=(int64_t)u*a[i]%v;sort(b.begin(),b.end());int gap=v-b[p-1]+b[0],start=0;for(int i=1;i<p;++i)if(b[i]-b[i-1]>gap){gap=b[i]-b[i-1];start=i;}int d=v-gap;if(d<best){best=d;btx=tx;bty=ty;bu=u;bestw=b;for(int&x:bestw)x=(x-b[start]+v)%v;sort(bestw.begin(),bestw.end());}}
  }
  int64_t s=(int64_t)p*p-best;bool ref=s>0&&100*s*s>361*(int64_t)p*p*p;bool ok=sidon(bestw);
  cout<<"q "<<p<<" generators "<<generators<<" unit_pairs "<<units<<" d "<<best<<" theta "<<btx<<" "<<bty<<" u "<<bu<<" saving "<<s<<" gamma_squared "<<s*s<<"/"<<(int64_t)p*p*p<<" refutes "<<ref<<" sidon "<<ok<<"\nmarks ";for(int x:bestw)cout<<x<<' ';cout<<"\n";
  if(!ok)return 3;
 }
}

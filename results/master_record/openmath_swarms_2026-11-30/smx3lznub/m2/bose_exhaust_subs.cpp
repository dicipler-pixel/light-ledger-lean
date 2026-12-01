#include <algorithm>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
struct F{int x,y;};static bool operator==(F a,F b){return a.x==b.x&&a.y==b.y;}
static int p,disc;
static F mul(F a,F b){return {(int)(((int64_t)a.x*b.x+(int64_t)disc*a.y%p*b.y)%p),(int)(((int64_t)a.x*b.y+(int64_t)a.y*b.x)%p)};}
static F pw(F a,int e){F r{1,0};while(e){if(e&1)r=mul(r,a);a=mul(a,a);e>>=1;}return r;}
static bool prime(int n){if(n<2)return false;for(int d=2;d*d<=n;++d)if(n%d==0)return false;return true;}
static vector<int>factors(int n){vector<int>q;for(int d=2;d*d<=n;++d)if(n%d==0){q.push_back(d);while(n%d==0)n/=d;}if(n>1)q.push_back(n);return q;}
static int modpow(int a,int e,int m){int64_t r=1,x=a;while(e){if(e&1)r=r*x%m;x=x*x%m;e>>=1;}return r;}
static bool sidon(const vector<int>&a){vector<int>d;for(int i=0;i<(int)a.size();++i)for(int j=0;j<i;++j)d.push_back(a[i]-a[j]);sort(d.begin(),d.end());return adjacent_find(d.begin(),d.end())==d.end();}
int main(int argc,char**argv){int qmax=argc>1?stoi(argv[1]):53;vector<int>best(qmax+1,1e9);vector<vector<int>>wbest(qmax+1);int64_t pairs=0;
 for(p=29;p<=qmax;p+=2)if(prime(p)){int v=p*p-1;disc=2;while(modpow(disc,(p-1)/2,p)!=p-1)++disc;auto fac=factors(v);
  for(int ty=0;ty<p;++ty)for(int tx=0;tx<p;++tx){if(tx==0&&ty==0)continue;F th{tx,ty};bool prim=true;for(int r:fac)if(pw(th,v/r)==F{1,0})prim=false;if(!prim)continue;vector<int>a;F z{1,0};for(int i=0;i<v;++i){if(z.y==th.y)a.push_back(i);z=mul(z,th);}if((int)a.size()!=p)return 2;
   vector<int>b(p),g(2*p);for(int u=1;u<v;++u)if(gcd(u,v)==1){++pairs;for(int i=0;i<p;++i)b[i]=(int64_t)u*a[i]%v;sort(b.begin(),b.end());for(int i=0;i<p-1;++i)g[i]=b[i+1]-b[i];g[p-1]=v-b[p-1]+b[0];for(int i=0;i<p;++i)g[p+i]=g[i];
    for(int k=29;k<=p&&k<=qmax;++k){int len=k-1,sum=0;for(int j=0;j<len;++j)sum+=g[j];int d=sum,start=0;for(int i=1;i<p;++i){sum+=g[i+len-1]-g[i-1];if(sum<d){d=sum;start=i;}}if(d<best[k]){best[k]=d;vector<int>w;for(int j=0;j<k;++j){int idx=start+j;int point=idx<p?b[idx]:b[idx-p]+v;w.push_back(point-b[start]);}wbest[k]=w;}}
   }
  }cerr<<"finished q="<<p<<" pairs_so_far="<<pairs<<"\n";
 }
 cout<<"generator_multiplier_pairs "<<pairs<<"\n";
 for(int k=29;k<=qmax;++k)if(best[k]<1e9){int64_t s=(int64_t)k*k-best[k];bool ref=s>0&&100*s*s>361*(int64_t)k*k*k;bool ok=sidon(wbest[k])&&(int)wbest[k].size()==k&&wbest[k].back()-wbest[k].front()==best[k];cout<<"k "<<k<<" d "<<best[k]<<" saving "<<s<<" gamma_squared "<<s*s<<"/"<<(int64_t)k*k*k<<" refutes "<<ref<<" sidon "<<ok<<"\nmarks ";for(int x:wbest[k])cout<<x<<' ';cout<<"\n";if(!ok){cerr<<"bad witness construction k="<<k<<"\n";return 3;}}
}

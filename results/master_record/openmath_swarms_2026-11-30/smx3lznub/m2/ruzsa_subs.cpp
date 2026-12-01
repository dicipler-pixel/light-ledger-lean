#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
static int modpow(int a,int e,int m){int64_t r=1,x=a;while(e){if(e&1)r=r*x%m;x=x*x%m;e>>=1;}return r;}
static bool prime(int n){if(n<2)return false;for(int d=2;d*d<=n;++d)if(n%d==0)return false;return true;}
static vector<int>factors(int n){vector<int>q;for(int d=2;d*d<=n;++d)if(n%d==0){q.push_back(d);while(n%d==0)n/=d;}if(n>1)q.push_back(n);return q;}
static int proot(int p){auto q=factors(p-1);for(int g=2;g<p;++g){bool ok=true;for(int r:q)if(modpow(g,(p-1)/r,p)==1)ok=false;if(ok)return g;}return 0;}
static bool sidon(const vector<int>&a){vector<int>d;for(int i=0;i<(int)a.size();++i)for(int j=0;j<i;++j)d.push_back(a[i]-a[j]);sort(d.begin(),d.end());return adjacent_find(d.begin(),d.end())==d.end();}
int main(int argc,char**argv){int pmax=argc>1?stoi(argv[1]):151;vector<int>best(pmax,1e9);vector<vector<int>>wbest(pmax);int64_t units=0;
 for(int p=29;p<=pmax;p+=2)if(prime(p)){int n=p-1,v=p*n,g0=proot(p),x=1;vector<int>a(n);for(int i=0;i<n;++i){a[i]=(p*i-n*x)%v;if(a[i]<0)a[i]+=v;x=(int64_t)x*g0%p;}
  vector<int>b(n),g(2*n);for(int u=1;u<v;++u)if(gcd(u,v)==1){++units;for(int i=0;i<n;++i)b[i]=(int64_t)u*a[i]%v;sort(b.begin(),b.end());for(int i=0;i<n-1;++i)g[i]=b[i+1]-b[i];g[n-1]=v-b[n-1]+b[0];for(int i=0;i<n;++i)g[n+i]=g[i];
   for(int k=29;k<=n&&k<pmax;++k){int len=k-1,sum=0;for(int j=0;j<len;++j)sum+=g[j];int d=sum,start=0;for(int i=1;i<n;++i){sum+=g[i+len-1]-g[i-1];if(sum<d){d=sum;start=i;}}if(d<best[k]){best[k]=d;vector<int>w;for(int j=0;j<k;++j){int idx=start+j,point=idx<n?b[idx]:b[idx-n]+v;w.push_back(point-b[start]);}wbest[k]=w;}}
  }cerr<<"finished p="<<p<<" units_so_far="<<units<<"\n";
 }
 cout<<"unit_multipliers "<<units<<"\n";for(int k=29;k<pmax;++k)if(best[k]<1e9){int64_t s=(int64_t)k*k-best[k];bool ref=s>0&&100*s*s>361*(int64_t)k*k*k;bool ok=sidon(wbest[k])&&(int)wbest[k].size()==k&&wbest[k].back()-wbest[k].front()==best[k];cout<<"k "<<k<<" d "<<best[k]<<" saving "<<s<<" gamma_squared "<<s*s<<"/"<<(int64_t)k*k*k<<" refutes "<<ref<<" sidon "<<ok<<"\nmarks ";for(int x:wbest[k])cout<<x<<' ';cout<<"\n";if(!ok)return 3;}
}

#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using namespace std;
struct F { int x, y; };
static bool operator==(F a, F b) { return a.x == b.x && a.y == b.y; }
static int p, disc;
static F mul(F a, F b) { return {(int)(((int64_t)a.x*b.x+(int64_t)disc*a.y%p*b.y)%p), (int)(((int64_t)a.x*b.y+(int64_t)a.y*b.x)%p)}; }
static F pw(F a, int e) {
    F r{1,0};
    while(e) { if(e&1) r=mul(r,a); a=mul(a,a); e>>=1; }
    return r;
}
static bool prime(int n) { if(n<2)return false; for(int d=2;d*d<=n;++d)if(n%d==0)return false; return true; }
static vector<int> factors(int n) { vector<int> q; for(int d=2;d*d<=n;++d)if(n%d==0){q.push_back(d);while(n%d==0)n/=d;}if(n>1)q.push_back(n);return q; }
static int modpow(int a,int e,int m){int64_t r=1,x=a;while(e){if(e&1)r=r*x%m;x=x*x%m;e>>=1;}return r;}
static bool sidon(const vector<int>& a) { vector<int> ds; for(int i=0;i<(int)a.size();++i)for(int j=0;j<i;++j)ds.push_back(a[i]-a[j]);sort(ds.begin(),ds.end());return adjacent_find(ds.begin(),ds.end())==ds.end(); }
int main(int argc,char**argv){
    int qmax=argc>1?stoi(argv[1]):487; string outfile=argc>2?argv[2]:"bose_best.txt";
    vector<int> best(1000,1e9),bq(1000),bt(1000),bu(1000);vector<vector<int>> witness(1000);
    for(p=3;p<=qmax;p+=2)if(prime(p)){
        int v=p*p-1; disc=2;while(modpow(disc,(p-1)/2,p)!=p-1)++disc;
        F theta{0,1}; bool found=false;int tx=0,ty=0;auto fac=factors(v);
        for(ty=0;ty<p&&!found;++ty)for(tx=0;tx<p&&!found;++tx){if(tx==0&&ty==0)continue;F z{tx,ty};found=true;for(int r:fac)if(pw(z,v/r)==F{1,0})found=false;if(found)theta=z;}
        if(!found){cerr<<"no generator "<<p<<"\n";return 2;}
        tx=theta.x;ty=theta.y;
        vector<int>a;F z{1,0};for(int i=0;i<v;++i){if(z==F{tx,ty}){
                // This branch is never used; retained only to keep the generator type simple.
            } if(z.y==theta.y){int a0=(z.x-theta.x)%p;if(a0<0)a0+=p;a.push_back(i);} z=mul(z,theta);}
        if((int)a.size()!=p){cerr<<"bad Bose size p="<<p<<" n="<<a.size()<<"\n";return 3;}
        cerr<<"p "<<p<<" theta "<<tx<<" "<<ty<<" disc "<<disc<<"\n";
        vector<int>b(p);
        for(int u=1;u<v;++u)if(gcd(u,v)==1){
            for(int i=0;i<p;++i)b[i]=(int64_t)u*a[i]%v;sort(b.begin(),b.end());
            int gap=v-b[p-1]+b[0],start=0;for(int i=1;i<p;++i)if(b[i]-b[i-1]>gap){gap=b[i]-b[i-1];start=i;}
            int d=v-gap;if(d<best[p]){best[p]=d;bq[p]=p;bt[p]=tx*p+ty;bu[p]=u;vector<int>w=b;for(int&x:w)x=(x-b[start]+v)%v;sort(w.begin(),w.end());witness[p]=w;}
        }
    }
    ofstream out(outfile);ofstream witnesses_out(outfile+".witnesses");out<<"# Bose-Chowla exhaustive-unit scan one generator per prime; k d q theta_code u saving gamma_sq_num gamma_sq_den refutes_1.9\n";
    for(int k=2;k<=qmax&&k<1000;++k)if(best[k]<1e9){int64_t s=(int64_t)k*k-best[k];bool ref=s>0&&100*s*s>361*(int64_t)k*k*k;out<<k<<' '<<best[k]<<' '<<bq[k]<<' '<<bt[k]<<' '<<bu[k]<<' '<<s<<' '<<s*s<<' '<<(int64_t)k*k*k<<' '<<ref<<"\n";if(!sidon(witness[k])||witness[k].back()-witness[k].front()!=best[k]){cerr<<"witness verification failed k="<<k<<"\n";return 4;}witnesses_out<<k<<" diameter "<<best[k]<<" marks ";for(int x:witness[k])witnesses_out<<x<<' ';witnesses_out<<"\n";if(k==28||k==29||k==30||k==qmax||ref){cerr<<"RESULT k "<<k<<" d "<<best[k]<<" q "<<bq[k]<<" theta_code "<<bt[k]<<" u "<<bu[k]<<" save "<<s<<" refutes "<<ref<<" sidon "<<sidon(witness[k])<<"\n";if(ref){out<<"# witness ";for(int x:witness[k])out<<x<<' ';out<<"\n";}}}
}

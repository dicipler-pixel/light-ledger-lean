// Independent exact enumerator for unit-scaled Ruzsa sets.
// No use of ruzsa.py, SymPy, or floating-point arithmetic.
#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <string>
#include <tuple>
#include <vector>
using namespace std;
using i64 = long long;

static i64 modpow(i64 a, i64 e, i64 m) {
    i64 r = 1;
    while (e) { if (e & 1) r = r * a % m; a = a * a % m; e >>= 1; }
    return r;
}
static bool prime(int p) {
    if (p < 2) return false;
    for (int d = 2; d * d <= p; ++d) if (p % d == 0) return false;
    return true;
}
static vector<int> factors(int n) {
    vector<int> f;
    for (int d = 2; d * d <= n; ++d) if (n % d == 0) {
        f.push_back(d); while (n % d == 0) n /= d;
    }
    if (n > 1) f.push_back(n);
    return f;
}
static bool primitive(int g, int p, const vector<int>& f) {
    for (int ell : f) if (modpow(g, (p - 1) / ell, p) == 1) return false;
    return true;
}
static vector<int> ruzsa(int p, int g, const vector<int>& f) {
    if (!primitive(g, p, f)) abort();
    int k = p - 1, v = p * k;
    vector<int> a;
    int power = 1;
    for (int i = 1; i <= k; ++i) {
        power = (i64)power * g % p;
        int t = (i - power) % p; if (t < 0) t += p;
        int x = (i + t * k) % v;
        if (x % k != i % k || x % p != power) abort();
        a.push_back(x);
    }
    sort(a.begin(), a.end());
    if (a.size() != (size_t)k || unique(a.begin(), a.end()) != a.end()) abort();
    return a;
}
// This checker intentionally uses only the final residue list, not construction theory.
static void check_cert(const vector<int>& r, int v, const vector<int>& marks, int N, int gap) {
    int k = r.size();
    vector<bool> seen(v, false);
    int sum_count = 0;
    for (int i = 0; i < k; ++i) for (int j = i; j < k; ++j) {
        int s = (r[i] + r[j]) % v;
        if (seen[s]) { cerr << "modular sum collision\n"; abort(); }
        seen[s] = true; ++sum_count;
    }
    if (sum_count != k * (k + 1) / 2) abort();
    if (marks.size() != (size_t)k || marks.front() != 1 || marks.back() != N) abort();
    vector<bool> diff(N, false), integer_sums(2 * N + 1, false);
    int dc = 0, sc = 0;
    for (int i = 0; i < k; ++i) {
        if (marks[i] < 1 || marks[i] > N || (i && marks[i-1] >= marks[i])) abort();
        for (int j = i; j < k; ++j) {
            int s = marks[i] + marks[j];
            if (integer_sums[s]) { cerr << "integer sum collision\n"; abort(); }
            integer_sums[s] = true; ++sc;
        }
        for (int j = 0; j < i; ++j) {
            int d = marks[i] - marks[j];
            if (diff[d]) { cerr << "difference collision\n"; abort(); }
            diff[d] = true; ++dc;
        }
    }
    if (dc != k * (k - 1) / 2 || sc != k * (k + 1) / 2) abort();
    if (N != v - gap + 1) abort();
}
int main(int argc, char** argv) {
    if (argc != 3) { cerr << "usage: ruzsa_independent PMIN PMAX\n"; return 2; }
    int pmin = atoi(argv[1]), pmax = atoi(argv[2]);
    cout << "p,k,v,N,g,u,G,cases,marks\n";
    for (int p = pmin; p <= pmax; ++p) if (prime(p) && p >= 3) {
        int k = p - 1, v = p * k;
        auto f = factors(k);
        i64 cases = 0;
        int bestN = v + 1, bestg = 0, bestu = 0, bestgap = 0;
        vector<int> bestres, bestmarks;
        for (int g = 2; g < p; ++g) if (primitive(g, p, f)) {
            auto base = ruzsa(p, g, f);
            for (int u = 1; u < v; ++u) if (gcd(u, v) == 1) {
                ++cases;
                vector<int> r(k);
                for (int i = 0; i < k; ++i) r[i] = (i64)u * base[i] % v;
                sort(r.begin(), r.end());
                int gap = -1, at = -1;
                for (int j = 0; j < k; ++j) {
                    int d = (r[(j + 1) % k] - r[j] + v) % v;
                    if (d > gap) { gap = d; at = j; }
                }
                int start = r[(at + 1) % k], N = v - gap + 1;
                vector<int> marks(k);
                for (int i = 0; i < k; ++i) marks[i] = (r[i] - start + v) % v + 1;
                sort(marks.begin(), marks.end());
                auto key = tie(N, g, u, marks);
                static_assert(is_same<decltype(key), tuple<int&,int&,int&,vector<int>&>>::value,
                              "reference tuple");
                if (bestres.empty() || key < tie(bestN, bestg, bestu, bestmarks)) {
                    bestN = N; bestg = g; bestu = u; bestgap = gap;
                    bestres = r; bestmarks = marks;
                }
            }
        }
        check_cert(bestres, v, bestmarks, bestN, bestgap);
        cout << p << ',' << k << ',' << v << ',' << bestN << ',' << bestg << ',' << bestu
             << ',' << bestgap << ',' << cases << ",\"";
        for (int i = 0; i < k; ++i) { if (i) cout << ' '; cout << bestmarks[i]; }
        cout << "\"\n";
    }
}

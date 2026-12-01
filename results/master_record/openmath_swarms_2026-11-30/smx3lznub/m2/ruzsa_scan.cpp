#include <algorithm>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using namespace std;

static int modpow(int a, int e, int m) {
    int64_t r = 1, x = a;
    while (e) {
        if (e & 1) r = r * x % m;
        x = x * x % m;
        e >>= 1;
    }
    return (int)r;
}
static bool prime(int n) {
    if (n < 2) return false;
    for (int d = 2; d * d <= n; ++d) if (n % d == 0) return false;
    return true;
}
static vector<int> prime_factors(int n) {
    vector<int> q;
    for (int d = 2; d * d <= n; ++d) if (n % d == 0) {
        q.push_back(d);
        while (n % d == 0) n /= d;
    }
    if (n > 1) q.push_back(n);
    return q;
}
static int primitive_root(int p) {
    auto q = prime_factors(p - 1);
    for (int g = 2; g < p; ++g) {
        bool ok = true;
        for (int r : q) if (modpow(g, (p - 1) / r, p) == 1) ok = false;
        if (ok) return g;
    }
    return 0;
}
static bool is_sidon(const vector<int>& a) {
    vector<int> diffs;
    for (int i = 0; i < (int)a.size(); ++i)
        for (int j = 0; j < i; ++j) diffs.push_back(a[i] - a[j]);
    sort(diffs.begin(), diffs.end());
    return adjacent_find(diffs.begin(), diffs.end()) == diffs.end();
}

int main(int argc, char** argv) {
    int pmax = argc > 1 ? stoi(argv[1]) : 151;
    string outfile = argc > 2 ? argv[2] : "ruzsa_best.txt";
    vector<int> best(1000, 1e9), bp(1000), bg(1000), bu(1000);
    vector<vector<int>> witness(1000);
    for (int p = 3; p <= pmax; p += 2) if (prime(p)) {
        int n = p - 1, v = p * n, g = primitive_root(p);
        vector<int> a(n);
        int x = 1;
        for (int i = 0; i < n; ++i) {
            int z = (p * i - n * x) % v;
            if (z < 0) z += v;
            a[i] = z;
            x = (int)((int64_t)x * g % p);
        }
        cerr << "p " << p << " g " << g << "\n";
        vector<int> b(n);
        for (int u = 1; u < v; ++u) if (gcd(u, v) == 1) {
            for (int i = 0; i < n; ++i) b[i] = (int)((int64_t)u * a[i] % v);
            sort(b.begin(), b.end());
            int largest_gap = v - b[n - 1] + b[0];
            for (int i = 1; i < n; ++i) largest_gap = max(largest_gap, b[i] - b[i - 1]);
            int d = v - largest_gap;
            if (d < best[n]) {
                best[n] = d; bp[n] = p; bg[n] = g; bu[n] = u;
                int start = 0, gap = v - b[n - 1] + b[0];
                for (int i = 1; i < n; ++i) if (b[i] - b[i - 1] > gap) {
                    gap = b[i] - b[i - 1]; start = i;
                }
                vector<int> w = b;
                for (int& z : w) z = (z - b[start] + v) % v;
                sort(w.begin(), w.end());
                witness[n] = w;
            }
        }
    }
    ofstream out(outfile);
    ofstream witnesses_out(outfile + ".witnesses");
    out << "# Ruzsa exhaustive-unit scan; columns k diameter p g u saving gamma_sq_num gamma_sq_den refutes_1.9\n";
    for (int k = 2; k < pmax && k < 1000; ++k) if (best[k] < 1e9) {
        int64_t s = (int64_t)k * k - best[k];
        bool refutes = s > 0 && 100 * s * s > 361 * (int64_t)k * k * k;
        out << k << ' ' << best[k] << ' ' << bp[k] << ' ' << bg[k] << ' ' << bu[k] << ' ' << s << ' '
            << s * s << ' ' << (int64_t)k * k * k << ' ' << refutes << "\n";
        if (!is_sidon(witness[k]) || witness[k].back() - witness[k].front() != best[k]) {
            cerr << "witness verification failed at k=" << k << "\n";
            return 4;
        }
        witnesses_out << k << " diameter " << best[k] << " marks ";
        for (int z : witness[k]) witnesses_out << z << ' ';
        witnesses_out << "\n";
        if (k == 482 || refutes || k == pmax - 1 || (k >= 28 && k <= 34)) {
            cerr << "RESULT k " << k << " d " << best[k] << " p " << bp[k] << " g " << bg[k]
                 << " u " << bu[k] << " save " << s << " refutes " << refutes << " sidon "
                 << is_sidon(witness[k]) << "\n";
            if (refutes) {
                out << "# witness ";
                for (int z : witness[k]) out << z << ' ';
                out << "\n";
            }
        }
    }
    return 0;
}

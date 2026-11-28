// Exact maximum nonempty modular Sidon subsets of Z_v.
// A is Sidon iff every nonzero residue has at most one ordered representation
// a-b (a,b in A, a != b). No floating-point arithmetic is used.
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <sstream>
#include <string>
#include <utility>
#include <vector>
using namespace std;

struct Decision {
    int v, target;
    vector<int> a{0};
    vector<uint64_t> bits;
    vector<int> witness;
    uint64_t nodes = 0, rejected_candidates = 0;
    bool found = false;
    Decision(int modulus, int wanted) : v(modulus), target(wanted), bits((v + 63) / 64, 0) {}
    bool used(int d) const { return (bits[d / 64] >> (d % 64)) & 1ULL; }
    void set(int d) { bits[d / 64] |= 1ULL << (d % 64); }
    void clear(int d) { bits[d / 64] &= ~(1ULL << (d % 64)); }
    bool dfs(int next) {
        ++nodes;
        int s = static_cast<int>(a.size());
        if (s == target) { witness = a; found = true; return true; }
        int need = target - s;
        if (v - next < need) return false;
        // With 0 fixed, reflection permits least positive element <= floor(v/2).
#ifdef NO_REFLECTION
        int last = v - 1; // Validation build: do not use reflection symmetry.
#else
        int last = (s == 1 ? v / 2 : v - 1);
#endif
        last = min(last, v - need);
        if (last < next) return false;
        for (int x = next; x <= last; ++x) {
            vector<int> added;
            added.reserve(2 * a.size());
            bool ok = true;
            for (int y : a) {
                int d = x - y; if (d < 0) d += v;
                int e = y - x; if (e < 0) e += v;
                if (used(d)) { ok = false; break; }
                set(d); added.push_back(d);
                if (used(e)) { ok = false; break; }
                set(e); added.push_back(e);
            }
            if (ok) {
                a.push_back(x);
                if (dfs(x + 1)) return true;
                a.pop_back();
            } else ++rejected_candidates;
            for (int d : added) clear(d);
        }
        return false;
    }
    bool run() {
        if (target == 1) { ++nodes; witness = a; found = true; return true; }
        return dfs(1);
    }
};

static int difference_bound(int v) {
    int k = 1;
    while (static_cast<int64_t>(k + 1) * k <= v - 1) ++k;
    return k;
}
static string join(const vector<int>& a) {
    ostringstream out;
    for (size_t i = 0; i < a.size(); ++i) { if (i) out << ' '; out << a[i]; }
    return out.str();
}
int main(int argc, char** argv) {
    if (argc < 2 || argc > 3) {
        cerr << "usage: modular_sidon VMAX [VMIN]\n"; return 2;
    }
    int vmax = atoi(argv[1]), vmin = (argc == 3 ? atoi(argv[2]) : 1);
    if (vmin < 1 || vmax < vmin || vmax > 1000000) {
        cerr << "require 1 <= VMIN <= VMAX <= 1000000\n"; return 2;
    }
    cout << "v,difference_bound,max_size,witness,failed_target_nodes,total_nodes,rejected_candidates,elapsed_us\n";
    for (int v = vmin; v <= vmax; ++v) {
        auto start = chrono::steady_clock::now();
        int bound = difference_bound(v);
        uint64_t total_nodes = 0, total_rejected = 0;
        vector<pair<int, uint64_t>> failures;
        vector<int> witness;
        int answer = 0;
        for (int target = bound; target >= 1; --target) {
            Decision d(v, target);
            bool possible = d.run();
            total_nodes += d.nodes;
            total_rejected += d.rejected_candidates;
            if (possible) { witness = d.witness; answer = target; break; }
            failures.emplace_back(target, d.nodes);
        }
        auto elapsed = chrono::duration_cast<chrono::microseconds>(chrono::steady_clock::now() - start).count();
        ostringstream fs;
        for (size_t i = 0; i < failures.size(); ++i) {
            if (i) fs << ';';
            fs << failures[i].first << ':' << failures[i].second;
        }
        cout << v << ',' << bound << ',' << answer << ",\"" << join(witness) << "\",\""
             << fs.str() << "\"," << total_nodes << ',' << total_rejected << ',' << elapsed << '\n';
    }
}

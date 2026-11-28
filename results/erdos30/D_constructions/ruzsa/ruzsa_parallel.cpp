// Deterministic OpenMP wrapper: primitive roots are searched independently.
#define main ruzsa_sequential_main
#include "ruzsa_independent.cpp"
#undef main
#ifdef _OPENMP
#include <omp.h>
#endif

struct Candidate {
    bool valid = false;
    int N = 0, g = 0, u = 0, gap = 0;
    i64 cases = 0;
    vector<int> residues, marks;
};

int main(int argc, char** argv) {
    if (argc != 3) { cerr << "usage: ruzsa_parallel PMIN PMAX\n"; return 2; }
    int pmin = atoi(argv[1]), pmax = atoi(argv[2]);
    cout << "p,k,v,N,g,u,G,cases,marks\n";
    for (int p = pmin; p <= pmax; ++p) if (prime(p) && p >= 3) {
        int k = p - 1, v = p * k;
        auto f = factors(k);
        vector<int> roots;
        for (int g = 2; g < p; ++g) if (primitive(g, p, f)) roots.push_back(g);
        vector<Candidate> slot(roots.size());
        #pragma omp parallel for schedule(dynamic)
        for (size_t ri = 0; ri < roots.size(); ++ri) {
            int g = roots[ri];
            auto base = ruzsa(p, g, f);
            Candidate c;
            c.valid = true; c.N = v + 1; c.g = g; c.u = v;
            for (int u = 1; u < v; ++u) if (gcd(u, v) == 1) {
                ++c.cases;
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
                if (c.residues.empty() || tie(N, g, u, marks) < tie(c.N, c.g, c.u, c.marks)) {
                    c.N = N; c.u = u; c.gap = gap; c.residues = r; c.marks = marks;
                }
            }
            slot[ri] = std::move(c);
        }
        Candidate best;
        best.N = v + 1; best.g = p; best.u = v;
        i64 cases = 0;
        // Ascending root order and the same strict comparison make this deterministic.
        for (const Candidate& c : slot) {
            cases += c.cases;
            if (c.valid && (best.residues.empty() ||
                tie(c.N, c.g, c.u, c.marks) < tie(best.N, best.g, best.u, best.marks))) {
                best.N = c.N; best.g = c.g; best.u = c.u; best.gap = c.gap;
                best.residues = c.residues; best.marks = c.marks;
            }
        }
        check_cert(best.residues, v, best.marks, best.N, best.gap);
        cout << p << ',' << k << ',' << v << ',' << best.N << ',' << best.g << ',' << best.u
             << ',' << best.gap << ',' << cases << ",\"";
        for (int i = 0; i < k; ++i) { if (i) cout << ' '; cout << best.marks[i]; }
        cout << "\"\n";
    }
}

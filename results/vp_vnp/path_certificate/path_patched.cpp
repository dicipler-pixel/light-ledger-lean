// Exact exhaustive copositivity check for maps from M_2(F_2) to a 4-vertex path.
// Build: g++ -O3 -march=native -fopenmp -std=c++17 path_enum.cpp -o path_enum
// Run:   OMP_NUM_THREADS=4 ./path_enum [number_of_matrices (<=16)] [C_bound]
// C_bound is for benchmarking only: 65536 means every third cut C.
#include <algorithm>
#include <array>
#include <atomic>
#include <cstdint>
#include <cstdlib>
#include <functional>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
#include <unordered_set>
#include <mutex>
#include <cstdio>
#ifdef _OPENMP
#include <omp.h>
#endif

using i64 = long long;
using u64 = unsigned long long;
using u32 = uint32_t;
using u16 = uint16_t;

struct Stats {
    u64 chains = 0;
    u64 nonnegative_offdiagonal = 0;
    u64 edge_failures = 0;
    u64 negative_determinants = 0;
    u64 positive_stationary = 0;
    u64 counterexamples = 0;
    u64 diagonal_failures = 0;
    u64 det_zero = 0;
    u64 det0_v0 = 0;
    std::unordered_set<u64> grams;
    std::unordered_set<u64> *all_grams = nullptr;
    std::mutex *mtx = nullptr;
    u64 counterexamples_det_pos = 0;
};

static inline i64 det3(i64 a, i64 b, i64 c, i64 d, i64 e, i64 f) {
    return a*d*f + 2*b*c*e - a*e*e - d*c*c - f*b*b;
}

int rank_of(int x) {
    if (x == 0) return 0;
    // bits are [a,b,c,d] for [[a,b],[c,d]]; determinant is in F_2.
    int det = ((x & 1) & ((x >> 3) & 1)) ^ (((x >> 1) & 1) & ((x >> 2) & 1));
    return det ? 2 : 1;
}

int main(int argc, char** argv) {
    int N = argc > 1 ? std::atoi(argv[1]) : 16;
    int C_bound = argc > 2 ? std::atoi(argv[2]) : (1 << N);
    if (N < 1 || N > 16 || C_bound < 1 || C_bound > (1 << N)) return 2;
    const int full = (1 << N) - 1;
    const int tern_size = [] (int n) { int x=1; while (n--) x *= 3; return x; }(N);
    (void)full; (void)tern_size;

    int h[256];
    for (int z=0; z<256; ++z) {
        int r = rank_of(z);
        h[z] = r == 1 ? 10 : (r == 2 ? -9 : 0);
    }
    auto hval = [&](int x, int y) -> int { return h[x^y]; };

    // g[p][V] = sum_{y in V} h(p-y).
    std::vector<int16_t> g((size_t)N << N);
    for (int p=0; p<N; ++p) {
        int16_t* gp = &g[(size_t)p << N];
        gp[0] = 0;
        for (int m=1; m<=full; ++m) {
            int bit = __builtin_ctz((unsigned)m);
            gp[m] = gp[m & (m-1)] + hval(p, bit);
        }
    }
    auto gs = [&](int p, int m) -> int { return g[((size_t)p<<N)|m]; };

    // Ternary index of a disjoint pair (U,V): digit 1 means U, digit 2 means V.
    std::vector<u32> tv(1<<N, 0);
    std::vector<u32> p3(N, 1);
    for (int i=1; i<N; ++i) p3[i] = 3*p3[i-1];
    for (int m=1; m<=full; ++m) {
        int bit = __builtin_ctz((unsigned)m);
        tv[m] = tv[m & (m-1)] + p3[bit];
    }

    // H(U,V) = sum_{x in U,y in V} h(x-y), for all disjoint U,V.
    // A depth-first ternary enumeration computes every entry from its parent.
    std::vector<int16_t> H(tern_size);
    struct Rec {
        int N;
        const std::vector<u32>& p3;
        std::vector<int16_t>& H;
        std::function<int(int,int)> gs;
        void visit(int p, int U, int V, int val, int idx) {
            H[idx] = (int16_t)val;
            if (p == N) return;
            int bit = 1<<p;
            visit(p+1, U, V, val, idx);                     // neither
            visit(p+1, U|bit, V, val+gs(p,V), idx+p3[p]);  // U
            visit(p+1, U, V|bit, val+gs(p,U), idx+2*p3[p]); // V
        }
    };
    Rec rec{N, p3, H, gs};
    rec.visit(0,0,0,0,0);
    auto hv = [&](int U, int V) -> int { return H[tv[U]+2*tv[V]]; };

    // Optional independent check of every H entry using the Walsh-Fourier identity
    // H(U,V) = (1/16) sum_M lambda_M alpha_M(U) alpha_M(V).
    if (argc > 3 && std::string(argv[3]) == "fourier") {
        i64 lambda[16] = {};
        for (int M=0; M<16; ++M) for (int x=0; x<16; ++x) {
            int chi = (__builtin_parity((unsigned)(M&x)) ? -1 : 1);
            lambda[M] += chi*h[x];
        }
        std::vector<int16_t> alpha((size_t)16 << N);
        for (int M=0; M<16; ++M) {
            int16_t* am = &alpha[(size_t)M << N];
            am[0] = 0;
            for (int U=1; U<=full; ++U) {
                int x = __builtin_ctz((unsigned)U);
                am[U] = am[U&(U-1)] + (__builtin_parity((unsigned)(M&x)) ? -1 : 1);
            }
        }
        u64 checked = 0, mismatches = 0, nondivisible = 0;
        for (int U=0; U<=full; ++U) {
            int available = full^U;
            for (int V=available;; V=(V-1)&available) {
                i64 numerator = 0;
                for (int M=0; M<16; ++M)
                    numerator += lambda[M]*alpha[((size_t)M<<N)|U]*alpha[((size_t)M<<N)|V];
                if (numerator%16) ++nondivisible;
                if (numerator/16 != hv(U,V)) ++mismatches;
                ++checked;
                if (V==0) break;
            }
        }
        std::cout << "fourier_checked=" << checked << " fourier_mismatches=" << mismatches
                  << " fourier_nondivisible=" << nondivisible << " lambda=";
        for (int M=0; M<16; ++M) std::cout << lambda[M] << (M==15?'\n':',');
        if (mismatches || nondivisible) return 3;
    }

    std::vector<int16_t> phi(1<<N);
    int max_abs_entry = 0;
    for (int U=0; U<=full; ++U) {
        phi[U] = hv(U, full^U);
        max_abs_entry = std::max(max_abs_entry, std::abs((int)phi[U]));
    }
    std::cout << "precomputed " << tern_size << " disjoint-pair H values; max |Phi| = "
              << max_abs_entry << '\n';

    std::unordered_set<u64> merged;
    std::mutex mmtx;
    Stats total_stats;
    double start =
#ifdef _OPENMP
        omp_get_wtime();
#else
        0;
#endif

    #pragma omp parallel
    {
        Stats s;
        s.all_grams = &merged; s.mtx = &mmtx;
        #pragma omp for schedule(static)
        for (int C=0; C<C_bound; ++C) {
            int notC = full ^ C;
            i64 f = phi[C];
            for (int B=C;; B=(B-1)&C) {
                int notB = full ^ B;
                i64 d = phi[B];
                i64 e = hv(B,notC);
                i64 ec = e;
                for (int A=B;; A=(A-1)&B) {
                    i64 a = phi[A];
                    i64 b = hv(A,notB);
                    i64 cc = hv(A,notC);
                    ++s.chains;
                    if (a<0 || d<0 || f<0) ++s.diagonal_failures;
                    if (b>=0 && ec>=0 && cc>=0) ++s.nonnegative_offdiagonal;
                    // Exact copositivity of every 2x2 principal submatrix.
                    if ((b<0 && b*b>a*d) || (cc<0 && cc*cc>a*f) ||
                        (ec<0 && ec*ec>d*f)) ++s.edge_failures;
                    i64 det = det3(a,b,cc,d,ec,f);
                    if (det==0) {
                        ++s.det_zero;
                        // dangerous sub-case: det == 0 AND adj(G)1 == 0 (then the lambda = det/sv
                        // argument says nothing). Count it and show the first few.
                        i64 u1 = d*f-ec*ec + cc*ec-b*f + b*ec-cc*d;
                        i64 u2 = cc*ec-b*f + a*f-cc*cc + b*cc-a*ec;
                        i64 u3 = b*ec-cc*d + b*cc-a*ec + a*d-b*b;
                        if (u1==0 && u2==0 && u3==0) {
                            ++s.det0_v0;
                            i64 adj00 = d*f-ec*ec, adj01 = cc*ec-b*f, adj02 = b*ec-cc*d;
                            i64 adj11 = a*f-cc*cc, adj12 = b*cc-a*ec, adj22 = a*d-b*b;
                            bool rank1 = (adj00==0 && adj01==0 && adj02==0 && adj11==0 && adj12==0 && adj22==0);
                            if (!rank1) {
                                // pack the six Gram entries (each in [-336,336]) into one key
                                u64 key = 0;
                                i64 vv[6] = {a,b,cc,d,ec,f};
                                for (int t2=0;t2<6;t2++) key = key*1024ull + (u64)(vv[t2]+512);
                                s.grams.insert(key);
                            }
                        }
                    }
                    {
                        if (det<0) ++s.negative_determinants;
                        // PATCH: the stationary test is run for EVERY matrix, not only det<0.
                        i64 v1 = d*f-ec*ec + cc*ec-b*f + b*ec-cc*d;
                        i64 v2 = cc*ec-b*f + a*f-cc*cc + b*cc-a*ec;
                        i64 v3 = b*ec-cc*d + b*cc-a*ec + a*d-b*b;
                        i64 sv = v1+v2+v3;
                        if (det!=0 && sv != 0 && v1*sv>0 && v2*sv>0 && v3*sv>0) {
                            ++s.positive_stationary;
                            // w=v/sv, sum(w)=1, Q(w)=det/sv exactly.
                            if (det*sv<0) {
                                if (det>0) ++s.counterexamples_det_pos;
                                ++s.counterexamples;
                                #pragma omp critical
                                {
                                    std::cout << "COUNTEREXAMPLE A B C = " << A << ' ' << B << ' ' << C
                                              << " G = [[" << a << ',' << b << ',' << cc << "],["
                                              << b << ',' << d << ',' << ec << "],[" << cc << ',' << ec << ',' << f
                                              << "]] v = " << v1 << ',' << v2 << ',' << v3
                                              << " det = " << det << " sumv = " << sv << '\n';
                                }
                            }
                        }
                    }
                    if (A==0) break;
                }
                if (B==0) break;
            }
        }
        #pragma omp critical
        {
            total_stats.chains += s.chains;
            total_stats.nonnegative_offdiagonal += s.nonnegative_offdiagonal;
            total_stats.edge_failures += s.edge_failures;
            total_stats.negative_determinants += s.negative_determinants;
            total_stats.positive_stationary += s.positive_stationary;
            total_stats.counterexamples += s.counterexamples;
            total_stats.diagonal_failures += s.diagonal_failures;
            total_stats.det_zero += s.det_zero;
            total_stats.det0_v0 += s.det0_v0;
            { std::lock_guard<std::mutex> lk(mmtx); for (u64 k : s.grams) merged.insert(k); }
            total_stats.counterexamples_det_pos += s.counterexamples_det_pos;
        }
    }
    double finish =
#ifdef _OPENMP
        omp_get_wtime();
#else
        0;
#endif
    std::cout << std::boolalpha;
    std::cout << "N=" << N << " C_bound=" << C_bound << '\n';
    std::cout << "chains=" << total_stats.chains << '\n';
    std::cout << "nonnegative_offdiagonal=" << total_stats.nonnegative_offdiagonal << '\n';
    std::cout << "diagonal_failures=" << total_stats.diagonal_failures << '\n';
    std::cout << "edge_failures=" << total_stats.edge_failures << '\n';
    std::cout << "negative_determinants=" << total_stats.negative_determinants << '\n';
    std::cout << "positive_stationary_among_det_negative=" << total_stats.positive_stationary << '\n';
    std::cout << "counterexamples=" << total_stats.counterexamples << '\n';
    std::cout << "counterexamples_with_det_positive=" << total_stats.counterexamples_det_pos << '\n';
    std::cout << "det_zero=" << total_stats.det_zero << '\n';
    std::cout << "det_zero_and_adjG1_zero=" << total_stats.det0_v0 << '\n';
    std::cout << "distinct rank>=2 singular Grams (det=0, adjG1=0): " << merged.size() << '\n';
    {
        FILE *fp = std::fopen("singular_grams.txt","w");
        for (u64 k : merged) {
            i64 w6[6]; u64 t2=k;
            for (int i2=5;i2>=0;i2--) { w6[i2]=(i64)(t2%1024ull)-512; t2/=1024ull; }
            std::fprintf(fp,"%lld %lld %lld %lld %lld %lld\n",(long long)w6[0],(long long)w6[1],(long long)w6[2],(long long)w6[3],(long long)w6[4],(long long)w6[5]);
        }
        std::fclose(fp);
    }
    std::cout << "elapsed_seconds=" << std::fixed << std::setprecision(3) << finish-start << '\n';
    if (N==16 && C_bound==65536) {
        u64 expected = 1ULL<<32;
        std::cout << "complete=" << (total_stats.chains==expected) << " expected=4294967296\n";
    }
    return (total_stats.counterexamples || total_stats.edge_failures || total_stats.diagonal_failures) ? 1 : 0;
}

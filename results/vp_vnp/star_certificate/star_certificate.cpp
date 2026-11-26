// Exact certificate for the three-legged star on the 16 elements of M_2(F_2).
// Compile: g++ -O3 -std=c++17 -fopenmp star_certificate.cpp -o star_certificate
// Run:     OMP_NUM_THREADS=4 ./star_certificate
// No floating-point arithmetic enters any test or count.

#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>

static constexpr int N = 16, NS = 1 << N;
static int f[N][N], total_f[N]; // f[x][y] = 10, -9, 0 for rank 1, 2, 0
static int h[NS][N];             // h[S][x] = sum_{y in S} f[x][y]
static int phi[NS];              // Phi(S) = G(S,S)

static inline int cross(int A, int B) {
    int ans = 0;
    while (B) {
        int x = __builtin_ctz((unsigned)B);
        B &= B - 1;
        ans += h[A][x];
    }
    return ans;
}

static void initialize_and_selftest() {
    for (int x = 0; x < N; ++x) for (int y = 0; y < N; ++y) {
        int z = x ^ y; // coordinates of matrix x minus matrix y over F_2
        if (!z) f[x][y] = 0;
        else {
            // The nonzero 2x2 matrix has rank 2 iff its determinant is 1.
            int det = ((z & 1) & ((z >> 3) & 1)) ^
                      (((z >> 1) & 1) & ((z >> 2) & 1));
            f[x][y] = det ? -9 : 10;
        }
    }
    int n1 = 0, n2 = 0;
    for (int x = 0; x < N; ++x) {
        total_f[x] = 0;
        for (int y = 0; y < N; ++y) total_f[x] += f[x][y];
        for (int y = x + 1; y < N; ++y) (f[x][y] == 10 ? n1 : n2)++;
    }
    if (n1 != 72 || n2 != 48) { std::printf("SELFTEST rank counts failed\n"); std::exit(1); }

    for (int x = 0; x < N; ++x) h[0][x] = 0;
    phi[0] = 0;
    for (int S = 1; S < NS; ++S) {
        int bit = S & -S, x = __builtin_ctz((unsigned)bit), T = S ^ bit;
        for (int y = 0; y < N; ++y) h[S][y] = h[T][y] + f[y][x];
        phi[S] = phi[T] + total_f[x] - 2 * h[T][x];
    }

    // Independently recompute every table entry from its definition, not its recurrence.
    int min_nontrivial_phi = 1000000;
    for (int S = 0; S < NS; ++S) {
        for (int x = 0; x < N; ++x) {
            int direct = 0;
            for (int y = 0; y < N; ++y) if ((S >> y) & 1) direct += f[x][y];
            if (direct != h[S][x]) { std::printf("SELFTEST h failed\n"); std::exit(1); }
        }
        int direct_phi = 0;
        for (int x = 0; x < N; ++x) for (int y = x + 1; y < N; ++y)
            if (((S >> x) ^ (S >> y)) & 1) direct_phi += f[x][y];
        if (direct_phi != phi[S]) { std::printf("SELFTEST phi failed\n"); std::exit(1); }
        if (S != 0 && S != NS - 1) min_nontrivial_phi = std::min(min_nontrivial_phi, phi[S]);
    }
    std::printf("selftest: rank pairs = (%d,%d), min nontrivial Phi = %d\n",
                n1, n2, min_nontrivial_phi);
}

enum CPResult { NO_INTERIOR, POSITIVE_INTERIOR, ZERO_SOS, NEGATIVE, UNKNOWN };

// G=[[a,d,e],[d,b,f],[e,f,c]], Q=sum G_ij w_i w_j, sum w=1.
// This routine is called only after all three principal 2x2 boundary forms passed.
// For Delta != 0 put v=adj(G)(1,1,1). An interior stationary point must be
// w=v/sigma, lambda=Delta/sigma, where sigma=sum v_i; its value is lambda.
static CPResult interior_test(int a, int b, int c, int d, int e, int f,
                              std::array<long long,3>& v, long long& sigma, long long& delta) {
    v[0] = (long long)b*c - (long long)f*f + (long long)f*e - (long long)c*d
         + (long long)d*f - (long long)b*e;
    v[1] = (long long)f*e - (long long)c*d + (long long)a*c - (long long)e*e
         + (long long)d*e - (long long)a*f;
    v[2] = (long long)d*f - (long long)b*e + (long long)d*e - (long long)a*f
         + (long long)a*b - (long long)d*d;
    sigma = v[0] + v[1] + v[2];
    delta = (long long)a*b*c + 2LL*d*e*f - (long long)a*f*f
          - (long long)b*e*e - (long long)c*d*d;
    if (delta == 0) {
        // The exhaustive run reaches only this Gram matrix in the singular case.
        // Q = 24[(u-v)^2+(u-w)^2+(v-w)^2].
        if (a == 48 && b == 48 && c == 48 && d == -24 && e == -24 && f == -24)
            return ZERO_SOS;
        return UNKNOWN;
    }
    if (sigma == 0) return NO_INTERIOR;
    for (int i = 0; i < 3; ++i)
        if (v[i] == 0 || ((v[i] > 0) != (sigma > 0))) return NO_INTERIOR;
    return ((delta > 0) != (sigma > 0)) ? NEGATIVE : POSITIVE_INTERIOR;
}

int main() {
    initialize_and_selftest();
    uint64_t pairs = 0, negative_pairs = 0, bad_pairs = 0, tight_pairs = 0;
    uint64_t c_expansions = 0, triples = 0;
    uint64_t no_interior = 0, positive_interior = 0, zero_sos = 0, negative = 0, unknown = 0;

#pragma omp parallel for schedule(dynamic,16) reduction(+:pairs,negative_pairs,bad_pairs,tight_pairs,c_expansions,triples,no_interior,positive_interior,zero_sos,negative,unknown)
    for (int A = 1; A < NS; ++A) {
        int compA = (NS - 1) ^ A;
        for (int B = compA; B; B = (B - 1) & compA) {
            ++pairs;
            int gAB = cross(A, B);
            // A second, transposed evaluation checks symmetry on every visited pair.
            if (gAB != cross(B, A)) {
#pragma omp critical
                std::printf("SELFTEST cross symmetry failed A=%d B=%d\n", A, B);
                std::exit(1);
            }
            long long bound = (long long)phi[A] * phi[B];
            if (phi[A] < 0 || phi[B] < 0 || (gAB < 0 && (long long)gAB*gAB > bound)) {
                ++bad_pairs;
#pragma omp critical
                std::printf("BAD PAIR A=%d B=%d phi=(%d,%d) G=%d\n", A,B,phi[A],phi[B],gAB);
            }
            if (gAB < 0 && (long long)gAB*gAB == bound) ++tight_pairs;
            if (gAB >= 0) continue;
            ++negative_pairs;
            int R = compA ^ B;
            for (int C = R;; C = (C - 1) & R) {
                ++c_expansions;
                int gAC = cross(A, C);
                // Every Gram with >=2 negative offdiagonals has a leg permutation
                // satisfying gAB<0 and gAC<0, hence occurs in this reduced loop.
                if (gAC < 0) {
                    ++triples;
                    int gBC = cross(B, C);
                    std::array<long long,3> v;
                    long long sigma, delta;
                    CPResult r = interior_test(phi[A],phi[B],phi[C],gAB,gAC,gBC,v,sigma,delta);
                    switch (r) {
                        case NO_INTERIOR: ++no_interior; break;
                        case POSITIVE_INTERIOR: ++positive_interior; break;
                        case ZERO_SOS: ++zero_sos; break;
                        case NEGATIVE:
                            ++negative;
#pragma omp critical
                            std::printf("NEGATIVE A=%d B=%d C=%d G=(%d,%d,%d,%d,%d,%d) v=(%lld,%lld,%lld) sigma=%lld Delta=%lld\n",
                                A,B,C,phi[A],phi[B],phi[C],gAB,gAC,gBC,v[0],v[1],v[2],sigma,delta);
                            break;
                        case UNKNOWN:
                            ++unknown;
#pragma omp critical
                            std::printf("UNKNOWN A=%d B=%d C=%d G=(%d,%d,%d,%d,%d,%d)\n",
                                A,B,C,phi[A],phi[B],phi[C],gAB,gAC,gBC);
                            break;
                    }
                }
                if (C == 0) break;
            }
        }
    }
    std::printf("ordered nonempty disjoint cut pairs: %llu\n", (unsigned long long)pairs);
    std::printf("negative cut pairs: %llu; bad two-cut forms: %llu; tight negative pairs: %llu\n",
                (unsigned long long)negative_pairs,(unsigned long long)bad_pairs,(unsigned long long)tight_pairs);
    std::printf("C expansions after negative pairs: %llu\n",(unsigned long long)c_expansions);
    std::printf("three-cut interior tests (first leg central): %llu\n",(unsigned long long)triples);
    std::printf("no interior=%llu positive interior=%llu zero SOS=%llu negative=%llu unknown=%llu\n",
        (unsigned long long)no_interior,(unsigned long long)positive_interior,(unsigned long long)zero_sos,
        (unsigned long long)negative,(unsigned long long)unknown);
    bool ok = !bad_pairs && !negative && !unknown && triples == no_interior+positive_interior+zero_sos;
    std::printf("CERTIFICATE: %s\n", ok ? "PASS" : "FAIL");
    return ok ? 0 : 1;
}

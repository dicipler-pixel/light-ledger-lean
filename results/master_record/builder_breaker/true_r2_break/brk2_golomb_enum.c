// SCRIPT: BRK2_GOLOMB_ENUM
// Exhaustive search for a packed-end counterexample to Conjecture 2 (repaired) at small sizes.
// Enumerates EVERY Golomb ruler with k marks and length <= Lmax (Lmax = largest length with c >= 0.5), one of each
// mirror pair, and for each computes theta(u) = (EDGE(u) + LAG(u))/u at u in {round(N^(3/4)/2), round(N^(3/4)),
// round(sqrt(kN)), round(2N^(3/4))}, N = length + 1. Reports the minimum of theta over u per ruler, the population floor,
// a histogram, and the 5 rulers with the smallest theta.
// EDGE(u) = (T/u^2) * sum_{j=0}^{u-2} [(C(j)-abar)^2 + (C'(j)-abar)^2], T = N+u-1, abar = k u / T, C(j) = #marks in [0,j],
// C'(j) = #marks in [L-j, L];  LAG(u) = (2T/u^2) * sum_{d<u, d unused} (u-d).
// Usage: ./enum k Lmax
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int K, LMAX; static int m[64]; static unsigned char used[1024];
static long long count = 0; static double floor_th = 1e9; static int hist[40];
static int G[30] = {0,0,1,3,6,11,17,25,34,44,55,72,85,106,127,151,177,199,216,246,283,333,356,372,425,480,492,553,585};
typedef struct { double th; int u; int marks[64]; double c; } Best;
static Best best[5]; static int nbest = 0; static double floor_u[4] = {1e9,1e9,1e9,1e9};
static double theta_u(int u) {
  int L = m[K-1], N = L + 1; double T = N + u - 1, ab = K * (double)u / T, e = 0;
  int i = 0, ip = K - 1;
  for (int j = 0; j <= u - 2; j++) {
    while (i < K && m[i] <= j) i++;           // C(j) = i
    while (ip >= 0 && m[ip] >= L - j) ip--;   // C'(j) = K-1-ip
    double c1 = i - ab, c2 = (K - 1 - ip) - ab; e += c1 * c1 + c2 * c2;
  }
  double lag = 0; for (int d = 1; d < u; d++) if (!used[d]) lag += (u - d);
  return (T / ((double)u * u) * e + 2 * T / ((double)u * u) * lag) / u;
}
static void record(void) {
  int L = m[K-1]; if (m[1] - m[0] > L - m[K-2]) return;  // one of each mirror pair (ties kept)
  int N = L + 1; double n34 = pow(N, 0.75);
  int us[4] = {(int)lround(n34 / 2), (int)lround(n34), (int)lround(sqrt((double)K * N)), (int)lround(2 * n34)};
  double th = 1e9; int ubest = 0;
  for (int q = 0; q < 4; q++) { int u = us[q]; if (u < 2) u = 2; if (u > N - 2) u = N - 2; double t = theta_u(u); if (t < th) { th = t; ubest = u; } }
  count++; int h = (int)(th / 0.05); if (h > 39) h = 39; hist[h]++;
  if (th < floor_th) floor_th = th;
  for (int q = 0; q < 4; q++) { int u = us[q]; if (u < 2) u = 2; if (u > N - 2) u = N - 2; double t = theta_u(u); if (t < floor_u[q]) floor_u[q] = t; }
  // keep 5 smallest
  int pos;
  if (nbest < 5) pos = nbest++; else { if (th >= best[4].th) return; pos = 4; }
  best[pos].th = th; best[pos].u = ubest; best[pos].c = (K - sqrt(N)) / pow(N, 0.25); memcpy(best[pos].marks, m, sizeof(int) * K);
  for (int a = pos; a > 0 && best[a].th < best[a-1].th; a--) { Best tmp = best[a]; best[a] = best[a-1]; best[a-1] = tmp; }
}
static void dfs(int idx) {
  if (idx == K) { record(); return; }
  int rem = K - idx;  // marks still to place, including this one
  for (int p = m[idx-1] + 1; p + G[rem] <= LMAX; p++) {
    int ok = 1; for (int j = 0; j < idx; j++) if (used[p - m[j]]) { ok = 0; break; }
    if (!ok) continue;
    // new differences must also be distinct among themselves: automatic, since p - m[j] are distinct for distinct j
    for (int j = 0; j < idx; j++) used[p - m[j]] = 1;
    m[idx] = p; dfs(idx + 1);
    for (int j = 0; j < idx; j++) used[p - m[j]] = 0;
  }
}
int main(int argc, char **argv) {
  K = atoi(argv[1]); LMAX = atoi(argv[2]); m[0] = 0; memset(used, 0, sizeof used);
  dfs(1);
  printf("k=%d Lmax=%d rulers(one per mirror pair)=%lld floor_theta=%.4f\n", K, LMAX, count, floor_th);
  printf("floor per window length: N^(3/4)/2: %.4f  N^(3/4): %.4f  sqrt(kN): %.4f  2N^(3/4): %.4f\n", floor_u[0], floor_u[1], floor_u[2], floor_u[3]);
  printf("histogram of min-over-u theta (bins of 0.05):"); for (int h = 0; h < 40; h++) if (hist[h]) printf(" [%.2f,%.2f):%d", h*0.05, (h+1)*0.05, hist[h]); printf("\n");
  for (int b = 0; b < nbest; b++) { printf("  theta=%.4f u=%d c=%.3f marks:", best[b].th, best[b].u, best[b].c); for (int i = 0; i < K; i++) printf(" %d", best[b].marks[i]); printf("\n"); }
  return 0;
}

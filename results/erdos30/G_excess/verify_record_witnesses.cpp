// Independent second checker for results/record_witnesses.txt.
// Integer arithmetic and direct bit-array membership only; no floating point.
#include <cstdint>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

int main(int argc, char **argv) {
    if (argc != 2) {
        std::cerr << "usage: verify_record_witnesses results/record_witnesses.txt\n";
        return 2;
    }
    std::ifstream in(argv[1]);
    if (!in) return 2;
    std::string line;
    int total = 0;
    while (std::getline(in, line)) {
        if (line.empty()) continue;
        for (char &c : line) if (c == ':') c = ' ';
        std::istringstream ss(line);
        int k, L;
        ss >> k >> L;
        std::vector<int> a(k);
        for (int &x : a) if (!(ss >> x)) return 3;
        if (!ss || ss.peek() != std::char_traits<char>::eof()) {
            ss >> std::ws;
            if (!ss.eof()) return 3;
        }
        if (k < 1 || L < 0 || a.front() != 0 || a.back() != L) return 4;
        std::vector<uint8_t> difference(L + 1, 0), sum(2*L + 1, 0);
        int64_t nd = 0, ns = 0;
        for (int i = 0; i < k; ++i) {
            if (i && a[i-1] >= a[i]) return 5;
            for (int j = 0; j < i; ++j) {
                int d = a[i] - a[j];
                if (d <= 0 || difference[d]++) return 6;
                ++nd;
            }
            for (int j = 0; j <= i; ++j) {
                int s = a[i] + a[j];
                if (sum[s]++) return 7;
                ++ns;
            }
        }
        if (nd != int64_t(k)*(k-1)/2 || ns != int64_t(k)*(k+1)/2) return 8;
        std::cout << "k=" << k << " L=" << L << " differences=" << nd
                  << " sums=" << ns << " PASS\n";
        ++total;
    }
    if (total != 168) {
        std::cerr << "expected 168 record-envelope rulers, got " << total << "\n";
        return 9;
    }
    std::cout << "ALL 168 RECORD-ENVELOPE RULERS PASS (independent C++ checker)\n";
}

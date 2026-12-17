// Independent replay of the compact table produced by cover.py.
// Reads positive entries as requests to check primality. Uses no supplied
// modular bases, Python shifts, assumed prime lists or floating point tests.
// C++17. All integers naming candidate primes are below 2^48.
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>

using U = std::uint64_t;
using Bytes = std::vector<unsigned char>;
constexpr int W = 262144, C = 8192;

void require(bool test, const char *reason) {
    if (!test) throw std::runtime_error(reason);
}

int next(std::istream& f) {
    int b = f.get();
    require(b >= 0 && b <= 255, "incomplete file");
    return b;
}

Bytes odd_primes() {
    Bytes p(1U << 26, 1); // index j stands for 2j+1
    p[0] = 0;
    for (U d = 3; d*d < 2*p.size(); d += 2)
        if (p[d/2])
            for (U j = d*d/2; j < p.size(); j += d) p[j] = 0;
    return p;
}

Bytes step_primes(unsigned e, U n, const Bytes& primes) {
    const U h = U(1) << e;
    Bytes p(n, 1);
    p[0] = 0;
    for (U d = 3; d*d <= 1+h*(n-1); d += 2) {
        if (!primes.at(d/2)) continue;
        U i = d-1;
        for (unsigned j = 0; j < e; ++j) i = (i + ((i & 1) ? d : 0))/2;
        require((1+h*i)%d == 0 && i < d, "division by two");
        if (1+h*i == d) i += d;
        for (; i < n; i += d) p[i] = 0;
    }
    return p;
}

U layer(std::istream& f, const Bytes& primes, unsigned e, int lower,
        int blocks, U reached) {
    const U h = U(1) << e;
    int lift = 0;
    for (U a = 1; a < h; a += 2) {
        int t = next(f);
        require(t < 128 && primes.at((a+h*t)/2), "bad odd representative");
        lift = std::max(t, lift);
    }
    const U end = U(blocks)*W;
    const auto good = step_primes(e, end, primes);
    std::vector<int> indices;
    for (int i = 0; i < W+C; ++i) if (next(f)) {
        require(good.at(i), "bad small prime");
        indices.push_back(i);
    }
    U count = 0;
    for (int b = 0; b < blocks; ++b) {
        Bytes hits(W, 0);
        for (;;) {
            int c = next(f);
            c += 256*next(f);
            int flag = next(f);
            if (!flag && !c) break;
            require(flag && c < C, "bad record");
            int anchor = b ? b*W-c : c;
            require(good.at(anchor), "bad anchor prime");
            for (int i : indices) {
                int j = i+anchor-b*W;
                if (0 <= j && j < W) hits[j] = 1;
            }
            ++count;
        }
        for (int j = b ? 0 : lower; j < W; ++j)
            require(hits[j], "uncovered sum");
    }
    U lo = 3+h*(lower+lift), hi = 1+h*end;
    require(lo <= reached+2 && lo <= hi, "gap between intervals");
    std::cout << "h " << h << " max lift " << lift << " table " << indices.size()
              << " anchors " << count << " interval " << lo << " " << hi << '\n';
    return std::max(reached, hi);
}

int main(int argc, char** argv) try {
    require(argc == 2, "usage: replay FILE");
    std::ifstream in(argv[1], std::ios::binary);
    require(in.good(), "cannot open file");
    const auto primes = odd_primes();
    U n = layer(in, primes, 1, 2, 5, 7);
    n = layer(in, primes, 10, 2048, 9, n);
    n = layer(in, primes, 20, 2048, 481, n);
    require(in.peek() < 0 && in.eof() && !in.bad(), "trailing bytes or read error");
    require(n >= 132000000000000ULL, "endpoint");
    std::cout << "Accepted through " << n << '\n';
    return 0;
} catch (const std::exception& x) {
    std::cerr << "Rejected: " << x.what() << '\n';
    return 1;
}

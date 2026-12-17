// TG-G25. Independent sparse coverage check. C++17 with unsigned __int128.
// Standalone, no inputs. Uses a separate sieve of each anchor window,
// checks all positive and negative tests against it, and marks individual
// index sums. Does not consume a producer's prime list or bit vectors.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using U = std::uint64_t;
using Wide = unsigned __int128;
using Flags = std::vector<unsigned char>;
constexpr int W = 1 << 21, C = 1 << 13, limit = 1 << 24;

static void need(bool valid, const char *s) {
    if (!valid) throw std::runtime_error(s);
}

// Ordinary naturals, not a table on arithmetic progressions.
static Flags prime_table() {
    Flags f(limit, 1);
    f[0] = f[1] = 0;
    for (int u = 2; u*u < limit; ++u)
        if (f[u])
            for (int v = u*u; v < limit; v += u) f[v] = 0;
    return f;
}

static U power(U a, U n, U p) {
    need(n < (U(1) << 48), "exponent bound");
    U v = 1;
    for (int j = 47; j >= 0; --j) {
        v = Wide(v)*v % p;
        if ((n >> j) & 1) v = Wide(v)*a % p;
    }
    return v;
}

// All primes among 1+h*i, 0<=i<W+C. For 1<=b<B the anchor block
// has indices b*W-c, 0<=c<C. These occur only in the largest row.
struct Verified {
    Flags small, anchor;
    Verified(U h, int B, const Flags& f)
        : small(W+C, 1), anchor(B*C, 1) {
        small[0] = 0;
        const U top = 1 + h*(W+C-1);
        const U last = 1 + h*(B-1)*W;
        need(std::max(top, last) < U(limit)*limit, "sieve range");
        need(B == 1 || 1 + h*(W-C+1) > limit, "anchor size");
        for (int d = 3; U(d)*d <= std::max(top, last); d += 2) {
            if (!f[d]) continue;
            // Verify the inverse before using it in either table.
            int r = int(power(h % d, d-2, d));
            need(0 < r && r < d && h*r % d == 1, "inverse");
            if (U(d)*d <= top) {
                for (int i = d-r; i < W+C; i += d)
                    if (1+h*i != U(d)) small[i] = 0;
            }
            if (U(d)*d <= last) {
                int step = W % d, c0 = r;
                for (int b = 1; b < B; ++b) {
                    c0 += step;
                    if (c0 >= d) c0 -= d;
                    for (int c = c0; c < C; c += d)
                        anchor[b*C+c] = 0;
                }
            }
        }
    }
};

// Replay the short tests only at offsets actually requested.
// Return 0 for rejection, 1 for success and -1 for a successful
// modular test followed by a nontrivial divisor.
static int test(U a, U h) {
    need(a > 31 && a % 2 == 1 && a < (U(1) << 48), "candidate range");
    for (U p : {3, 5, 7, 11, 13, 17, 19, 23, 29, 31})
        if (a % p == 0) return 0;
    for (U b : {2, 3, 5, 7, 11, 13, 17, 19}) {
        U v = power(b, (a-1)/2, a);
        if (v < 2) continue;
        if (v != a-1) return 0;
        for (U d = 1+h; d*d <= a; d += h) {
            need((d-1)/h <= 87, "trial count");
            if (a % d == 0) return -1;
        }
        return 1;
    }
    return 0;
}

static U row(const Flags& f, U reached, int h, int t, int B,
             int want_k, int want_shifts, int want_last, int want_probes) {
    int k = 0;
    for (int a = 1; a < h; a += 2) {
        int j = 0;
        while (j < 128 && !f.at(a+j*h)) ++j;
        need(j < 128, "lift");
        k = std::max(k,j);
    }
    Verified tab(h,B,f);
    std::vector<int> indices;
    for (int i = 0; i < W+C; ++i)
        if (tab.small[i]) indices.push_back(i);
    int probes = 0, shifts = 0, last = 0, skipped = 0, discarded = 0;
    for (int b = 0; b < B; ++b) {
        Flags missing(W, 1);
        int first = b ? 0 : t;
        std::fill(missing.begin(), missing.begin()+first, 0);
        int left = W-first;
        for (int c = 0; c < C && left; ++c) {
            ++probes;
            int j = b ? b*W-c : c;
            if (!b) {
                if (!tab.small[c]) continue;
            } else {
                int v = test(1 + U(h)*j, h);
                bool prime = tab.anchor[b*C+c];
                if (v != 1) {
                    if (prime) ++skipped;
                    if (v == -1) ++discarded;
                    continue;
                }
                need(prime, "positive witness failed segmented sieve");
            }
            ++shifts;
            last = std::max(last,c);
            // Construct x=i+j-bW by ordinary addition. Restrict to
            // 0<=x<W by two searches on the sorted vector of indices.
            int delta = j-b*W;
            auto start = std::lower_bound(indices.begin(),indices.end(),-delta);
            auto stop = std::lower_bound(indices.begin(),indices.end(),W-delta);
            for (auto it = start; it != stop; ++it) {
                int x = *it + delta;
                left -= missing[x];
                missing[x] = 0;
            }
        }
        need(left == 0 && std::find(missing.begin(),missing.end(),1)
             == missing.end(), "a position has no sum");
    }
    U lo = 3+U(h)*(t+k), hi = 1+U(h)*W*B;
    need(lo <= reached+2 && lo <= hi, "open gap");
    need(k == want_k && shifts == want_shifts && last == want_last &&
         probes == want_probes, "observed table differs");
    std::cout << h << " " << k << " " << B << " " << shifts << " " << last
              << " " << probes << " " << lo << " " << hi << '\n';
    std::cout << "small indices " << indices.size() << ", primes skipped "
              << skipped << ", divisor rejections " << discarded << std::endl;
    return std::max(reached,hi);
}

int main() try {
    const auto f = prime_table();
    auto n = row(f,7,2,2,1,1,132,375,376);
    n = row(f,n,1024,2048,1,20,181,1189,1190);
    n = row(f,n,131072,2048,481,75,122935,5869,1952668);
    need(n == 132216273240065ULL, "endpoint");
    std::cout << "Verified through " << n << '\n';
    return 0;
} catch (const std::exception& e) {
    std::cerr << "Rejected: " << e.what() << '\n';
    return 1;
}

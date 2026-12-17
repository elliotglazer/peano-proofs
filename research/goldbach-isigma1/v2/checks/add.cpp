// Direct check of Lemma 2.1.  No modular exponentiation or word shifts.
// C++17. All arithmetic on numbers tested for primality is exact below 2^39.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using U = std::uint64_t;
using Bits = std::vector<unsigned char>;
constexpr U W = 4194304;
struct Row { U h, first, lift, used, last; };
constexpr Row rows[] = {{2,2,1,132,375}, {1024,1024,20,207,1369},
                        {65536,1024,71,254,2286}};

static void check(bool t, const char* err) {
    if (!t) throw std::runtime_error(err);
}

// Ordinary Eratosthenes on integers through 2W. This also supplies
// every possible trial prime for numbers in the last progression.
static Bits ordinary() {
    Bits ok(2*W+1, 1);
    ok[0]=ok[1]=0;
    for (U d=2; d*d<=2*W; ++d)
        if (ok[d]) for (U j=d*d; j<=2*W; j+=d) ok[j]=0;
    return ok;
}

// Solve h i = -1 modulo p by repeated halving of -1.
// Throw out every term with that divisor except the divisor itself.
static Bits table(const Bits& prime, U h, bool fault) {
    Bits ok(W, 1);
    ok[0]=0;
    for (U p=3; p*p<=1+h*(W-1); p+=2) {
        if (!prime.at(p)) continue;
        U r=p-1;
        for (U step=h; step>1; step/=2)
            r=(r+(r%2 ? p : 0))/2;
        if (fault) ++r;
        check(r<p && (1+h*r)%p==0, "residue");
        if (1+h*r==p) r+=p;
        for (; r<W; r+=p) ok[r]=0;
    }
    return ok;
}

static U verify(const Bits& prime, Row row, U reached, const std::string& fault) {
    U h=row.h, K=0;
    for (U a=1; a<h; a+=2) {
        U j=0;
        while (j<128 && !prime.at(a+h*j)) ++j;
        check(j<128, "no lift");
        if (fault=="lift" && a==1) j=0;
        check(prime.at(a+h*j), "bad lift");
        K=std::max(K,j);
    }
    check(K==row.lift, "max lift");
    const auto ok=table(prime,h,fault=="residue");
    std::vector<U> idx;
    for (U i=0; i<W; ++i) if (ok[i]) idx.push_back(i);
    Bits hit(W,0);
    U count=0, remaining=W-row.first, last=0;
    for (U j:idx) {
        if (j>row.last) break;
        ++count;
        last=j;
        for (U i:idx) {
            U u=i+j;
            if (u>=W) break;
            if (u<row.first || hit[u] || (fault=="sum" && u==row.first)) continue;
            hit[u]=1;
            --remaining;
        }
        if (!remaining) break;
    }
    for (U u=row.first; u<W; ++u) check(hit[u], "missing sum");
    check(!remaining && count==row.used && last==row.last, "shift statistics");
    const U lo=h*(row.first+K)+3, hi=1+h*W;
    if (fault=="join") reached=lo-4;
    check(lo<=reached+2 && (lo%2) && (hi%2), "interval gap");
    std::cout<<h<<" primes "<<idx.size()<<" lifts "<<h/2<<" max "<<K
             <<" sums "<<W-row.first<<" shifts "<<count<<" last "<<last
             <<" interval "<<lo<<" "<<hi<<"\n";
    return hi;
}

int main(int argc, char** argv) try {
    const auto small=ordinary();
    const std::string fault=argc>1 ? argv[1] : "";
    check(argc<=2 && (fault.empty() || fault=="join" || fault=="lift" ||
          fault=="residue" || fault=="sum" || fault=="end"), "unknown test");
    U reached=7;
    check(small[2] && small[3] && 2+2+3==7, "seven");
    for (auto r:rows) reached=verify(small,r,reached,fault);
    if (fault=="end") reached-=2;
    check(reached==274877906945ULL, "endpoint");
    std::cout<<"All odd targets from 7 through "<<reached<<"\n";
    return 0;
} catch (const std::exception& e) {
    std::cerr<<"rejected: "<<e.what()<<"\n";
    return 1;
}

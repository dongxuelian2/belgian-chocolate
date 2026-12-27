// Integer arithmetic for the inner loop of L-INTEGER-BOX.
// Each acceptance test is independent of the floating reciprocal estimate.
#pragma once
#include <cstdint>
#include <climits>
#include <limits>

namespace fixed {
using U = __uint128_t;
using I = __int128_t;
using W = uint64_t;
static_assert(CHAR_BIT == 8 && sizeof(unsigned long long) == 8);
static_assert((I(-3) >> 1) == -2 && I(U(-1)) == -1);
static_assert(std::numeric_limits<double>::is_iec559);

constexpr U one(unsigned power) { return U(1) << power; }
constexpr int X = 122, F = 85;
constexpr I scale = I(one(X)), unit = I(one(F));

// High 128 bits of a 256-bit product, including the carry from the low half.
inline U upper(U a, U b) {
    U x = W(a), y = W(b);
    W p = a >> 64, q = b >> 64;
    U lo = (x*y) >> 64;
    U m = x*q + lo;
    U n = y*p + W(m);
    return U(p)*q + (m >> 64) + (n >> 64);
}

// Two's-complement corrections give the floor also for negative products.
inline I signed_upper(I a, I b) {
    U h = upper(U(a), U(b));
    if (a < 0) h -= U(b);
    if (b < 0) h -= U(a);
    return I(h);
}

inline I positive_upper(I a, U b) {
    return I(upper(U(a), b) - (a < 0 ? b : 0));
}

// Every input is a positive gap greater than 2^(122-35).
inline int leading(U a) { return __builtin_clzll(W(a >> 64)); }

// The normalized mantissa lies in [1/2,1), in units 2^-128.
struct Product {
    U a = one(127);
    int e = 1;
    void multiply(U b, int exp) {
        a = upper(a, b);
        bool low = (a >> 127) == 0;
        a <<= low;
        e += exp - low;
    }
    void power(U b, int exp, int n) {
        for (;;) {
            if (n & 1) multiply(b, exp);
            n >>= 1;
            if (!n) return;
            b = upper(b, b);
            bool low = (b >> 127) == 0;
            b <<= low;
            exp = 2*exp - low;
        }
    }
};

struct Inverse {
    U w;
    int shift;
    bool init(U gap, int s) {
        shift = s;
        U d = gap << s;
        // One Newton update for 2^253/d, followed by an integer check.
        double r = 0x1p125 / double(W(d >> 64));
        U start = U(W(r)) << 64;
        U prod = upper(d, start);
        w = upper(start, one(126) - prod) << 3;
        U check = upper(d, w);
        return w < one(127) && check > one(125)-one(26) && check < one(125)+one(26);
    }
    // Differences use 122 input and 85 output bits after the binary point.
    // Determinants use 116 input and 79 output bits.
    I apply(I a) const { return positive_upper(a, w) >> (125-F-shift); }
};
} // namespace fixed

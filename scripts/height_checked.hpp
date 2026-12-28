// Integer inner loop and Arb output. See L-INTEGER-BOX for all the error bounds.
// Included after the scalar checks in height_boxes.cpp.
#pragma once
#include "height_arithmetic.hpp"
namespace checked {
using namespace fixed;
using std::vector;
constexpr int B = F - 6;
constexpr I bu = I(one(B));
struct Point {
    I x, u, v, ju = 0, jv = 0, ba = 0, bb = 0, last = 0, adj = 0, step = 0;
    int a, b;
    fixed::Product pos, neg;
};
inline I mag(I x) {
    return x < 0 ? -x : x;
}
inline void unsigned_value(arb_ptr a, U k, int shift) {
    arb_set_ui(a, W(k >> 64));
    arb_mul_2exp_si(a, a, 64);
    arb_add_ui(a, a, W(k), prec);
    arb_mul_2exp_si(a, a, shift);
}
inline void set(arb_ptr a, I k, int bits) {
    unsigned_value(a, U(mag(k)), -bits);
    if (k < 0) arb_neg(a, a);
}
inline void integer_sum(arb_ptr dest, I k, int bits, int err) {
    set(dest, k, bits);
    arb_add_error_2exp_si(dest, err);
}
int verify_fast(int n, const int *c, const int *m, const Wide *xx, Wide tt, Wide logp,
                const Wide *uu, const Wide *vv, int64_t *out) {
    CHECK(n >= 3 && n <= 16384);
    Ball t, lp, tmp, h, six, eps, one, radius, tolerance;
    arb_one(one);
    arb_set_ui(six, 6);
    arb_mul_2exp_si(eps, one, -58);
    arb_mul_2exp_si(radius, one, -45);
    arb_div_ui(tolerance, radius, 4000 * n, prec);
    CHECK(center(t, tt) && center(lp, logp));
    arb_set_ui(tmp, 9);
    arb_add_error_2exp_si(tmp, -30);
    CHECK(arb_gt(t, tmp));
    arb_set_ui(tmp, 60);
    CHECK(arb_lt(t, tmp));
    int counts[3] = {}, parity[3] = {1, 1, -1};
    vector<Point> p(n);
    for (int i = 0; i < n; ++i) {
        int col = c[i];
        CHECK(col >= 0 && col < 3 && m[i] >= 1 && m[i] <= n);
        CHECK(parity[(col + 1) % 3] == -parity[(col + 2) % 3]);
        counts[col] += m[i];
        if (m[i] % 2) parity[col] *= -1;
        auto &z = p[i];
        z.a = sign_table[col][0];
        z.b = sign_table[col][1];
        CHECK(fabsq(xx[i]) <= 1 && fabsq(uu[i]) < 6 && fabsq(vv[i]) < 6);
        z.x = I(xx[i] * scale);
        z.u = I(uu[i] * scale);
        z.v = I(vv[i] * scale);
        CHECK(mag(z.x) <= scale && mag(z.u) < 6 * scale && mag(z.v) < 6 * scale);
        if (i == 0 || i == n - 1) {
            CHECK(z.x == (i == 0 ? scale : -scale) && z.u > scale);
        }
        if (i) {
            I gap = p[i - 1].x - z.x;
            CHECK(gap > I(fixed::one(X - 35)) && mag(p[i - 1].u - z.u) < gap * 3);
            z.step = 100 * (gap >> (X - B));
        }
    }
    CHECK(counts[0] == n - 1 && counts[1] == n - 2 && counts[2] == n);
    // Stream one triangle. Store the last entry in each column and the
    // neighbor of each diagonal, which is computed in the final loop.
    for (int i = 1; i < n; ++i) {
        auto &z = p[i];
        I prev = 0;
        for (int j = 0; j < i; ++j) {
            auto &y = p[j];
            U gap = y.x - z.x;
            int s = leading(gap);
            Inverse inv;
            CHECK(inv.init(gap, s));
            I det = signed_upper(y.u, z.v) - signed_upper(z.u, y.v);
            // One determinant quotient has error below two units at scale B.
            I r = inv.apply(det);
            CHECK(mag(r) + 2 < 6 * bu);
            if (j) CHECK(mag(r - prev) + 4 < y.step);
            if (j + 1 < i) {
                CHECK(mag(r - y.last) + 4 < z.step);
            } else {
                z.adj = r;
            }
            prev = y.last = r;
            z.ba += r * (y.a * m[j]);
            y.ba += r * (z.a * m[i]);
            z.bb += r * (y.b * m[j]);
            y.bb += r * (z.b * m[i]);
            int e = sign_table[c[i]][c[j]];
            if (!e) continue;
            U d = gap << s;
            int exp = 128 - X - s;
            (e > 0 ? z.pos : z.neg).power(d, exp, m[j]);
            (e > 0 ? y.neg : y.pos).power(d, exp, m[i]);
            I u = inv.apply(y.u - z.u), v = inv.apply(y.v - z.v);
            CHECK(mag(u) < 512 * unit && mag(v) < 512 * unit);
            z.ju += u * (e * m[j]);
            y.ju -= u * (e * m[i]);
            z.jv += v * (e * m[j]);
            y.jv -= v * (e * m[i]);
        }
    }
    Ball x, u, v, ju, jv, ba, bb, r, aux, pos, neg, ratio, residual;
    for (int i = 0; i < n; ++i) {
        const auto &z = p[i];
        set(x, z.x, X);
        set(u, z.u, X);
        set(v, z.v, X);
        // Absolute errors after weighting by a total multiplicity below 2^16.
        integer_sum(ju, z.ju, F, -68);
        integer_sum(jv, z.jv, F, -68);
        integer_sum(ba, z.ba, B, -62);
        integer_sum(bb, z.bb, B, -62);
        arb_mul(h, x, x, prec);
        arb_add(h, h, t, prec);
        arb_mul_si(tmp, x, 2 * z.b, prec);
        arb_div(tmp, tmp, h, prec);
        arb_addmul(ju, tmp, u, prec);
        arb_sub_si(ju, ju, z.a, prec);
        arb_addmul(jv, tmp, v, prec);
        arb_sub_si(jv, jv, z.b, prec);
        CHECK(small(ju, eps) && small(jv, eps));
        arb_sub(ba, ba, u, prec);
        arb_sub(bb, bb, v, prec);
        // aux encloses m_i R_ii, chosen by the generator with sign ±1.
        arb_mul_si(aux, z.a ? ba.z : bb.z, z.a ? -z.a : -z.b, prec);
        arb_addmul_si(ba, aux, z.a, prec);
        arb_addmul_si(bb, aux, z.b, prec);
        CHECK(small(ba, eps) && small(bb, eps));
        arb_div_ui(r, aux, m[i], prec);
        CHECK(small(r, six));
        for (int j : {i, i + 1})
            if (j > 0 && j < n) {
                integer_sum(tmp, p[j].adj, B, -78);
                arb_sub(tmp, r, tmp, prec);
                set(aux, p[j].step, B);
                CHECK(small(tmp, aux));
            }
        unsigned_value(pos, z.pos.a, z.pos.e - 128);
        unsigned_value(neg, z.neg.a, z.neg.e - 128);
        if (z.b > 0) arb_mul(pos, pos, h, prec);
        if (z.b < 0) arb_mul(neg, neg, h, prec);
        arb_div(ratio, pos, neg, prec);
        arb_log(tmp, ratio, prec);
        arb_add_error_2exp_si(tmp, -107);
        arb_addmul_si(tmp, lp, z.a, prec);
        CHECK(small(tmp, tolerance));
        arb_abs(aux, tmp);
        arb_addmul_ui(residual, aux, m[i], prec);
        if (i && i + 1 < n) arb_add_error(x, radius);
        put_bounds(out + 2 * i, x, position_unit);
    }
    if (height_unit > 10000000000000000L)
        arb_mul_2exp_si(radius, residual, 5);
    arb_mul(tmp, t, radius, prec);
    arb_add_error(t, tmp);
    arb_div_ui(t, t, 3, prec);
    arb_log(t, t, prec);
    arb_mul_2exp_si(t, t, -1);
    CHECK(arb_is_finite(t) && small(t, six));
    put_bounds(out + 2 * n, t, height_unit);
    return 0;
}
} // namespace checked

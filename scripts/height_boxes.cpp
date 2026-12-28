// Quadratic-time certificates for an ordered tree. See L-STRUCTURED-BOX
// and L-INTEGER-BOX. Either implementation checks every inequality.
#include <flint/arb.h>
#include <cstdint>
#include <vector>
constexpr int sign_table[3][3] = {{0,1,-1},{-1,0,1},{1,-1,0}};
#include "height_seed.hpp"
#include "height_mixed.hpp"

namespace {
using seed::Wide;
using std::vector;
constexpr long prec = 128;
constexpr long position_unit = 100000000000L;
#ifdef CHOCOLATE_TIGHT_HEIGHT
constexpr long height_unit = 1000000000000000000L;
#else
constexpr long height_unit = 10000000000000000L;
#endif
static_assert(sizeof(slong) >= 8);

struct Ball {
    arb_t z;
    Ball() { arb_init(z); }
    Ball(const Ball &) = delete;
    Ball &operator=(const Ball &) = delete;
    ~Ball() { arb_clear(z); }
    operator arb_ptr() { return z; }
};

// Pick an arbitrary dyadic center. Only the resulting balls are used below.
bool center(arb_ptr x, Wide a) {
    Ball b;
    arb_zero(x);
    for (int j = 0; j < 3; ++j) {
        double y = double(a);
        if (!std::isfinite(y)) return false;
        arb_set_d(b, y);
        arb_add(x, x, b, prec);
        a -= y;
    }
    return arb_is_exact(x) && arb_is_finite(x);
}

inline bool small(arb_srcptr a, arb_srcptr bound) {
    Ball x;
    arb_abs(x, a);
    return arb_lt(x, bound);
}

void put_bounds(int64_t *out, arb_srcptr x, long unit) {
    Ball v;
    arf_t t;
    arf_init(t);
    arb_mul_ui(v, x, unit, prec);
    arb_get_lbound_arf(t, v, prec);
    out[0] = arf_get_si(t, ARF_RND_FLOOR);
    arb_get_ubound_arf(t, v, prec);
    out[1] = arf_get_si(t, ARF_RND_CEIL);
    arf_clear(t);
}

inline void factor(arb_ptr prod, arb_srcptr x, int j) {
    if (j == 1) {
        arb_mul(prod, prod, x, prec);
    } else {
        Ball p;
        arb_pow_ui(p, x, j, prec);
        arb_mul(prod, prod, p, prec);
    }
}

#define CHECK(condition) do { if (!(condition)) return __LINE__; } while (false)

bool valid_counts(int n, const int *c, const int *m) {
    if (n < 3 || n > 16384) return false;
    int counts[3] = {};
    for (int i = 0; i < n; ++i) {
        if (c[i] < 0 || c[i] >= 3 || m[i] < 1 || m[i] > n) return false;
        counts[c[i]] += m[i];
    }
    return counts[0] == n-1 && counts[1] == n-2 && counts[2] == n;
}

int verify(int n, const int *c, const int *m, const Wide *xx, Wide tt, Wide logp,
           const Wide *uu, const Wide *vv, int64_t *out) {
    vector<Ball> x(n), u(n), v(n), step(n), ju(n), jv(n), ba(n), bb(n);
    vector<Ball> num(n), den(n), last(n), adjacent(n);
    Ball t, lp, tmp, h, six, eps, one, gap_min, radius, tolerance, residual;
    arb_one(one);
    arb_set_ui(six, 6);
    arb_mul_2exp_si(eps, one, -58);
    arb_mul_2exp_si(gap_min, one, -35);
    arb_mul_2exp_si(radius, one, -45);
    arb_div_ui(tolerance, radius, 4000*n, prec);
    CHECK(center(t, tt) && center(lp, logp));
    arb_set_ui(tmp, 9);
    arb_add_error_2exp_si(tmp, -30);
    CHECK(arb_gt(t, tmp));
    arb_set_ui(tmp, 60);
    CHECK(arb_lt(t, tmp));
    vector<int> a(n), b(n);
    int counts[3] = {}, parity[3] = {1, 1, -1};
    for (int i = 0; i < n; ++i) {
        CHECK(c[i] >= 0 && c[i] < 3 && m[i] >= 1 && m[i] <= n);
        int color = c[i];
        CHECK(parity[(color+1)%3] == -parity[(color+2)%3]);
        counts[color] += m[i];
        if (m[i]%2) parity[color] *= -1;
        a[i] = sign_table[color][0];
        b[i] = sign_table[color][1];
        CHECK(center(x[i], xx[i]) && center(u[i], uu[i]) && center(v[i], vv[i]));
        CHECK(small(u[i], six) && small(v[i], six));
        if (i == 0 || i == n-1) {
            CHECK(arb_equal_si(x[i], i == 0 ? 1 : -1) && arb_gt(u[i], one));
        }
        if (i) {
            arb_sub(step[i], x[i-1], x[i], prec);
            CHECK(arb_gt(step[i], gap_min));
            arb_sub(tmp, u[i-1], u[i], prec);
            arb_mul_ui(h, step[i], 3, prec);
            CHECK(small(tmp, h));
            arb_mul_ui(step[i], step[i], 100, prec);
        }
        arb_mul(h, x[i], x[i], prec);
        arb_add(h, h, t, prec);
        arb_one(num[i]);
        arb_one(den[i]);
        if (b[i]) arb_set(b[i] > 0 ? num[i].z : den[i].z, h);
        // Diagonal term of J after writing the rest using differences.
        arb_mul_si(tmp, x[i], 2*b[i], prec);
        arb_div(tmp, tmp, h, prec);
        arb_mul(ju[i], tmp, u[i], prec);
        arb_mul(jv[i], tmp, v[i], prec);
        arb_sub_si(ju[i], ju[i], a[i], prec);
        arb_sub_si(jv[i], jv[i], b[i], prec);
        arb_neg(ba[i], u[i]);
        arb_neg(bb[i], v[i]);
    }
    CHECK(counts[0] == n-1 && counts[1] == n-2 && counts[2] == n);

    Ball gap, inv, r, prev, diff;
    // The strict lower triangle of the symmetric kernel R.
    for (int i = 1; i < n; ++i) for (int j = 0; j < i; ++j) {
        arb_sub(gap, x[j], x[i], prec);
        arb_inv(inv, gap, prec);
        arb_mul(r, u[j], v[i], prec);
        arb_submul(r, u[i], v[j], prec);
        arb_mul(r, r, inv, prec);
        CHECK(small(r, six));
        if (j) {
            arb_sub(diff, r, prev, prec);
            CHECK(small(diff, step[j]));
        }
        if (j+1 < i) {
            arb_sub(diff, r, last[j], prec);
            CHECK(small(diff, step[i]));
        } else {
            arb_set(adjacent[i], r);
        }
        arb_set(prev, r);
        arb_set(last[j], r);
        if (a[j]) arb_addmul_si(ba[i], r, a[j]*m[j], prec);
        if (a[i]) arb_addmul_si(ba[j], r, a[i]*m[i], prec);
        if (b[j]) arb_addmul_si(bb[i], r, b[j]*m[j], prec);
        if (b[i]) arb_addmul_si(bb[j], r, b[i]*m[i], prec);

        int e = sign_table[c[i]][c[j]];
        if (!e) continue;
        factor(e > 0 ? num[i].z : den[i].z, gap, m[j]);
        factor(e > 0 ? den[j].z : num[j].z, gap, m[i]);
        arb_sub(diff, u[j], u[i], prec);
        arb_mul(diff, diff, inv, prec);
        arb_addmul_si(ju[i], diff, e*m[j], prec);
        arb_addmul_si(ju[j], diff, -e*m[i], prec);
        arb_sub(diff, v[j], v[i], prec);
        arb_mul(diff, diff, inv, prec);
        arb_addmul_si(jv[i], diff, e*m[j], prec);
        arb_addmul_si(jv[j], diff, -e*m[i], prec);
    }

    for (int i = 0; i < n; ++i) {
        // Choose B_ii by one generator equation. Check both.
        arb_mul_si(h, a[i] ? ba[i].z : bb[i].z, a[i] ? -a[i] : -b[i], prec);
        arb_addmul_si(ba[i], h, a[i], prec);
        arb_addmul_si(bb[i], h, b[i], prec);
        CHECK(small(ba[i], eps) && small(bb[i], eps));
        CHECK(small(ju[i], eps) && small(jv[i], eps));
        arb_div_ui(r, h, m[i], prec);
        CHECK(small(r, six));
        for (int j : {i, i+1}) if (j > 0 && j < n) {
            arb_sub(diff, r, adjacent[j], prec);
            CHECK(small(diff, step[j]));
        }
        arb_div(tmp, num[i], den[i], prec);
        arb_log(tmp, tmp, prec);
        arb_addmul_si(tmp, lp, a[i], prec);
        CHECK(small(tmp, tolerance));
        arb_abs(h, tmp);
        arb_addmul_ui(residual, h, m[i], prec);
        arb_set(tmp, x[i]);
        if (i && i+1 < n) arb_add_error(tmp, radius);
        put_bounds(out+2*i, tmp, position_unit);
    }
    if (height_unit > 10000000000000000L)
        arb_mul_2exp_si(radius, residual, 5);
    arb_mul(tmp, t, radius, prec);
    arb_add_error(t, tmp);
    arb_div_ui(t, t, 3, prec);
    arb_log(t, t, prec);
    arb_mul_2exp_si(t, t, -1);
    CHECK(arb_is_finite(t) && small(t, six));
    put_bounds(out+2*n, t, height_unit);
    return 0;
}
} // namespace

#include "height_checked.hpp"

extern "C" int certify_reference(int n, const double *input, const double *params, const int *c,
                                 const int *m, int64_t *out) {
    CHECK(valid_counts(n, c, m));
    vector<Wide> x(input, input+n), u(n), v(n);
    Wide t = params[0], lp = params[1];
    int rc = seed::refine(n, x.data(), t, lp, c, m, u.data(), v.data(), 1.e-22Q, 7);
    if (rc < 0) return rc;
    return verify(n, c, m, x.data(), t, lp, u.data(), v.data(), out);
}

extern "C" int certify(int n, const double *input, const double *params, const int *c,
                       const int *m, int64_t *out) {
    CHECK(valid_counts(n, c, m));
    vector<Wide> x(input, input+n), u(n), v(n);
    Wide t = params[0], lp = params[1];
    int rc = mixed::refine(n, x.data(), t, lp, c, m, u.data(), v.data());
    if (rc < 0) return rc;
    return checked::verify_fast(n, c, m, x.data(), t, lp, u.data(), v.data(), out);
}

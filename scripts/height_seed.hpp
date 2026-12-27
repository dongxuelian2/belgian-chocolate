// Floating guesses only. No inequalities here enter the proof.
#pragma once
#include <algorithm>
#include <cmath>
#include <quadmath.h>
#include <type_traits>
#include <vector>

namespace seed {
using std::vector;
using Wide = __float128;
inline double magnitude(double x) { return std::abs(x); }
inline Wide magnitude(Wide x) { return fabsq(x); }
inline double logarithm(double x) { return std::log(x); }
inline Wide logarithm(Wide x) { return logq(x); }

// Accumulate powers without a multiprecision logarithm at every pair.
template<class R> struct Product {
    R value = 1;
    int exponent = 0;
    void multiply(R x, int power) {
        for (;;) {
            if (power & 1) value *= x;
            if ((power >>= 1) == 0) break;
            x *= x;
        }
        if (value < 1.e-100 || value > 1.e100) {
            int e;
            value = frexpq(value, &e);
            exponent += e;
        }
    }
};

template<class R> struct Row {
    R x, a, b, weight, diag, u, v, f;
    int index;
};

// Gaussian elimination of a diagonally symmetrizable matrix with a
// rank-two commutator. A simultaneous permutation keeps each pivot real.
template<class R>
bool factor(int n, vector<Row<R>>& w, R *u, R *v, R *f) {
    for (int k = 0; k < n; ++k) {
        int pivot = k;
        for (int j = k+1; j < n; ++j)
            if (magnitude(w[j].diag) > magnitude(w[pivot].diag)) pivot = j;
        std::swap(w[k], w[pivot]);
        const auto &p = w[k];
        if (magnitude(p.diag) < 1.e-22) return false;
        R scale = p.weight/p.diag;
        for (int j = k+1; j < n; ++j) {
            auto &z = w[j];
            R h = (p.a*z.b-p.b*z.a)/(z.x-p.x);
            R l = h*scale;
            z.diag -= l*h*z.weight;
            z.u -= l*p.u;
            z.v -= l*p.v;
            z.f -= l*p.f;
            z.a -= l*p.a;
            z.b -= l*p.b;
        }
    }
    for (int k = n-1; k >= 0; --k) {
        auto &p = w[k];
        R a = 0, b = 0, y = 0, scale = p.weight/p.diag;
        for (int j = k+1; j < n; ++j) {
            auto &z = w[j];
            R h = (p.a*z.b-p.b*z.a)/(z.x-p.x);
            R l = h*scale;
            h *= z.weight;
            a += h*z.u;
            b += h*z.v;
            y += h*z.f;
            // Undo the generator update before returning to the preceding pivot.
            z.a += l*p.a;
            z.b += l*p.b;
        }
        u[p.index] = p.u = (p.u-a)/p.diag;
        v[p.index] = p.v = (p.v-b)/p.diag;
        f[p.index] = p.f = (p.f-y)/p.diag;
    }
    return true;
}

template<class R>
bool solve(int n, const R *x, R t, R lp, const int *c, const int *m,
           R *u, R *v, R *f, R &err) {
    vector<Row<R>> w(n);
    vector<Product<R>> pos(n), neg(n);
    for (int i = 0; i < n; ++i) {
        R h = x[i]*x[i] + t, a = sign_table[c[i]][0], b = sign_table[c[i]][1];
        w[i] = {x[i], a, b, R(m[i]), b*2*x[i]/h, a, b, a*lp + b*logarithm(h), i};
    }
    for (int i = 0; i < n; ++i) for (int j = 0; j < i; ++j) {
        int e = sign_table[c[i]][c[j]];
        if (!e) continue;
        R gap = x[j] - x[i], g = e/gap;
        w[i].diag -= m[j]*g;
        w[j].diag -= m[i]*g;
        if constexpr (std::is_same_v<R, double>) {
            g = e*logarithm(gap);
            w[i].f += m[j]*g;
            w[j].f -= m[i]*g;
        } else {
            (e > 0 ? pos[i] : neg[i]).multiply(gap, m[j]);
            (e > 0 ? neg[j] : pos[j]).multiply(gap, m[i]);
        }
    }
    err = 0;
    for (int i = 0; i < n; ++i) {
        if constexpr (!std::is_same_v<R, double>) {
            w[i].f += logarithm(pos[i].value / neg[i].value)
                      + (pos[i].exponent-neg[i].exponent)*logarithm(R(2));
        }
        w[i].f = -w[i].f;
        if (!(magnitude(w[i].f) < 1.e8)) return false;
        err = std::max(err, magnitude(w[i].f));
    }
    return factor(n,w,u,v,f);
}

template<class R>
int refine(int n, R *x, R &t, R &lp, const int *c, const int *m,
           R *u, R *v, R tol, int limit) {
    vector<R> f(n);
    for (int it = 0; it < limit; ++it) {
        R err;
        if (!solve(n, x, t, lp, c, m, u, v, f.data(), err)) return -2;
        if (err < tol) return it;
        R q = -(f[0]+f[n-1])/(u[0]+u[n-1]), p = -f[0]-u[0]*q;
        for (int i = 0; i < n; ++i) f[i] += x[i]*p+u[i]*q;
        f[0] = f[n-1] = 0;
        R sc = std::max(R(1), -5*p);
        for (int i = 1; i < n; ++i)
            sc = std::max(sc, (f[i]-f[i-1])/(x[i-1]-x[i])/R(.6));
        t += 2*t*p/sc;
        lp += (p-q)/sc;
        if (!(t > 2 && t < 90 && magnitude(lp) < 8)) return -3;
        for (int i = 1; i < n-1; ++i) x[i] += f[i]/sc;
    }
    return -1;
}
} // namespace seed

extern "C" int guess(int n, double *x, double *params, const int *c, const int *m) {
    std::vector<double> u(n), v(n);
    return seed::refine(n, x, params[0], params[1], c, m, u.data(), v.data(),
                        2.e-11+double(n)*n*n*3.e-17, 50);
}

// Candidate centers only. Roundoff and convergence are immaterial once
// a separate verification succeeds. Solve three corrections in double
// precision and recompute the residuals before each new solve.
#pragma once
#include "height_arithmetic.hpp"
namespace mixed {
using namespace fixed;
using seed::Wide;
using std::vector;
struct Row {
    I x, u, v, ju, jv;
    fixed::Product pos, neg;
};
template <bool derivatives>
bool evaluate(int n, const int *c, const int *m, vector<Row> &z, vector<seed::Row<double>> &mat) {
    for (int i = 1; i < n; ++i) {
        auto &a = z[i];
        int mi = m[i];
        double diag = 0;
        I ju = 0, jv = 0;
        auto &x = mat[i];
        for (int j = 0; j < i; ++j) {
            int e = sign_table[c[i]][c[j]];
            if (!e) continue;
            auto &b = z[j];
            U gap = b.x - a.x;
            int h = leading(gap);
            U d = gap << h;
            int exp = 128 - X - h;
            (e > 0 ? a.pos : a.neg).power(d, exp, m[j]);
            (e > 0 ? b.neg : b.pos).power(d, exp, mi);
            double g = e / (mat[j].x - x.x);
            diag -= g * m[j];
            mat[j].diag -= g * mi;
            if constexpr (derivatives) {
                Inverse inv;
                if (!inv.init(gap, h)) return false;
                I u = inv.apply(b.u - a.u);
                I v = inv.apply(b.v - a.v);
                if (u <= -65536 * unit || u >= 65536 * unit || v <= -65536 * unit ||
                    v >= 65536 * unit)
                    return false;
                ju += u * (e * m[j]);
                jv += v * (e * m[j]);
                b.ju -= u * (e * mi);
                b.jv -= v * (e * mi);
            }
        }
        x.diag += diag;
        a.ju += ju;
        a.jv += jv;
    }
    return true;
}

int refine(int n, Wide *x, Wide &t, Wide &lp, const int *c, const int *m, Wide *u, Wide *v) {
    vector<seed::Row<double>> mat(n);
    vector<Row> points(n);
    vector<double> du(n), dv(n), df(n);
    for (int i = 0; i < n; ++i)
        u[i] = v[i] = 0;
    for (int it = 0; it < 10; ++it) {
        for (int i = 0; i < n; ++i) {
            if (!(fabsq(x[i]) <= 1 && fabsq(u[i]) < 8 && fabsq(v[i]) < 8)) return -100;
            auto &p = points[i];
            p = {I(x[i] * scale), I(u[i] * scale), I(v[i] * scale), 0, 0, {}, {}};
            if (i && points[i - 1].x - p.x <= I(one(X - 35))) return -101;
            double a = sign_table[c[i]][0], b = sign_table[c[i]][1], y = x[i];
            mat[i] = {y, a, b, double(m[i]), b * 2 * y / (y * y + double(t)), 0, 0, 0, i};
        }
        // The first right sides for the inverse are a,b as both columns start at zero.
        bool ok = it ? evaluate<true>(n, c, m, points, mat) : evaluate<false>(n, c, m, points, mat);
        if (!ok) return -102;
        Wide err = 0, derr = 0;
        const Wide logtwo = logq(2.Q);
        for (int i = 0; i < n; i++) {
            auto &p = points[i];
            auto &r = mat[i];
            Wide h = x[i] * x[i] + t;
            Wide ratio = logq(Wide(p.pos.a) / Wide(p.neg.a)) + (p.pos.e - p.neg.e) * logtwo;
            Wide f = ratio + r.a * lp + r.b * logq(h);
            Wide dx = 2 * r.b * x[i] / h;
            Wide ju = r.a - dx * u[i] - Wide(p.ju) / unit;
            Wide jv = r.b - dx * v[i] - Wide(p.jv) / unit;
            r.u = double(ju);
            r.v = double(jv);
            r.f = double(-f);
            err = std::max(err, fabsq(f));
            derr = std::max(derr, std::max(fabsq(ju), fabsq(jv)));
        }
        if (err < 1.e-22Q && derr < 1.e-20Q) return it;
        if (!seed::factor(n, mat, du.data(), dv.data(), df.data())) return -103;
        for (int i = 0; i < n; i++) {
            u[i] += du[i];
            v[i] += dv[i];
        }
        if (err >= 1.e-22Q) {
            Wide q = -(Wide(df[0]) + df[n - 1]) / (u[0] + u[n - 1]), p = -df[0] - u[0] * q;
            t += 2 * t * p;
            lp += p - q;
            for (int i = 1; i < n - 1; ++i)
                x[i] += df[i] + x[i] * p + u[i] * q;
        }
    }
    return -104;
}
} // namespace mixed

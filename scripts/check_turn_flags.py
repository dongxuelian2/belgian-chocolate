"""Bound radial Taylor coefficients along all balanced refinements of a prefix."""

from fractions import Fraction
from itertools import combinations

from flint import acb, arb, arb_mat, ctx

from check_even_extension import sequence
from check_mirror import endpoint
from check_turn_jet import interval
from check_uniform import balanced
from height_boxes import POSITION, HEIGHT, compile_solver, require
from split_prices import ball, children, price


DEG = 52
COUNT = 3990


def ceiling(entries, solver):
    _, bounds = endpoint(entries, solver)
    require(balanced(int(bounds[-1, 0])) > arb(446)/1000, "reference level")
    start = balanced(int(bounds[-1, 1]))
    vertices = sorted([Fraction(0), Fraction(1)]+entries)
    todo = list(zip(vertices, vertices[1:]))
    finite, tail, count = arb(0), arb(0), 0
    while todo:
        a, b = todo.pop()
        q, r = a.denominator, b.denominator
        if q*r*(q+r)**2 >= 360000**2:
            tail += arb(4)/(q*r)**2
        else:
            finite += ball(price(a, b))
            count += 1
            todo.extend(children(a, b))
    require(start+finite+tail < arb(449142)/10**6, "all tree heights")
    print("PASS tighter ceiling", count, "further splits", flush=True)


def exponential(moments):
    """Exponential of sum (-1)^(j-1) p_j u^j/j, without a constant input term."""
    y = [arb(1)]
    for j in range(1, len(moments)+1):
        y.append(sum((-1)**(i+1)*moments[i-1]*y[j-i] for i in range(1, j+1))/j)
    return y


def initial(sample, bounds):
    points = [arb(int(a+b), int(b-a))/(2*POSITION) for a, b in bounds[:-1]]
    a, b = map(int, bounds[-1])
    g = arb(a+b, b-a)/(2*HEIGHT)
    limit = (arb(449142)*arb.pi()/10**6).tan()
    require(g > arb(127437)/10**5 and (limit/arb(3).sqrt()).log()-g < arb(9)/5000,
            "total log-height range")
    t = 3*(2*g).exp()
    c = sum(x*(1+int(m)*(2*int(col == 0)-1))
            for x, col, m in zip(points, sample.color, sample.count))
    r = 2/(c-1)
    z = (1+acb(0, t.sqrt()))/(c-acb(0, t.sqrt()))/r
    beta = [(1+x)/(c-x)/r for x in points]
    powers = [arb(1)]*len(points)
    weights = [[int(m)*(int(col == j)-int(col == 2)) for m, col in
                zip(sample.count, sample.color)] for j in (0, 1)]
    weights.append([int(m)*(1-2*int(col == 2))-1 for m, col in
                    zip(sample.count, sample.color)])
    require(arb(96)/10 < c < arb(98)/10 and 38 < t < 39, "starting parameters")
    coeff = [[], [], [], []]
    for j in range(1, DEG+1):
        powers = [b*x for b, x in zip(beta, powers)]
        a, b, d = [sum(v*x for v, x in zip(w, powers) if v) for w in weights]
        if j <= 20:
            require(abs(a) < 20 and abs(b) < 20 and abs(d) < 20, "initial moments")
        coeff[0].append(d)
        coeff[1].append(-d-1-(-1/r)**j-2*(z**j).real)
        coeff[2].append(a-d-1-2*(z**j).real)
        coeff[3].append(a+b-d-1)
    phi = [arb(0), arb(0)]+[2*x/(i+2) for i, x in enumerate(exponential(coeff[0][:-2]))]
    return [c, t], [phi]+[exponential(v) for v in coeff[1:]]


def coarse():
    def limits(a, b):
        return interval(arb(a), arb(b))
    block = [arb(0, 10**10*6**j) for j in range(DEG+1)]
    phi = [arb(0), arb(0), arb(1), limits(2, 3), limits(1, 4)] + block[5:]
    psi = [arb(1), limits(1, 3), limits(-15, 15)]+block[3:]
    return [limits(96, 98)/10, limits(38, 39)], [phi, psi, psi, psi]


def derivative(state, k, n):
    (c, t), (phi, *psi) = state
    d = 3*phi[3]/2
    r = 2/(c-1)
    point = (1+k)*(c-1)/(2*(c-k))
    a = -4*k*(c*c+t)/((c*c-1)*(1+t)*(c-k))
    h = -(c*c-1)*c*(t+k*k)/((1+t)*(c-k)**3)
    z = (1+acb(0, t.sqrt()))/(c-acb(0, t.sqrt()))/r
    s = 1+(1-point)*(1/(1+point*r)+2*(z/(z-point)).real)
    residue = a*(c*c-1)**2/4
    dc = (c*(c*c-1)*(t+k*k)/((1+t)*(c-k)**2)
          +residue*(2*c/(c*c-1)+(r*d-3)/(c+1)))
    # w[i] is the coefficient of u^(i-1) in W. Likewise for b below.
    base = [h*(-point)**j for j in range(n)]
    w = [a, -a*d, h-a*(1+d)]+[x*(1-point) for x in base]
    tail = [x*((i+3)*(1-point)-s) for i, x in enumerate(base)]

    def transport(y, j):
        return sum((j+2-i)*w[i]*y[j+2-i] for i in range(j+2))

    kappa = -transport(phi, 2)
    arr = [[arb(0)]*3+[-kappa*phi[j]-transport(phi, j) for j in range(3, n+1)]]
    for y in psi:
        b = [a*y[1], 2*a*y[2]+(w[1]-a*y[1])*y[1]]+tail
        arr.append([arb(0)]+[sum(b[i]*y[j+1-i] for i in range(j+2))-transport(y, j)
                             for j in range(1, n+1)])
    return [dc, 2*t], arr


def combine(u, v, op):
    return ([op(x, y) for x, y in zip(u[0], v[0])],
            [[op(x, y) for x, y in zip(a, b)] for a, b in zip(u[1], v[1])])


def ranges(state, n, parts):
    result = None
    for i in range(parts):
        k = interval(arb(2*i-parts)/parts, arb(2*i+2-parts)/parts)
        step = derivative(state, k, n)
        result = step if i == 0 else combine(result, step, arb.union)
    return result


def check_guard(state):
    (c, t), (phi, *psi) = state
    require(arb(96)/10 < c < arb(98)/10 and 38 < t < 39, "scalar guard")
    require(2 < phi[3] < 3 and 1 < phi[4] < 4, "critical series guard")
    for y in psi:
        require(1 < y[1] < 3 and abs(y[2]) < 15, "auxiliary series guard")


def enclosure(initial, length):
    # Start with the uniform barrier. Each use of the differential
    # equations drops two Taylor orders. Keep the full time interval.
    full = interval(arb(0), length)
    state = coarse()
    check_guard(initial)
    for depth in range((DEG-14)//2):
        size = DEG-2*depth-2
        slopes = ranges(state, size, 2 if size >= 22 else 128)
        tmp = combine(initial, slopes, lambda x, y: x+full*y)
        state = combine(state, tmp, arb.intersection)
    check_guard(state)
    for i in range(4):
        time = interval(i*length/4, (i+1)*length/4)
        sub = combine(initial, slopes, lambda x, y: x+time*y)
        yield combine(sub, state, arb.intersection)


def matrix_rows(state, k):
    m = k-1
    n = 2*m
    _, (phi, first, second, xi) = state
    series = [first, second, xi]
    for j in range(3, m):
        t = series[-1]
        series.append([sum((t[i]*phi[h-i] for i in range(h+1)), arb(0)) for h in range(n)])
    return [[s[i] for s in series[:m]] for i in range(n)]


def regular(a, sign):
    """The midpoint has the right sign. A power of the error has norm below one."""
    m = len(a)
    mid = arb_mat([[x.mid() for x in row] for row in a])
    if not mid.det()*sign > 0:
        return False
    b = mid.inv()*arb_mat(a)
    e = [[abs(b[i, j]-int(i == j)).upper() for j in range(m)] for i in range(m)]
    v = [arb(1)]*m
    for _ in range(12):
        v = [sum(x*y for x, y in zip(row, v)).upper() for row in e]
        if all(z < 1 for z in v):
            return True
    return False


def test(state):
    count = 0
    for k in range(2, 7):
        rows = matrix_rows(state, k)
        for idx in combinations(range(2*k-2), k-1):
            # The original columns have orders 0, 2, ..., 2k-4.
            if any(i < 2*j for j, i in enumerate(idx)):
                continue
            require(regular([rows[i] for i in idx], (-1)**(k-2)),
                    f"minor on rows {idx} for {k} groups")
            count += 1
    return count


def seventh(state):
    """Test the two extremes of the seven-column parameter cube at the prefix."""
    rows = matrix_rows(state, 7)
    # Five negative diagonal factors in the stable basis.
    require(regular(rows[6:], 1), "negative seventh determinant at zero")
    for _ in range(7):
        rows = [rows[0]]+[[x+y for x, y in zip(u, v)] for u, v in zip(rows, rows[1:])]
    require(regular(rows[6:], -1), "positive seventh determinant at one")
    print("PASS opposite signs at seven groups", flush=True)


def main():
    ctx.prec = 110
    entries = sequence()
    solver = compile_solver()
    ceiling(entries, solver)
    data = initial(*endpoint(entries[:COUNT], solver))
    counts = [test(state) for state in enclosure(data, arb(9)/5000)]
    require(counts == [195]*4, "complete minor counts")
    print("PASS turn flags", sum(counts), "minors through six groups", flush=True)
    seventh(data)


if __name__ == "__main__":
    main()

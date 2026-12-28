"""Enclose the three-cut determinant in the radial moment calculation."""

from flint import arb, ctx


def interval(x, y):
    a = arb((x+y)/2, (y-x)/2)
    if not (a.contains(x) and a.contains(y)):
        raise ArithmeticError("interval hull")
    return a


def test(rho, mean, fraction):
    """rho in [0,12/17], mean in [0,1/2], fraction in [0,1]."""
    mass = 3*rho/(2*(1-rho)*(1+mean))
    x = (6/(1+mean)-5)*mass/(1+mass)
    floor = (1+mass)**2 * (6 + (20+16*x).sqrt() - (1-x)**2)
    if not floor.is_finite():
        return 0
    if floor > arb(1156)/25:
        return 1
    y2 = floor.max(arb(36))
    c = (5+rho)/(1-rho)
    r = (1-rho)/(2+rho)
    X = (1+y2)/(c*c+y2)

    # D1 and lower bounds for D2, D3, with the last two moments zero.
    u = rho*(arb(1)/2-mean)
    v = u*mean*fraction
    a = 1+u
    p = (6*u**2+7*u+6*v+1)/(2*a**2)
    q = (1-12*u**4-28*u**3-19*u**2-2*u-44*v**2
         - v*(24*u**2-4*u-28))/(4*a**4)
    l = (24*u**6+84*u**5+102*u**4+43*u**3-3*u**2-3*u+1
         + 336*v**3 + v**2*(264*u**2-24*u-288)
         + v*(72*u**4-24*u**3-282*u**2-204*u-18))/(8*a**6)

    # J(X) is quadratic. Check it from the smallest permitted X onwards.
    B = -p*(r+2)**2 - 3*r**3 - 9*r**2 + 3*r + 18
    A = p**2*(r+2) + p*(6*r*r+8*r-10) + 9*r**3 + 6*r**2 - 24*r + 6
    Z = r-(2+r)*X
    G = 1-r-Z
    if not (p > 0 and B > 0 and A+2*B*X > 0 and p+r+arb(1)/20 < G):
        return 0
    J = l+p*q+G*(p-G)**2 + p*(1+r*r+Z*Z-2*X) + r**3-1+Z**3-3*Z*X
    return 2 if J > arb(1)/100 else 0


def main():
    ctx.prec = 90
    stack = [((arb(0), arb(12)/17), (arb(0), arb(1)/2), (arb(0), arb(1)), 0)]
    counts = [0, 0, 0]
    depth = 0
    while stack:
        *bounds, d = stack.pop()
        status = test(*(interval(x, y) for x, y in bounds))
        if status:
            counts[status] += 1
            depth = max(d, depth)
            continue
        if d >= 42:
            raise ArithmeticError(f"unresolved box {bounds}")
        # The approximate widths choose only which coordinate to bisect.
        i = max(range(3), key=lambda j: float(bounds[j][1]-bounds[j][0])*(20, 6, 1)[j])
        x, y = bounds[i]
        mid = (x+y)/2
        for part in ((x, mid), (mid, y)):
            child = bounds.copy()
            child[i] = part
            stack.append((*child, d+1))
    print("PASS three-cut jet", counts[2], "excluded", counts[1], "depth", depth)


if __name__ == "__main__":
    main()

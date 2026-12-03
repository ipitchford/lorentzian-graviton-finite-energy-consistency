"""Exact enclosure of ALR's dimensionless cost on [1,3] M_Pl.

Author: Anonymous. License: MIT. Standard library only; no floating-point
arithmetic contributes to the certificate. The displayed decimals are rounded
outward. See CERTIFICATE.md for the analytic inequalities behind the program.
"""
from fractions import Fraction as F
import argparse
import json

from check_support import require

Q = 1 << 80


def floor_q(x):
    return x.numerator * Q // x.denominator


def ceil_div(a, b):
    return -(-a // b)


def ceil_q(x):
    return ceil_div(x.numerator * Q, x.denominator)


def atan_bounds(q, n):
    """Alternating series for atan(1/q), with its signed next-term bound."""
    partial = sum((F((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(n)), F(0))
    next_term = F((-1)**n, (2*n+1)*q**(2*n+1))
    return min(partial, partial+next_term), max(partial, partial+next_term)


def pi_bounds():
    a, b = atan_bounds(5, 30)
    c, d = atan_bounds(239, 10)
    return 16*a-4*d, 16*b-4*c


def log_bounds(r):
    """Enclose log(r) in units of 1/Q, for 1 <= r <= 3."""
    require(F(1) <= r <= F(3), "log series domain")
    t = (r-1)/(r+1)
    lo, hi = floor_q(t), ceil_q(t)
    lo2, hi2 = lo*lo//Q, ceil_div(hi*hi, Q)
    pl, pu, sl, su = lo, hi, 0, 0
    for j in range(40):
        sl += pl//(2*j+1)
        su += ceil_div(pu, 2*j+1)
        pl, pu = pl*lo2//Q, ceil_div(pu*hi2, Q)
    # 2 sum_{j>=40} t^(2j+1)/(2j+1), t <= 1/2.
    tail = F(2, 2**81*81) / F(3, 4)
    return 2*sl, 2*su+ceil_q(tail)


def phi_bounds(d, a):
    """phi(d,a)=int_1^9 1/(a+s*d) ds, a,d exact rationals."""
    if d == 0:
        return floor_q(F(8)/a), ceil_q(F(8)/a)
    lo, hi = log_bounds((a+9*d)/(a+d))
    return (lo*d.denominator//d.numerator,
            ceil_div(hi*d.denominator, d.numerator))


def K(v):
    return 15-6*v*v-4*v**4


def enclosure(n=8192):
    require(n >= 1, "positive partition size")
    pl, pu = pi_bounds()
    require(F(3) < pl < pu < F(22, 7), "Machin enclosure sanity")
    # g_* = 380*pi/1017; the factor g_*/(3*pi) cancels exactly.
    al, au = F(1520, 1017)*pl, F(1520, 1017)*pu
    lower = upper = 0
    for i in range(n):
        vl, vu = F(i, n), F(i+1, n)
        # K decreases with v; phi(1-v^2,a) increases with v and
        # decreases with a. Separate extrema safely bound their product.
        phl = phi_bounds(1-vl*vl, au)[0]
        phu = phi_bounds(1-vu*vu, al)[1]
        kl, ku = K(vu), K(vl)
        lower += phl*kl.numerator//kl.denominator
        upper += ceil_div(phu*ku.numerator, ku.denominator)
    factor = F(380, 3051*n*Q)
    return lower*factor, upper*factor


def decimal_bounds(lo, hi, places=9):
    scale = 10**places
    a = lo.numerator*scale//lo.denominator
    b = ceil_div(hi.numerator*scale, hi.denominator)
    def fmt(k):
        return f"{k//scale}.{k%scale:0{places}d}"
    return [fmt(a), fmt(b)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--negative-control', action='store_true',
                        help='deliberately assert an impossible capacity of 2')
    args = parser.parse_args()
    lo, hi = enclosure()
    require(lo <= hi, "ordered enclosure")
    capacity = F(2) if args.negative_control else F(1)
    require(lo > capacity, "band exceeds specified pole capacity")
    require(1-1/lo > F(358, 1000), "pole-only reduction exceeds 35.8 percent")
    require(1-F(3, 8)/lo > F(759, 1000), "unit-mass reduction exceeds 75.9 percent")
    print(json.dumps({
        'method': 'rational rectangle enclosure with outward dyadic rounding',
        'cells': 8192, 'precision_bits': 80, 'log_terms': 40,
        'cost_lower_exact': str(lo), 'cost_upper_exact': str(hi),
        'cost_decimal_outward': decimal_bounds(lo, hi),
        'pole_only_reduction_decimal_outward': decimal_bounds(1-1/lo, 1-1/hi),
        'unit_mass_reduction_decimal_outward': decimal_bounds(1-F(3,8)/lo, 1-F(3,8)/hi),
        'certified': ['cost > 1', 'pole-only reduction > 35.8%',
                      'unit-mass reduction > 75.9%']}, indent=2))


if __name__ == '__main__':
    main()

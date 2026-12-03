"""Compare the two pole-input normalisations of arXiv:2507.22169v1.

Exact infrared checks distinguish literal C3+C4 from the doubled graviton
regulator-line reading motivated by C10 versus 27b; no numerical implementation
or converged iteration is inferred. Author: Anonymous. MIT.

Usage: python check_kernel.py
Requires mpmath, sympy. All energies are in Planck units.
"""

from check_support import require
import platform

import mpmath as mp
import sympy as sp


def derive_kernel():
    """Transcribe Eq. (C5) with mass arguments a,b and frequency w."""
    a, b, w, r, t = sp.symbols("a b w r t", positive=True)
    polynomial = (
        -a**10 + b**10 + 11*w**10 + b**8*w**2 + 4*b**6*w**4
        + 8*b**4*w**6 + 23*b**2*w**8 + a**8*(5*b**2-3*w**2)
        - 2*a**6*(5*b**4-4*b**2*w**2+4*w**4)
        + 2*a**4*(5*b**6-3*b**4*w**2+14*b**2*w**4+8*w**6)
        - a**2*(5*b**8+24*b**4*w**4-32*b**2*w**6+15*w**8)
    )
    factor = (
        (-a**2 + b**2)*((a**2-b**2+w**2)-(-a**2+b**2+w**2))
        + w**2*((a**2-b**2+w**2)+(-a**2+b**2+w**2))
    )
    # Drop g, the threshold factor 1/sqrt(1-4r), and the overall w**2.
    # At equal pole masses xi_cut = w**2 sqrt(1-4r) in Eq. (C4).
    denominator = 12*w**6*w**2*(-a**4+2*a**2*b**2-b**4+w**4)
    grav = sp.factor(
        (polynomial*factor/denominator/w**2).subs({a: w*sp.sqrt(r), b: w*sp.sqrt(r)})
    )
    ghost = -2*(20*r**2 - 8*r + 1)
    literal = sp.expand(grav + ghost)
    doubled = sp.expand(2*grav + ghost)
    require(sp.expand(6*grav) == 56*r**2+8*r+11, 'C4 equal-pole graviton numerator')
    require(sp.expand(6*literal) == -184*r**2+104*r-1, 'literal C3+C4 numerator')
    require(sp.expand(3*doubled) == 5+56*r-64*r**2, 'doubled regulator-line numerator')
    p1 = sp.expand(literal.subs(r, (1-t**2)/4))
    p2 = sp.expand(doubled.subs(r, (1-t**2)/4))
    require(p1 == sp.Rational(9, 4)-t**2/2-23*t**4/12, 'literal transformed kernel')
    require(p2 == 5-2*t**2-sp.Rational(4, 3)*t**4, 'doubled transformed kernel')
    # I = g* omega^2 F(q), q = G_N omega^2/(4g*).
    # F(q)/q -> integral P, and Eq. (28) gives |f_h(0)|/G_N = integral P/2.
    onset1 = sp.integrate(p1, (t, 0, 1))/2
    onset2 = sp.integrate(p2, (t, 0, 1))/2
    require(onset1 == sp.Rational(17, 20), 'literal infrared continuum magnitude')
    require(onset2 == sp.Rational(61, 30), 'PRW v1 Eq. (33) infrared check')
    # On 0 <= r <= 1/4, both r and 7-8r >= 5 are nonnegative.
    require(sp.expand(doubled-sp.Rational(5, 3)-8*r*(7-8*r)/3) == 0,
            'global positivity identity on the threshold interval')
    require(sp.expand(3*doubled-(5+56*r-64*r**2)) == 0,
            'ALR on-shell polynomial correspondence')
    require(p2.subs(t, 1)/2 == sp.Rational(5, 6), 'positive ultraviolet logarithm')
    print("Equal-mass graviton numerator:", grav)
    print("Equal-mass ghost numerator:  ", ghost)
    print("Literal transformed kernel: ", p1)
    print("Doubled transformed kernel: ", p2)
    print("Literal continuum magnitude / G_N:", onset1)
    print("Doubled continuum magnitude / G_N:", onset2)
    print("Doubled kernel >= 5/3 for 0 <= r <= 1/4 (exact factorization).")
    print("Doubled UV coefficient of g* s log(s/(g* M_Pl^2)):", sp.Rational(5, 6))


def closed_form(q):
    b = 1 + 1/q
    j = mp.atanh(1/mp.sqrt(b))/mp.sqrt(b)
    return (5-2*b-mp.mpf(4)*b*b/3)*j + 2 + mp.mpf(4)*(b+mp.mpf(1)/3)/3


def quadrature(q):
    # Integrate in theta=asin(2k/w). This checks the original polynomial
    # directly and removes the square-root threshold. Split at the crossover
    # so that a narrow logarithmic layer at large q is resolved.
    def integrand(theta):
        sine = mp.sin(theta)
        r = sine**2/4
        numerator = (11+8*r+56*r**2)/3 - 2*(1-8*r+20*r**2)
        return numerator*q*sine/(1+q*sine**2)
    centre = 1/mp.sqrt(q)
    interior = [centre] if centre < mp.pi/2 else []
    return mp.quad(integrand, [0, *interior, mp.pi/2])


def main():
    mp.mp.dps = 90
    print(f"Python {platform.python_version()}, mpmath {mp.__version__}, sympy {sp.__version__}")
    derive_kernel()
    print("\nDoubled reading: q, F(q), |closed form - direct quadrature|")
    for q in map(mp.mpf, ("1e-7", "0.1", "1", "100", "1e10", "1e15", "1e16", "1e25")):
        result = closed_form(q)
        residual = abs(result-quadrature(q))
        print(f"{mp.nstr(q, 7):>10}  {mp.nstr(result, 19):>24}  {mp.nstr(residual, 4)}")
        require(residual < mp.mpf("1e-55"), 'check_kernel.py:79: residual < mp.mpf("1e-55")')
        require(result > 0, 'positive doubled-reading integral')
    print("All symbolic and numerical checks passed.")


if __name__ == "__main__":
    main()

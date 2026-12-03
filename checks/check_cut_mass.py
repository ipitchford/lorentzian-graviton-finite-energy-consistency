"""Integrate the ALR (iii) timelike continuum without a pole subtraction.

Set G_N=1, Z_TT=1. Output the positive mass and Stieltjes transform, with
and without the massless delta-function; divide by physical Z_TT to rescale.
The numerical input is the cut from PDF (B1), its twice-subtracted dispersion
with the IR slope from (C1), and the trajectory (73).
"""

from check_support import require
import math
import platform

import numpy as np
import scipy
from scipy.integrate import quad
from scipy.special import expit, roots_legendre


G_STAR = 380 * math.pi / 1017
S_SCALE = 4 * G_STAR
LOG_TWO = math.log(2)
W_INF = 5 / 6
# d_j = integral (W(L)-W_inf) L^j dL, L=-log(1-t^2).
# In t, (W-W_inf)dL = [4t^2/3 + 10/3 + 5/(3(1+t))]dt.
D0 = 34 / 9 + 5 * LOG_TWO / 3
D1 = (4 / 3 * (8 / 9 - 2 * LOG_TWO / 3)
      + 10 / 3 * (2 - 2 * LOG_TWO)
      + 5 / 3 * (math.pi**2 / 12 - LOG_TWO**2))


def cut_moments(n, upper):
    """Integrate the density by Gaussian and adaptive quadrature in u=log(s/a)."""
    nodes, weights = roots_legendre(n)
    # t=tanh(v); dynamic region is v ~ u/2. For |u| <= 55,
    # the remaining scalar integral at v>85 is <=10 exp(55-170).
    edges = np.arange(0, 86, 5)
    v = np.concatenate([lo + 2.5 * (1 + nodes) for lo in edges[:-1]])
    gaussian_weights = np.tile(2.5 * weights, len(edges)-1)
    t = np.tanh(v)
    polynomial = (15 - 6*t**2 - 4*t**4)/3
    wp = gaussian_weights * polynomial
    twice_log_cosh = 2 * (v + np.log1p(np.exp(-2*v)) - LOG_TWO)

    def core(u, stieltjes):
        # Q(-s-i0) = (g*/pi) int P q/(1+q(1-t^2))
        #                     [log(q(1-t^2))-i pi] dt.
        # u=log q, t=tanh v; (1-t^2) factor is in the logistic weight.
        log_ratio = u - twice_log_cosh
        integ = wp * expit(log_ratio)
        re_q = G_STAR / math.pi * np.dot(integ, log_ratio)
        minus_im_q = G_STAR * np.sum(integ)
        # f(s) ds = Im[1/F(-s-i0)] ds/pi, with ds=s du.
        density_du = minus_im_q / (math.pi*((1-re_q)**2 + minus_im_q**2))
        if stieltjes:
            return density_du * expit(-u - math.log(S_SCALE))
        return density_du

    def upper_tail(w, stieltjes):
        # w=1/u compactifies the half-line. The scaled variables below are
        # (1-Re Q) w^2 and (-Im Q) w^2 in the large-u expansion.
        w2 = w*w
        re_scaled = G_STAR/math.pi * (
            W_INF*(0.5-math.pi**2*w2/6) + D0*w - D1*w2)
        im_scaled = G_STAR * (W_INF*w + D0*w2)
        a_scaled = w2 - re_scaled
        value = im_scaled / (math.pi*(a_scaled*a_scaled + im_scaled*im_scaled))
        if stieltjes:
            return value * expit(-1/w - math.log(S_SCALE)) if w else 0.0
        return value

    lower = -50
    values = []
    for stieltjes in (False, True):
        cuts = [lower, -25, -12, -6, -3, -1, 0, 2, 6, 12, 25, upper]
        total = 0
        estimated_error = 0
        for a, b in zip(cuts, cuts[1:]):
            val, err = quad(core, a, b, args=(stieltjes,), epsabs=2e-14,
                            epsrel=2e-13, limit=120)
            total += val
            estimated_error += err
        tail, err = quad(upper_tail, 0, 1/upper, args=(stieltjes,),
                         epsabs=2e-14, epsrel=2e-13)
        values.append((total + tail, tail, estimated_error + err))
    return values


def absolute_outer_tail_error(upper):
    """Bounds analytic replacement at u>=upper and omission below -50."""
    # Set W(L)=P(sqrt(1-exp(-L)))/(2sqrt(1-exp(-L))). Delta W >=0,
    # integral Delta W = D0 < 5 and Delta W <= 4 exp(-L) for L>=1.
    # Approximating the logistic integrals I0,I1 by the polynomials gives
    # |delta I0| <= (15+4u)exp(-u), |delta I1| <=
    # [20(u+1)+2u^2]exp(-u). The W_inf part uses the logistic moments
    # log(1+exp u), u^2/2-pi^2/6+O((u+1)exp(-u)).
    # At u>=40, actual and approximate |-Im Q| >= g*W_inf*u > 1,
    # so the absolute density error is <= (|delta Re Q|+|delta Im Q|)/pi.
    u = upper
    upper_err = (G_STAR/math.pi * math.exp(-u)
                 * (19+4*u+(2*u*u+24*u+44)/math.pi))
    # For u<0, Re Q <= 0, -Im Q <= g*(61/15)*exp(u).
    lower_err = G_STAR/math.pi * (61/15) * math.exp(-50)
    return lower_err + upper_err


def main():
    print(f"Python {platform.python_version()}, NumPy {np.__version__}, SciPy {scipy.__version__}")
    print("G_N=1, Z_TT=1. The timelike continuum is integrated before comparison.")
    results = []
    for nodes, upper in [(24, 45), (44, 50), (64, 55)]:
        results.append(cut_moments(nodes, upper))
        print(f"Gaussian order {nodes}, timelike log switch u={upper}")
        for name, (val, tail, err) in zip(("mass", "Stieltjes(x=1)"), results[-1]):
            print(f"  continuum {name:15s} {val:.16f}, u>switch {tail:.9g}, estimated outer quadrature error {err:.2g}")
        print(f"  absolute analytic outer-tail replacement and omission bound {absolute_outer_tail_error(upper):.3g}")
    require(max(abs(a[0]-b[0]) for a, b in zip(results[0], results[-1])) < 1e-12, 'check_cut_mass.py:114: max(abs(a[0]-b[0]) for a, b in zip(results[0], results[-1])) < 1e-12')
    # Only now compare the independent integrations to the residue prediction.
    reference_mass = 1.5837274139748573145
    positive_transform = 1.1740420039439263061
    raw_inverse_transform = 3.9946410779851384741
    for name, (val, _, _), expected in zip(("mass", "Stieltjes(x=1)"), results[-1],
                                           (reference_mass, positive_transform)):
        total = val+1  # massless residue unity; at x=1 its transform is also unity
        print(f"Positive cut plus pole {name}: {total:.16f}; expected {expected:.16f}, difference {total-expected:.3g}")
        require(abs(total-expected) < 1e-12, 'check_cut_mass.py:123: abs(total-expected) < 1e-12')
    total_mass = 1 + results[-1][0][0]
    transform = 1 + results[-1][1][0]
    print(f"At reported Z_TT=1.6 the positive mass is {total_mass/1.6:.15f}.")
    print(f"At x=1 the full 1/F is {raw_inverse_transform:.15f}, excess over positive transform {raw_inverse_transform-transform:.15f} in Z_TT=1 units.")


if __name__ == "__main__":
    main()

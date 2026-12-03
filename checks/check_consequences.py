"""Reproduce the analytic certificate, the Weyl constant, and the scalar control."""

from check_support import require
from math import log, pi, sqrt
from scipy.integrate import quad
from scipy.optimize import brentq
from check_alr import A, GSTAR, H, cost_per_z, k_poly

def band_bound(e1,e2):
    return 61*GSTAR/(15*pi)*log((4*A+e2**2)/(4*A+e1**2))

def scalar_cut(s):
    u = s/(4*A)
    return quad(lambda v:(-21+21*v*v+5*v**4)/(1+u*(1-v*v)),0,1,epsabs=1e-15)[0]

if __name__ == "__main__":
    for e1,e2,limit in [(1,2,.375),(1,3,1)]:
        bound=band_bound(e1,e2)
        direct=cost_per_z(e2**2)-cost_per_z(e1**2)
        require(direct>bound>limit, 'check_consequences.py:18: direct>bound>limit')
        print(f"Band {e1}–{e2} M_Pl: lower bound {bound:.12f}, full cost {direct:.12f}, ceiling {limit}.")
    pole=brentq(lambda x:H(x)-1,1,2)
    c=1/H(pole,log_derivative=True)
    const_flow=quad(lambda v:k_poly(v)*log((1-v*v)/(4*A)),0,1,epsabs=3e-13)[0]/(384*pi*pi)
    shift=c/(32*pi*pole)
    b=61/(1920*pi*pi)
    # Infrared subtraction directly from the full spacelike form factor.
    small_x=1e-8
    finite_part=-H(small_x)/(32*pi*small_x)-b*log(small_x)
    require(abs(finite_part-const_flow)<1e-8, 'check_consequences.py:28: abs(finite_part-const_flow)<1e-8')
    require(round(1e4*(const_flow+shift))==37, 'check_consequences.py:29: round(1e4*(const_flow+shift))==37')
    scalar_root=sqrt(brentq(scalar_cut,200**2,350**2))
    require(270<scalar_root<280, 'check_consequences.py:31: 270<scalar_root<280')
    print(f"Logarithmic Weyl coefficient {b:.12f}, integrated finite part {const_flow:.12f}, pole shift {shift:.12f}, reconstructed finite part {const_flow+shift:.12f}.")
    print(f"Scalar continuum zero (control channel): {scalar_root:.12f} M_Pl.")

#!/usr/bin/env python3
"""Check the ALR scheme (iii) cut and spacelike pole in G_N=1 units.

Dependencies: Python 3, SciPy. Run: python check_alr.py
All integrals refer to ALR arXiv:2606.19321v1 (29), (65), (70)-(74), (B1).
"""

from check_support import require
import cmath
import math

from scipy.integrate import quad
from scipy.optimize import brentq

GSTAR = 380 * math.pi / 1017
Z_TT = 1.6
A = GSTAR  # a=g*/G_N, in units G_N = 1

def integrate(function, left=0.0, right=1.0):
    return quad(function, left, right, epsabs=2e-12, epsrel=2e-12, limit=200)[0]

def k_poly(v):
    return 15 - 6*v*v - 4*v**4

def cost_per_z(s):
    h = s/(4*A)
    def angular(v):
        d = (1-v)*(1+v)
        return k_poly(v)*math.log1p(h*d)/d
    return GSTAR/(3*math.pi)*integrate(angular)

def cut_over_zs2(s):
    return GSTAR/3*integrate(lambda v: k_poly(v)/(4*A+s*(1-v)*(1+v)))

def psi(t):
    if abs(t-1) < 1e-5:
        e = t-1
        return 1+e/2-e**2/6+e**3/12
    return t*math.log(t)/(t-1)

def log_derivative_psi(t):
    if abs(t-1) < 1e-5:
        e = t-1
        return 0.5+e/6-e**2/12+e**3/20
    return t*(t-1-math.log(t))/(t-1)**2

def H(x, log_derivative=False):
    f = log_derivative_psi if log_derivative else psi
    def angular(v):
        d = (1-v)*(1+v)
        return k_poly(v)*f(x*d/(4*A))/d
    return GSTAR/(3*math.pi)*integrate(angular)

def spacelike_H_from_two_point_flow(x):
    """Integrate the subtracted real B1 flow directly in v and q."""
    def q_integrand(q):
        g_over_q = GSTAR*q/(A+q*q)
        return g_over_q*integrate(lambda v:k_poly(v)/(4*q*q+x*(1-v)*(1+v)))
    return 2*x/(3*math.pi)*integrate(q_integrand, 0, math.inf)


def source_angle_cut_per_z(s):
    """Take the two diagrams separately, q=sqrt(s) sin(theta)/2."""
    def source(theta):
        sin_theta = math.sin(theta)
        u = (sin_theta/2)**2
        q2 = s*u
        g = GSTAR*q2/(A+q2)
        graviton = 11+8*u+56*u**2
        ghost = -6*(1-8*u+20*u**2)
        return s*g*(graviton+ghost)/(3*sin_theta)
    return integrate(source, 0, math.pi/2)

def complex_threshold_jump(t):
    y = -t-1e-10j
    w = cmath.sqrt(y)
    v = cmath.sqrt(4+y)
    return (cmath.atanh(w/v)/(w*v)).imag

def endpoint_root(function):
    return brentq(function, 0.01, 100, xtol=1e-13)

if __name__ == '__main__':
    for t in [1.0, 2.0, 3.5, 4.4, 5.0, 10.0, 100.0]:
        expected = 0.0 if t<4 else math.pi/(2*math.sqrt(t*(t-4)))
        require(math.isclose(complex_threshold_jump(t), expected, rel_tol=1e-8, abs_tol=1e-9), 'check_alr.py:84: math.isclose(complex_threshold_jump(t), expected, rel_tol=1e-8, abs_tol=1e-9)')
    for s in [1e-6, 0.01, 0.5, 1.0, 4.0, 23.0, 1024.0]:
        require(math.isclose(source_angle_cut_per_z(s), s*s*cut_over_zs2(s), rel_tol=2e-10), 'check_alr.py:86: math.isclose(source_angle_cut_per_z(s), s*s*cut_over_zs2(s), rel_tol=2e-10)')
        direct = integrate(cut_over_zs2, 0, s)/math.pi
        require(math.isclose(cost_per_z(s), direct, rel_tol=3e-10), 'check_alr.py:88: math.isclose(cost_per_z(s), direct, rel_tol=3e-10)')
    require(math.isclose(cut_over_zs2(0.0),61/60,rel_tol=3e-14), 'check_alr.py:89: math.isclose(cut_over_zs2(0.0),61/60,rel_tol=3e-14)')
    normalised = endpoint_root(lambda s: cost_per_z(s) - (1-1/Z_TT))
    any_mass = endpoint_root(lambda s: cost_per_z(s) - 1)
    pole = endpoint_root(lambda x: H(x) - 1)
    for x in [0.25, pole, 5.0]:
        require(math.isclose(spacelike_H_from_two_point_flow(x), H(x), rel_tol=5e-10), 'check_alr.py:94: math.isclose(spacelike_H_from_two_point_flow(x), H(x), rel_tol=5e-10)')
    inverse_residue_ratio = 1/H(pole, log_derivative=True)
    residue = -inverse_residue_ratio/Z_TT
    print("Source kernel branch, two-diagram integration, low-energy cut cumulative integral and direct spacelike flow checks passed.")
    print(f"g* = {GSTAR:.12f}")
    print(f"Unit-weight cut bound: s/M_Pl^2 = {normalised:.12f}, sqrt(s)/M_Pl = {math.sqrt(normalised):.12f}")
    print(f"Residue-only cut bound: s/M_Pl^2 = {any_mass:.12f}, sqrt(s)/M_Pl = {math.sqrt(any_mass):.12f}")
    print(f"Spacelike pole: z/M_Pl^2 = {pole:.12f}, sqrt(z)/M_Pl = {math.sqrt(pole):.12f}")
    print(f"Minus pole residue in units of the massless residue = {inverse_residue_ratio:.12f}")
    print(f"Pole residue in source normalisation Z={Z_TT} = {residue:.12f}")
    print(f"Cut cost through 1.2 M_Pl = {Z_TT*cost_per_z(1.2**2):.12f}")
    for z in [1.55,1.60,1.65]:
        root = endpoint_root(lambda s: cost_per_z(s)-(1-1/z))
        print(f"Z={z:.2f}, unit-mass cut crossing at {math.sqrt(root):.10f} M_Pl")

"""Independent numerical checks of ALR's printed transverse-traceless flow, G_N=1."""

from check_support import require
import math
from scipy.integrate import quad
from scipy.optimize import brentq

gstar = 380 * math.pi / 1017
ztt = 1.6

def angle_integral(fun):
    return quad(fun, 0, math.pi/2, epsabs=5e-12, epsrel=5e-12)[0]

def cut_relative(s):
    # theta parameterises the internal flow scale k = sqrt(s)*sin(theta)/2.
    def integrand(theta):
        st = math.sin(theta)
        w = st*st/4
        grav = 11 + 8*w + 56*w*w
        ghost = -6*(1 - 8*w + 20*w*w)
        return (grav + ghost)*gstar*st/(4*(gstar+s*w))
    return angle_integral(integrand)/(3*math.pi)

def cost(lo, hi):
    return quad(cut_relative, lo*lo, hi*hi, epsabs=2e-12)[0]

def spacelike_kernel(y):
    # Actual real part of the two diagrams, after removing the factor
    # g*Z*k^2/(9*pi) and dividing by y^2. Polynomials cancel through y^1.
    if y < 0.03:
        return 183/10 + y*(-471/140+y*(293/420+y*(-67/440+y*137/4004)))
    loop = math.asinh(math.sqrt(y)/2)/math.sqrt(y*(y+4))
    return (96+68*y+6*(5*y*y-56*y-64)*loop)/(y*y)

def flowed(x, log_derivative=False):
    def integrand(y):
        den = 1 + gstar*y/x
        wt = (den-1)/den**2 if log_derivative else 1/den
        return wt*spacelike_kernel(y)
    bounds = [0, .03, 1, 50, math.inf]
    return gstar*sum(quad(integrand, l, h, epsabs=2e-11, epsrel=2e-11)[0]
                     for l, h in zip(bounds, bounds[1:]))/(18*math.pi)

def main():
    for limit in [1., 1.2, 2., 3.]:
        print(f"I(0,{limit:g}) = {ztt*cost(0,limit):.11f}")
    print("I(1,3)/Z =",cost(1,3))
    for bound in [1-1/ztt,1]:
        print("Crossing frequency",brentq(lambda w:cost(0,w)-bound,.3,3))
    x = brentq(lambda x:flowed(x)-1,.1,4)
    c = 1/flowed(x,True)
    print("Spacelike pole x =",x,"frequency =",math.sqrt(x),"−Z Res =",c)
    j = angle_integral(lambda th: (5+14*math.sin(th)**2-4*math.sin(th)**4)
                 *math.sin(th)*math.log(4*gstar/math.sin(th)**2))
    a_flow = -j/(384*math.pi**2)
    a_cut = a_flow+c/(32*math.pi*x)
    print("a_C from flow, cut, and b_C =",a_flow,a_cut,61/(1920*math.pi**2))
    require(abs(ztt*cost(0,1.2)-.6734399834604)<1e-10, 'reviewer_check.py:56: abs(ztt*cost(0,1.2)-.6734399834604)<1e-10')
    require(abs(math.sqrt(x)-1.249594408266)<2e-9, 'reviewer_check.py:57: abs(math.sqrt(x)-1.249594408266)<2e-9')
    require(abs(a_cut-.003711740079)<3e-10, 'reviewer_check.py:58: abs(a_cut-.003711740079)<3e-10')

if __name__ == "__main__":
    main()

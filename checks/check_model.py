"""Check the subtracted inverse, its missing pole, and the reconstructed cut."""

from check_support import require
import mpmath as mp

mp.mp.dps = 65
pi = mp.pi

def check(label, actual, target, tol=mp.mpf("1e-43")):
    error = abs(actual - target)
    require(error < tol * max(1, abs(target)), (label, error, actual, target))
    return error

def run(d, scale, length):
    # d is the inverse residue, scale the squared-mass threshold, length r_L.
    a = pi * d / length**2
    pole = scale * mp.sinh(length)**2
    residue = -length * mp.coth(length) / d
    mass = -residue

    def continuum_du(u):
        # s = scale cosh(u)^2; this is rho(s) ds.
        real_h = d - a/pi * (u**2-pi**2/4)
        return 2*a*u*mp.tanh(u) / (pi*(real_h**2+(a*u)**2))

    def inverse(x):
        return x*(d-a/pi*mp.asinh(mp.sqrt(x/scale))**2)

    weights = [0, 1, 4, 12, mp.inf]
    cut_mass = mp.quad(continuum_du, weights)
    errors = [check("sum of residues", 1/d + cut_mass, mass),
              check("pole", inverse(pole), 0),
              check("residue", 1/mp.diff(inverse,pole), residue)]
    for multiple in ["0.03125", "0.5", "2", "100"]:
        x = mp.mpf(multiple)*pole
        integral_h = mp.quad(lambda u: mp.log1p((x/scale)/mp.cosh(u)**2), weights)
        errors.append(check("subtracted dispersion", integral_h, mp.asinh(mp.sqrt(x/scale))**2))
        kl = 1/(d*x)+mp.quad(lambda u: continuum_du(u)/(x+scale*mp.cosh(u)**2), weights)
        errors.append(check("spacelike reconstruction", kl, 1/inverse(x)-residue/(x-pole)))
    print("r_L",mp.nstr(length,12),"M/Z",mp.nstr(mass*d,12),"x_L/s0",mp.nstr(pole/scale,12),
          "maximum absolute residual",mp.nstr(max(errors),4))

if __name__ == "__main__":
    print("mpmath", mp.__version__, "precision", mp.mp.dps)
    for parameter in ["0.4", "1", "2", "4"]:
        run(mp.mpf("1.3"),mp.mpf("2.2"),mp.mpf(parameter))
    length = mp.findroot(lambda v: v*mp.coth(v)-mp.mpf("1.486"), (1,2))
    run(mp.mpf("1"),mp.mpf("1"),length)
    # Two stable poles, a zero of G, and a singular inverse measure.
    for z, m in [(1,2), (2,7), (3,9)]:
        z, m = mp.mpf(z), mp.mpf(m)
        ell = mp.mpf(5)
        t_zero = ell*z/m
        G = lambda x: z/x+(m-z)/(x+ell)
        H = lambda x: x/m+x*(ell-t_zero)/(m*(x+t_zero))
        errors = [check("two pole",G(x)*H(x),1) for x in [mp.mpf(".1"),3,40]]
        errors += [check("inverse atom",(ell-t_zero)/(m*t_zero),1/z-1/m)]
        print("two-pole weights",z,m,"maximum absolute residual",mp.nstr(max(errors),4))

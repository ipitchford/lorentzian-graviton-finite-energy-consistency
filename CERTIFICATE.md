# Finite-band certificate

Author: Anonymous. Text: CC0 1.0. Code: MIT.

The certificate concerns the printed ALR scheme (iii), with zero cutoff, zero
initial absorptive part and the fixed momentum kernels stated in the manuscript.
It does not verify source-author software or a full gravitational theory.

In Planck units the dimensionless cost on the energy band [1,3] is

    I = (380/3051) integral_0^1 K(v) phi(1-v^2,A) dv,
    K(v) = 15 - 6v^2 - 4v^4,
    A = 1520*pi/1017,
    phi(d,A) = integral_1^9 ds/(A+s*d).

Here phi(d,A) = log((A+9d)/(A+d))/d when d>0, and phi(0,A)=8/A.
K is positive and decreasing on [0,1]. The function phi decreases in d and A;
therefore phi(1-v^2,A) increases in v. On each partition cell [u,v], a lower
rectangle is K(v)phi(1-u^2,A_upper) and an upper rectangle is
K(u)phi(1-v^2,A_lower). Bounding the two factors separately remains valid even
though their product need not be monotone.

The code obtains rational pi bounds from Machin's identity
pi = 16 atan(1/5) - 4 atan(1/239), using alternating-series remainders.
The identity follows from the tangent addition formula and the angle in (0,pi/2).
For r in [1,3], put t=(r-1)/(r+1), so 0<=t<=1/2. Then

    log(r) = 2 sum_{j=0}^{39} t^(2j+1)/(2j+1) + remainder,
    0 <= remainder <= 2*(1/2)^81 / (81*(1-1/4)).

All intermediate roundings are directed integer divisions on the grid 2^-80.
The program uses exact Python integers and Fractions, without floating-point
arithmetic in the enclosure. The rectangle sum has 8192 equal cells. It yields

    11771577479402533179886054776545 / 7553910119719390437434456014848 <= I
    I <= 2943473043680697120717101943325 / 1888477529929847609358614003712

and hence the outward decimal bounds 1.558342274 < I < 1.558648699.
The pole-only capacity is 1, and the unit-mass capacity at Z=1.6 is 3/8.
The lower bound proves 1-1/I > 0.358 and 1-(3/8)/I > 0.759. These are necessary
relative reductions on this band. The manuscript's Proposition 2 separately
proves the optimal weighted absolute change for fixed finite spectral mass.

Run `python3 -B checks/certify_band.py` from this directory. Running it with
`--negative-control` deliberately replaces the comparison capacity by 2; it
must fail. That failure is also checked under `-O` by `checks/run_checks.py`.
This is an exact arithmetic certificate of a specific integral inequality,
conditional on its analytic derivation and Python's integer implementation.
It is not a proof-assistant formalization or external replication.

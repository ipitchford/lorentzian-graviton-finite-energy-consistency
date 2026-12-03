"""Plot the printed ALR truncation. Author: Anonymous. License: MIT."""
import argparse
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre

gstar = 380*np.pi/1017
leg, weights = roots_legendre(256)
w = (1+leg)/2
v = 1-w*w
weights = weights*w
d = 1-v*v
kernel = 15-6*v*v-4*v**4
def cost(e):
    return gstar/(3*np.pi)*sum(weights*kernel*np.log1p(e**2/(4*gstar)*d)/d)
def subtracted(x):
    h = x/(4*gstar)
    y = h*d
    quotient = np.ones_like(y)
    np.divide(np.log(y), y-1, where=(y!=1), out=quotient)
    return gstar*h/(3*np.pi)*sum(weights*kernel*quotient)

L = brentq(lambda x: subtracted(x)-1,1,2)
# Derivative with respect to log x via complex step.
mass_ratio = 1/(L*subtracted(L+1e-18j).imag/1e-18)
energy = np.linspace(.03,2.6,401)
costs = [cost(e) for e in energy]
inv = np.array([1-subtracted(e*e) for e in energy])
inv_plus = 1/(1/inv+mass_ratio*energy**2/(energy**2-L))
wine,teal,neutral = "#863858", "#26776f", "#68655c"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9.3,"axes.spines.top":False,
                     "axes.spines.right":False,"axes.labelcolor":"#283837",
                     "axes.edgecolor":"#566562","text.color":"#253732","savefig.transparent":False})
fig,axes = plt.subplots(1,2,figsize=(8.05,3.12))
ax=axes[0]
ax.plot(energy,costs,color=wine,lw=2.4)
for level,x,style in [(0.375,1.12641318,"--"),(1,1.98366336,":")]:
    ax.axhline(level,color=neutral,ls=style,lw=1.05)
    ax.scatter(x,level,color=wine,s=20,zorder=3)
ax.text(.06,.40,"Unit total weight",color=neutral,fontsize=8)
ax.text(.06,1.03,"Pole alone",color=neutral,fontsize=8)
ax.set(xlabel=r"Timelike energy  $\sqrt{s}/M_{\rm Pl}$",ylabel=r"Integrated absorption  $I(s)/Z$",xlim=(0,2.6),ylim=(0,1.66))
ax.set_title("A   Timelike test",loc="left",fontweight="bold",fontsize=11)
ax=axes[1]
ax.axhline(0,color=neutral,lw=.8)
ax.plot(energy,inv,color=wine,lw=2.3,label="Integrated inverse")
ax.plot(energy,inv_plus,color=teal,ls="--",lw=2,label="Inverse of positive reconstruction")
ax.scatter(np.sqrt(L),0,color=wine,s=20,zorder=3)
ax.set(xlabel=r"Spacelike momentum  $\sqrt{x}/M_{\rm Pl}$",ylabel=r"Inverse divided by $Zx$",xlim=(0,2.6),ylim=(-1.35,1.1))
ax.legend(loc="lower left",fontsize=7.3,frameon=False,handlelength=2.5)
ax.set_title("B   Spacelike test",loc="left",fontweight="bold",fontsize=11)
for ax in axes:
    ax.tick_params(direction="out",length=3)
    ax.set_xticks([0,.5,1,1.5,2,2.5])
fig.subplots_adjust(left=.095,right=.985,top=.895,bottom=.18,wspace=.36)
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output', type=Path, required=True)
output = parser.parse_args().output
if output.exists():
    raise RuntimeError('Refusing to overwrite an existing figure')
fig.savefig(output, metadata={'Author': 'Anonymous',
                            'Title': 'Finite-energy spectral consistency test',
                            'CreationDate': None, 'ModDate': None})

import matplotlib.pyplot as plt
import numpy as np
from matplotlib import cm
from matplotlib.ticker import LinearLocator

rangeOcut = range(0,400,4) # This for-loop can be used to generate 100 filtered dark-field signals for different cut-off parameter values, just place the next 21 lines of code into the for-loop.
rangeAlpha = range(1,4000,40)
with open('SNR.txt', 'r') as f:
    l = [[float(num) for num in line.split(' ')] for line in f]
l = np.asarray(l)
X,Y = np.meshgrid(rangeOcut, rangeAlpha)

fig, ax = plt.subplots(subplot_kw={"projection": "3d"})

ind = np.unravel_index(np.argmax(l, axis=None), l.shape)
ax.plot_surface(Y, X, np.transpose(l), cmap=cm.coolwarm, linewidth=3)
ax.plot([rangeAlpha[ind[1]]],[rangeOcut[ind[0]]], [np.max(l)], markerfacecolor='r', markeredgecolor='r', marker='o', markersize=10, alpha=1)
# Customize the z axis.
#ax.set_zlim(-1.01, 1.01)
ax.set_xlabel(r"$\mathrm{\alpha}$",size=24,labelpad=10)
ax.set_ylabel(r"$\mathrm{\rho}$", size=24,labelpad=10)
ax.set_zlabel(r"$\mathrm{SNR}$",size=24,labelpad=10)
ax.zaxis.set_major_locator(LinearLocator(10))
# A StrMethodFormatter is used automatically
ax.zaxis.set_major_formatter('{x:.02f}')
black_proxy = plt.Line2D([0], [0], linestyle="none", marker='o', alpha=1, markersize=10, markerfacecolor='red')

# Drawing Our Legend
ax.legend([black_proxy], [r'$\mathrm{max\; SNR=2.25}$'], numpoints=1, loc='upper left')

# Add a color bar which maps values to colors.

plt.show()












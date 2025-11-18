import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import image_IO as imIO
import sys

from PIL import Image
from scipy import ndimage
from numpy.fft import fftshift as fftshift
from numpy.fft import ifftshift as ifftshift
from numpy.fft import fft2 as fft2
from numpy.fft import ifft2 as ifft2


def main():
    D_eff, Dx_eff = imIO.load_images(Ir="D_eff.tif",Is="Dx_eff.tif", display=False)
    Dy_eff, _ = imIO.load_images(Ir="Dy_eff.tif",Is="Dx_eff.tif", display=False)

    D_eff = D_eff[750:750+256, 354:354+256]
    Dx_eff = Dx_eff[750:750+256, 354:354+256]
    Dy_eff = Dy_eff[750:750+256, 354:354+256]

    Nx = 256
    Ny = 256
    px = 13.5e-6
    py = 13.5e-6
    M = 940/600
    n_images = 15
    d = 0.340

    m = np.fft.fftfreq(Ny, d=py) # spatial frequencies relating to "rows" in real space
    n = np.fft.fftfreq(Nx, d=px) # spatial frequencies relating to "columns" in real space
    ky = (2*np.pi*m) # defined by row direction
    kx = (2*np.pi*n) # defined by column direction
    rho =1e-12
    reg = 0.0001
    den = 1j * kx - ky
    den[den == 0] = 1
    first_term = np.exp(-rho * (kx**2 + ky**2)) * fftshift(fft2(D_eff))
    second_term = (1 - np.exp(-rho * (kx**2 + ky**2)))/den * fftshift(fft2(Dx_eff + 1j * Dy_eff))
    D_eff_TRUE = ifft2(ifftshift(first_term + second_term))

    im = Image.fromarray(ifft2(ifftshift(second_term)).real)
    im.save("D_eff_TRUE.tif")





if __name__ == '__main__':
    main()
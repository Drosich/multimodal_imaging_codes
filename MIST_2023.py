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
    Nx = 2048
    Ny = 2048
    px = 13.5e-6
    py = 13.5e-6
    M = 940/600
    n_images = 16
    d = 0.340
    I_R = np.zeros((n_images, Ny, Nx))
    I_S = np.zeros((n_images, Ny, Nx))

    for i in range(0,n_images):
        I_R[i,:,:], I_S[i,:,:] = imIO.load_images(Ir=r"D:\MASTER\SEGUNDO CUATRIMESTRE\TFM\Paper\PAPEROPTICA2023\Lija\Solo lija\meanSpeckleImage_"+str(i)+r".tif", Is=r"D:\MASTER\SEGUNDO CUATRIMESTRE\TFM\Paper\PAPEROPTICA2023\Lija\Lija+obj\meanSampleImages_"+str(i)+r".tif", display=False)
    
    LHS = np.zeros((n_images, Ny, Nx))    
    RHS = np.zeros((n_images, 4, Ny, Nx))
    
    for i in range(0,n_images):
        dx_Ir, dy_Ir = np.gradient(I_R[i,:,:])
        d2_Ir = ndimage.laplace(I_R[i,:,:])
        LHS[i,:,:] = (1/d) * (I_R[i,:,:] - I_S[i,:,:])
        RHS[i,:,:,:] = [I_S[i,:,:], -d2_Ir, -2*dx_Ir, -2*dy_Ir] 

    sol = np.zeros((4, Ny, Nx))
    for i in range(0,Ny):
        for j in range(0,Nx):
            A = RHS[:,:,i,j]
            b = LHS[:,i,j]

            Q,R = np.linalg.qr(A)
            Rinv_times_QT = np.matmul(np.linalg.inv(R), Q.transpose())
            sol[:,i,j] = np.matmul(Rinv_times_QT, b)

    phase_laplacian = sol[0,:,:]
    D_eff = sol[1,:,:]
    Dy_eff = sol[2,:,:]
    Dx_eff = sol[3,:,:]

    dfx = 1 / (Nx * (px/M))
    dfy = 1 / (Ny * (py/M))
    ky, kx = np.meshgrid((np.arange(0, Nx) - np.floor(Nx / 2) - 1) * dfx, (np.arange(0, Ny) - np.floor(Ny / 2) - 1) * dfy)
    rho = 1e-9

    first_term = np.exp(-rho * (kx**2 + ky**2)) * fftshift(fft2(D_eff))
    second_term = (1 - np.exp(-rho * (kx**2 + ky**2)))/(1j * kx - ky + 1) * fftshift(fft2(Dx_eff + 1j * Dy_eff))
    D_eff_TRUE = ifft2(ifftshift(first_term + second_term))

    im = Image.fromarray(D_eff_TRUE.real)
    im.save("D_eff_TRUE.tif")
    try:
        print("Saving result to results folder.")
        im = Image.fromarray(phase_laplacian)
        im.save("phase_laplacian.tif")
        im = Image.fromarray(D_eff)
        im.save("D_eff.tif")
        im = Image.fromarray(Dx_eff)
        im.save("Dx_eff.tif")
        im = Image.fromarray(Dy_eff)
        im.save("Dy_eff.tif")
    except:
        sys.exit("Unable to save results. Exiting.")


if __name__ == '__main__':
    main()







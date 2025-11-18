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
    n_images = 16
    delta = 0.340
    w_number = 2*np.pi/1.3240663763273547e-10
    I_R = np.zeros((n_images, Ny, Nx))
    I_S = np.zeros((n_images, Ny, Nx))

    for i in range(0,n_images):
        I_R[i,:,:], I_S[i,:,:] = imIO.load_images(Ir=r"D:\MASTER\SEGUNDO CUATRIMESTRE\TFM\Paper\PAPEROPTICA2023\Lija\Solo lija\meanSpeckleImage_"+str(i)+r".tif", Is=r"D:\MASTER\SEGUNDO CUATRIMESTRE\TFM\Paper\PAPEROPTICA2023\Lija\Lija+obj\meanSampleImages_"+str(i)+r".tif", display=False)
    
    LHS = np.zeros((n_images, Ny, Nx))    
    RHS = np.zeros((n_images, 2, Ny, Nx))
    
    for i in range(0,n_images):
        lapl_Ir = ndimage.laplace(I_R[i,:,:])
        LHS[i,:,:] = I_R[i,:,:] - I_S[i,:,:]
        RHS[i,:,:,:] = [(delta/w_number)*I_S[i,:,:], -delta*lapl_Ir] 

    sol = np.zeros((2, Ny, Nx))
    for i in range(0,Ny):
        for j in range(0,Nx):
            A = RHS[:,:,i,j]
            b = LHS[:,i,j]

            Q,R = np.linalg.qr(A)
            Rinv_times_QT = np.matmul(np.linalg.inv(R), Q.transpose())
            sol[:,i,j] = np.matmul(Rinv_times_QT, b)

    lapl_phase = sol[0,:,:]
    D_eff = sol[1,:,:]

    try:
        print("Saving result to results folder.")
        im = Image.fromarray(lapl_phase)
        im.save("lapl_phase_SVF.tif")
        im = Image.fromarray(D_eff)
        im.save("D_eff_SVF.tif")

    except:
        sys.exit("Unable to save results. Exiting.")


if __name__ == '__main__':
    main()







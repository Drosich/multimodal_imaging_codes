import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import image_IO as imIO
import sys

from PIL import Image

def main():
    Nx = 2048
    Ny = 2048
    n_images = 15
    I_R = np.zeros((n_images, Ny, Nx))
    I_S = np.zeros((n_images, Ny, Nx))

    for i in range(0,n_images):
        I_R[i,:,:], I_S[i,:,:] = imIO.load_images(Ir=r"D:\MASTER\SEGUNDO CUATRIMESTRE\TFM\Paper\IMGS Adri\meanSpeckleImagesNorm_"+str(i)+r".tif", Is=r"D:\MASTER\SEGUNDO CUATRIMESTRE\TFM\Paper\IMGS Adri\meanSampleImagesNorm_"+str(i)+r".tif", display=False)
    
    LHS = np.zeros((n_images, Nx, Ny))    
    RHS = np.zeros((n_images, 3, Nx, Ny))
    
    for i in range(0,n_images):
        dy_Ir, dx_Ir = np.gradient(I_R[i,:,:])
        LHS[i,:,:] = I_R[i,:,:]
        RHS[i,:,:,:] = [I_S[i,:,:], dy_Ir, dx_Ir] 

    sol = np.zeros((3, Ny, Nx))
    for i in range(0,Ny):
        for j in range(0,Nx):
            A = RHS[:,:,i,j]
            b = LHS[:,i,j]

            Q,R = np.linalg.qr(A)
            Rinv_times_QT = np.matmul(np.linalg.inv(R), Q.transpose())
            sol[:,i,j] = np.matmul(Rinv_times_QT, b)

    I_obj = 1/sol[0,:,:]
    Dx = sol[1,:,:]
    Dy = sol[2,:,:]

    try:
        print("Saving result to results folder.")
        im = Image.fromarray(I_obj)
        im.save("I_obj.tif")
        im = Image.fromarray(Dx)
        im.save("Dx.tif")
        im = Image.fromarray(Dy)
        im.save("Dy.tif")

    except:
        sys.exit("Unable to save results. Exiting.")


if __name__ == '__main__':
    main()







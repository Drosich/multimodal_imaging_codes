import numpy as np
import image_IO as imIO
import matplotlib.pyplot as plt
import math
import pandas as pd

from PIL import Image
from sklearn.metrics import mean_squared_error 

def main():
    exp, _ = imIO.load_images(Ir=r"D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\SM_EA_740.tif", Is=r"D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\AM_EA_740.tif", display=False)
    exp = 1000.*np.mean(exp[532:(532+100),:], axis=0) #Averaging 100 lines in the middle of the image 

    #exp = exp[:,0]

    d_real = 0.71
    #Calculate the middle position of the fibre
    #This has to be tweaked manually...
    
    #################### SDD = 740 ###################
    #Fibre 1 SDD = 740
    #x_left = 7.37 - d_real/2
    #x_right = 7.37 + d_real/2

    #Fibre 2 SDD = 740
    #x_left = 11.675 - d_real/2
    #x_right = 11.675 + d_real/2

    #Fibre 3 SDD = 740
    #x_left = 15.376 - d_real/2
    #x_right = 15.376 + d_real/2
    
    #Fibre 1 SDD = 740 SPECKLE
    #x_left = 4.977 - d_real/2
    #x_right = 4.977 + d_real/2

    #Fibre 2 SDD = 740 SPECKLE
    #x_left = 9.257 - d_real/2
    #x_right = 9.257 + d_real/2

    #Fibre 3 SDD = 740 SPECKLE
    x_left = 12.936 - d_real/2
    x_right = 12.936 + d_real/2
    #x_left = 13.016 - d_real/2
    #x_right = 13.016 + d_real/2 #Hay dos porqe he visto un pequeño desalineamiento
    
    #################### SDD = 840 ###################
    #Fibre 1 SDD = 840
    #x_left = 5.986 - d_real/2
    #x_right = 5.986 + d_real/2

    #Fibre 2 SDD = 840
    #x_left = 10.271 - d_real/2
    #x_right = 10.271 + d_real/2

    #Fibre 3 SDD = 840
    #x_left = 13.99 - d_real/2
    #x_right = 13.99 + d_real/2
    
    #Fibre 1 SDD = 840 SPECKLE
    #x_left = 3.909 - d_real/2
    #x_right = 3.909 + d_real/2

    #Fibre 2 SDD = 840 SPECKLE
    #x_left = 8.128 - d_real/2
    #x_right = 8.128 + d_real/2
    #x_left = 8.194 - d_real/2
    #x_right = 8.194 + d_real/2

    #Fibre 3 SDD = 840 SPECKLE
    #x_left = 11.832 - d_real/2
    #x_right = 11.832 + d_real/2
    #x_left = 11.908 - d_real/2
    #x_right = 11.908 + d_real/2

    #################### SDD = 940 ###################
    #Fibre 1 SDD = 940
    #x_left = 4.91 - d_real/2
    #x_right = 4.91 + d_real/2

    #Fibre 2 SDD = 940
    #x_left = 9.156 - d_real/2
    #x_right = 9.156 + d_real/2

    #Fibre 3 SDD = 940
    #x_left = 12.842 - d_real/2
    #x_right = 12.842 + d_real/2
    
    #Fibre 1 SDD = 940 SPECKLE
    #x_left = 3.026 - d_real/2
    #x_right = 3.026 + d_real/2

    #Fibre 2 SDD = 940 SPECKLE
    #x_left = 7.251 - d_real/2
    #x_right = 7.251 + d_real/2

    #Fibre 3 SDD = 940 SPECKLE
    #x_left = 10.94 - d_real/2
    #x_right = 10.94 + d_real/2
    #x_left = 11.016 - d_real/2
    #x_right = 11.016 + d_real/2

    x_mid = x_left + (x_right - x_left)/2

    #X axis. Care with the magnification factor
    M = 740/600
    x_axis_fibra1 =  np.linspace(0,len(exp), len(exp))*13.5e-3/M
    x_axis_fibra1_teo = x_axis_fibra1

    
    teo = d_real*np.sqrt(1-((x_axis_fibra1_teo-x_mid)/(d_real/M))**2)

    dif = teo-exp
    mask = np.isnan(dif)
    dif = np.delete(dif, mask)

    mse = np.sum((dif)**2)/len(dif) 

    print(mse)
    plt.plot(x_axis_fibra1, exp)
    plt.plot(x_axis_fibra1_teo, teo)
    plt.show()












if __name__ == '__main__':
    main()

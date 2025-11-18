import image_IO as imIO
import numpy as np
import matplotlib.pyplot as plt
import tkinter as tk
import sys

from PIL import Image
from tkinter import filedialog
from phase_reconstruction import TIE_homogeneous_sample_no_speckle as TIE_PBI
from phase_reconstruction import TIE_homogeneous_sample_with_speckle as TIE_SBI
from phase_reconstruction import TIE_homogeneous_sample_no_speckle_multi as TIE_PBI_MULTI
from phase_reconstruction import TIE_Arhatari as TIE_PBI_ARH

"""
    This calculates a single reconstruction. Either SBI or PBI.
"""
def main():
    root = tk.Tk()
    root.withdraw()

    #Parameters
    px = py = 13.5e-6
    M = (800/600)
    R2 = 0.200
    sigma = 20e-6
    
    #TODO PROMEDIO CON SPECKLE
    wlength = 1.2110579183676078e-10
    mu = 344.20924588576634
    beta = 3.83213687197629e-09
    delta = 2.64906473854553e-06

    #TODO PROMEDIO SIN SPECKLE
    #wlength = 1.341306002243095e-10
    #mu = 524.5502873678978
    #beta = 7.707751225991542e-09
    #delta = 3.330473954213544e-06  

    #E PROMEDIO CON SPECKLE
    #wlength = 1.2110579183676078e-10
    #mu = 204.83387406020154
    #beta = 1.70335146E-09
    #delta =  1.90408844E-06
    
    #E PROMEDIO SIN SPECKLE
    #wlength = 1.341306002243095e-10
    #mu = 239.6337841272016
    #beta = 2.55779686E-09
    #delta = 2.33539367E-06

    #multi material
    #wlength = 1.341306002243095e-10

    ##PA
    #delta_PLA = 3.4904624353021143e-06
    #beta_PLA = 1.1394165248318952e-08
    #mu_PLA = 775.4808732523528

    #delta_HIPS = 3.0087793160264256e-06
    #beta_HIPS = 5.476203051238703e-09
    #mu_HIPS = 372.2145546208901

    ##EA
    #delta_PLA = 0.000000386755829#2.5521349E-06
    #beta_PLA = 0.00000000042571649#3.94000921E-09
    #mu_PLA = 7.3314777390E+01
    #(4*np.pi/wlength)*beta_PLA


    #delta_HIPS = 2.2192246E-06
    #beta_HIPS = 1.90347893E-09
    #mu_HIPS = (4*np.pi/wlength)*beta_HIPS
		


    #delta = -3.2086336e-7
    #beta = -1.695171e-9
    #mu = -185.3724
    #mu_bg = 357.147
    #print(np.exp(-mu_bg*10e-3))


    print("Select image(s)")
    file_path = filedialog.askopenfilenames(filetypes=[('TIFF files', '*.tif')])
    if len(file_path) == 1:
        print("One image selected. Performing PBI reconstruction.")
        Is,Iin = imIO.load_images(Ir=file_path[0], Is=r'D:\MASTER\SEGUNDO CUATRIMESTRE\TFM\Paper\MAMA\OB_objeto\OB_CERCA_AVG.tif', display=False) 
        THICKNESS,_,_,_ = TIE_PBI_ARH(Is=Is, Iin=1, mu=mu, M=M, delta=delta, beta=beta, wlength=wlength, R2=R2, px=px, py=py, sigma=sigma)
    elif len(file_path) == 0 or len(file_path) > 2:
        sys.exit("Invalid number of images selected. Exiting.")
    else:
        Is,Ir = imIO.load_images(Ir=file_path[0], Is=file_path[1], display=False) 
        THICKNESS,_,_,_ = TIE_SBI(Is=Is, Ir=Ir, mu=mu, M=M, delta=delta, beta=beta, wlength=wlength, R2=R2, px=px, py=py, sigma=sigma)
        print("Two images selected. Performing SBI reconstrucion.")

    try:
        print("Saving result to results folder.")
        im = Image.fromarray(THICKNESS)
        im.save("D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras/SM_PA_800.tif")
    except:
        sys.exit("Unable to save results. Exiting.")

    profile = np.mean(THICKNESS[532:(532+100),:], axis = 0)
    x_axis = np.linspace(0,len(profile), len(profile))*13.5e-3/1.4
    print(np.shape(x_axis))
    plt.plot(x_axis, profile)
    plt.show()
    

if __name__ == '__main__':
    main()








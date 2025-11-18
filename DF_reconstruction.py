import numpy as np
import image_IO as imIO
import tkinter as tk
import sys
import imageio as im

from DIC_SBIPY import calc_DarkField_XST as DF
from DIC_SBIPY import calc_Transmission_XST as T
from PIL import Image
from tkinter import filedialog



print("Select image(s)")
file_path = filedialog.askopenfilenames(filetypes=[('TIFF files', '*.tif')])

if len(file_path) == 1:
    print("One image selected. Performing \"digital\" dark-field. Currently, this does nothing.")
elif len(file_path) == 0 or len(file_path) > 2:
    sys.exit("Invalid number of images selected. Exiting.")
else:
    print("Two images selected. Performing SBI dark-field.")
    if "dif" in file_path[0]:
        Ir = file_path[0]
        Is = file_path[1]
    elif "samp" in file_path[0]:
        Ir = file_path[1]
        Is = file_path[0]
    else:
        Ir = file_path[1]
        Is = file_path[0]
    #Ir = np.array(Image.open(r"D:\MASTER\SEGUNDO CUATRIMESTRE\TFM\Paper\PAPEROPTICA2023\Febrero270224\Febrero270224\IMGS_740_DIF3 CAPAS 600\NORMALIZADAS SIN OUTLIERS\speckle_0.tif"))
    #Is = np.array(Image.open(r"D:\MASTER\SEGUNDO CUATRIMESTRE\TFM\Paper\PAPEROPTICA2023\Febrero270224\Febrero270224\IMGS_740_DIF3 CAPAS 600\NORMALIZADAS SIN OUTLIERS\sample_0.tif"))
    Ir, Is = imIO.load_images(Ir=Ir, Is=Is, display=False)
    T = T(Ir=Ir, Is=Is, ROI_X=0, ROI_Y=0, win=2)#ROI_width=1515, ROI_height=1900

try:
    print("Saving result to results folder.")
    im = Image.fromarray(T)
    im.save(r"D:\MASTER\SEGUNDO CUATRIMESTRE\TFM\Paper\PAPEROPTICA2023\Febrero270224\Febrero270224\IMGS_940_DIF3 CAPAS 600\NORMALIZADAS_noOL_OK\T_5x5_XST.tif")

except:
    sys.exit("Unable to save results. Exiting.")






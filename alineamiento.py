import numpy as np
import matplotlib.pyplot as plt
import image_IO as imIO

from PIL import Image
from numpy.fft import fftshift, ifftshift, fft2, ifft2

################################################################
#   Código simple para alinear imágenes de speckle + muestra   #
#   con su correspondiente speckle.                            #
#   Carga las imágenes, y vas cambiando dispX y dispY hasta    #
#   que las franjas en la transformada de Fourier desparecen   #
################################################################

if __name__ == "__main__":
    ################### IMPORT IMAGES ###################
    Is_path = r"D:\MASTER\SEGUNDO CUATRIMESTRE\TFM\Paper\Noviembre2023_4\DATA NORM\meanSampleImage_14.tif"
    Ir_path = r"D:\MASTER\SEGUNDO CUATRIMESTRE\TFM\Paper\Noviembre2023_4\DATA NORM\meanSpeckleImage_14.tif"
    Ir1, Is1 = imIO.load_images(Ir=Ir_path, Is=Is_path, display=False)
    ################### IMPORT IMAGES ###################

    dispY = 1
    dispX = 0
    Ir1_alin = Ir1[36 : 340, 316 : 472]
    Is1_alin = Is1[(36 + dispY) : (340 + dispY), (316 + dispX) : (472 + dispX)]

    fft_resta = fftshift(fft2(Is1_alin - Ir1_alin))
    plt.imshow(np.log10(abs(fft_resta.real)))
    plt.show()

    Is1 = Is1[20 : 2038, 20 : 2038]
    Ir1 = Ir1[(20 + dispY) : (2038 + dispY), (20 + dispX) : (2038 + dispX)]

    im = Image.fromarray(Is1)
    im.save(r"D:\MASTER\SEGUNDO CUATRIMESTRE\TFM\Paper\Noviembre2023_4\DATA ALIGNED\meanSampleImage_14.tif")
    im = Image.fromarray(Ir1)
    im.save(r"D:\MASTER\SEGUNDO CUATRIMESTRE\TFM\Paper\Noviembre2023_4\DATA ALIGNED\meanSpeckleImage_14.tif")

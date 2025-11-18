import numpy as np
import image_IO as imIO

from PIL import Image

def main():
    cuad_1, cuad_2 = imIO.load_images(Ir=r"D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\MAMA_FINAL\cuadrante1.tif", Is=r"D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\MAMA_FINAL\cuadrante2.tif", display=False)
    cuad_3, cuad_4 = imIO.load_images(Ir=r"D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\MAMA_FINAL\cuadrante3.tif", Is=r"D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\MAMA_FINAL\cuadrante4.tif", display=False)

    im = np.zeros((2048, 2048))
    im[:1024,:1024] = cuad_1
    im[:1024,1024:] = cuad_2
    im[1024:,:1024] = cuad_3
    im[1024:,1024:] = cuad_4
    im = Image.fromarray(im)
    im.save(r"D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\MAMA_FINAL\mama_completa.tif")
    
if __name__ == '__main__':
    main()


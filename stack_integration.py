import numpy as np
import image_IO as imIO
from scipy import integrate
from PIL import Image
import pandas as pd

def main():

    start = 459
    end = 1499
    nImages = end - start
    Nx = 512
    Ny = 512
    
    df = pd.read_excel(r'D:\TRABAJO UCM\SPECKLE-BASED IMAGING\datosPTFEyNylon.xlsx')
    spectrum = df['fluenceatenuado'][start:end]
    energies = df['Energia/eV'][start:end]
    normalization = integrate.trapezoid(spectrum,energies)
    stack = np.zeros((nImages, Ny, Nx))

    points = [0,512,1024,1536,2048]
    for j in range(1,5):
        print(points[j], points[j-1])
        for id, i in enumerate(range(start, end), 0):
            print(id)
            I, _ = imIO.load_images(Ir=r"D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\MAMA_FINAL\mama_1000_rev_"+str(i)+r".tif", Is=r"D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\PM_TA_740\PM_TA_740_0.tif", display=False)
            I = I[1536:,points[j-1]:points[j]]#1536
            #I = I[1024:(1024+512),(1024+512):]#2
            #I = I[(1024+512):,1024:(1024+512)]#3
            #I = I[(1024+512):,(1024+512):]#4
            stack[id,:,:] = I
        im = Image.fromarray(integrate.trapezoid(stack,energies, axis=0)/normalization)
        im.save(f"D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\MAMA_FINAL\mama_rec_test_{j+12}.tif")
    

if __name__ == '__main__':
    main()
import multiprocessing as mp
import numpy as np
import time
from phase_reconstruction import TIE_Arhatari as TIE_ARH
from phase_reconstruction import TIE_homogeneous_sample_no_speckle as TIE
from phase_reconstruction import TIE_homogeneous_sample_with_speckle as TIE_SBI
from phase_reconstruction import TIE_homogeneous_sample_no_speckle_multi as TIE_M
import pandas as pd
import image_IO as imIO
import matplotlib.pyplot as plt
from scipy import integrate
from PIL import Image
import sys

def calc_T_max(i, Is, Ir, espectro, mu_bg, mu, delta, beta, wlength):
    #try:
    #    T_WS,PHASE,_,_ = TIE_SBI(Is=Is, Ir=Ir, mu=mu, M=(800/600), delta=delta, beta=beta, wlength=wlength, R2=0.2, px=13.5e-6, py=13.5e-6, sigma=20e-6)
        #T_WS,PHASE,_,_ = TIE(Is=Is, Iin=1, mu=mu, M=1000/600, delta=delta, beta=beta, wlength=wlength, R2=0.400, px=13.5e-6, py=13.5e-6, sigma=20e-6)
    #except:
    #    sys.exit("Error while processing ", i)
    T_NS,_,_,_ = TIE_M(mu_bg=mu_bg, Is=Is, Iin=1, M=(800/600), R2=0.200, mu=mu, delta=delta, beta=beta, wlength=wlength, px=13.5e-6, py=13.5e-6, sigma=20e-6)
    #profile_WS = 1000*np.mean(T_WS[532:(532+100),:], axis=0)
    #profile_WS = 1000*T_WS[532:(532+100),:]
    #profile_WS = 1000*np.mean(T_WS[735:(735+100),:], axis=0)
    #profile_WS = profile_WS - np.min(profile_WS)
    #espesores_NS = profile_NS
    #espesores_WS = profile_WS
    im = Image.fromarray(espectro*T_NS)
    im.save(r"D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\MAMA_FINAL\mama_1000_rev_"+str(i)+r".tif")
    print(i)
    return i#, espesores_WS

def get_result(result):
    global results
    results.append(result)

if __name__ == '__main__':

    df = pd.read_excel(r'D:\TRABAJO UCM\SPECKLE-BASED IMAGING\datosPTFEyNylon.xlsx')
    h = 4.125e-15
    c = 3e8
    spectrum = df['fluenceatenuado'][0:1499]
    lambdas = df['lambda/m'][0:1499]
    energies = df['Energia/eV'][0:1499]
    mus = df['mu(multi)'][0:1499]
    deltas = df['delta(multi)'][0:1499]
    betas = df['beta(multi)'][0:1499]
    mu_bg = df['mu(hips)'][0:1499]


    Is_path = r"D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\MAMA_FINAL\mama_filt_interp.tif"
    Ir_path = r"D:\MASTER\SEGUNDO CUATRIMESTRE\TFM\Paper\mayo2023\CORREGIDOS\specklePos3_alineada.tif"
    Ir1, Is1 = imIO.load_images(Ir=Ir_path, Is=Is_path, display=False)
    #I_NS = r"D:\MASTER\SEGUNDO CUATRIMESTRE\TFM\Paper\MAMA\proyecciones\MAMA_FILTRADA.tif"
    #I_NS = r"D:\MASTER\SEGUNDO CUATRIMESTRE\TFM\Paper\mayo2023\CORREGIDOS\soloMuestraPos1_nylon.tif"
    #I_NS, _ = imIO.load_images(Ir=I_NS, Is=r'D:\MASTER\SEGUNDO CUATRIMESTRE\TFM\Paper\MAMA\OB_objeto\OB_CERCA_AVG.tif', display=False)
    params = [Is1, Ir1, spectrum, mu_bg, mus, deltas, betas, lambdas]

    ts = time.time()
    pool = mp.Pool(6)
    results = []
    print(mus.shape[0])
    for i in range(mus.shape[0]):
        pool.apply_async(calc_T_max, args=(i, params[0], params[1], params[2][i], params[3][i], params[4][i], params[5][i], params[6][i], params[7][i]), callback=get_result)
    pool.close()
    pool.join() 
    
    results.sort(key=lambda x: x[0])
  
    #print(results[0][1])
    #profiles = np.zeros((len(results), 1292))

    #weighted_images = np.zeros((1499,100,1648))
    #for i in range(mus.shape[0]):
    #    weighted_images[i,:,:] = results[i][1]*spectrum[i]

    #try:
    #    print("Saving result to results folder.")
    #    im = Image.fromarray(integrate.trapezoid(weighted_images,energies, axis=0)/integrate.trapezoid(spectrum,energies))
    #    im.save("D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\SM_TA_800.tif")
    #except:
    #    sys.exit("Unable to save results. Exiting.")

    #plt.plot(integrate.trapezoid(weighted_images,energies, axis=0)/integrate.trapezoid(spectrum,energies))
    #plt.show()

    

    print("Time in parallel: ", time.time() - ts)
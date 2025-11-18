import numpy as np
import matplotlib.pyplot as plt
import matplotlib.lines as mlines
from matplotlib.legend_handler import HandlerTuple
from matplotlib.legend import Legend
import pandas as pd
import image_IO as imIO


def main():
    #figura3()
    #figura4()
    #figura4_bis()
    #figura4_bisbis()
    #figura5()
    #figura6()
    figura7()
    #profiles()
    #figuraCongreso()
    #figura8()
    #figura8_bis()
    #figura_rev_740()
    #figura_rev_840()
    #figura_rev_940()

def figura8_bisbis():
    T = {'PAGANIN TODO MEDIA':[0.4407, 0.3429, 0.2974], 'SPECKLE TODO MEDIA':[0.525, 0.411, 0.357], 'ARHATARI TODO MEDIA': [0.589, 0.47, 0.41],
         'PAGANIN E MEDIA': [0.529, 0.414, 0.359], 'SPECKLE E MEDIA':[0.4296, 0.3331, 0.2922], 'ARHATARI E MEDIA': [0.704, 0.566, 0.493],
         'PAGANIN PERFIL MEDIO':[1.174, 0.921, 0.798], 'SPECKLE PERFIL PROMEDIO': [0.9, 0.704, 0.614], 'ARHATARI PERFIL PROMEDIO':[1.565, 1.262, 1.1]}
    T = pd.DataFrame(T)
    print(T)
    plt.axhline(y=0.81/1.02, color='r', linestyle='--')
    plt.axhline(y=0.71/1.02, color='b', linestyle='--')
    plt.axhline(y=0.71/0.81, color='g', linestyle='--')
    labels = ['PM Avg. Param.', 'SP Avg. Param.','AM Avg. Param.','PM Avg. En.','SP Avg. En.','AM Avg. En','PM Avg. Profile','SP Avg. Profile','AM Avg. Profile']
    for i in range(0,9):
        plt.plot(labels[i],T.iloc[1,i]/T.iloc[0,i], color='r', marker='o')
        plt.plot(labels[i],T.iloc[2,i]/T.iloc[0,i], color='b', marker='^')
        plt.plot(labels[i],T.iloc[2,i]/T.iloc[1,i], color='g', marker='s')
    red_circle = mlines.Line2D([], [], color='r', marker='o', linestyle='None',
                          markersize=14, label='Fibre 2 / Fibre 1')
    blue_triangle = mlines.Line2D([], [], color='blue', marker='^', linestyle='None',
                          markersize=14, label='Fibre 3 / Fibre 1')
    green_square = mlines.Line2D([], [], color='green', marker='s', linestyle='None',
                          markersize=14, label='Fibre 3 / Fibre 2')
    leg = plt.legend(handles=[red_circle, blue_triangle, green_square], fontsize=20, framealpha=0.1)
    for text in leg.get_texts():
        text.set_alpha(0.1)
    plt.xlabel(r'Method', fontsize=20, x=0.5,y=0)
    plt.ylabel(r'$T$ (mm)', fontsize=20)
    plt.show()

def figura8_bis():
    T = {'PAGANIN TODO MEDIA':[0.409, 0.3356, 0.2888], 'SPECKLE TODO MEDIA':[0.4919, 0.4144, 0.3508], 'ARHATARI TODO MEDIA': [0.765, 0.647, 0.56],
         'PAGANIN E MEDIA': [0.482, 0.403, 0.345], 'SPECKLE E MEDIA':[0.3999, 0.3364, 0.2823], 'ARHATARI E MEDIA': [0.902, 0.78, 0.673],
         'PAGANIN PERFIL MEDIO':[1.078, 0.896, 0.767], 'SPECKLE PERFIL PROMEDIO': [0.844, 0.624, 0.55], 'ARHATARI PERFIL PROMEDIO':[2.054, 1.735, 1.49]}
    T = pd.DataFrame(T)
    print(T)
    plt.axhline(y=0.81/1.02, color='r', linestyle='--')
    plt.axhline(y=0.71/1.02, color='b', linestyle='--')
    plt.axhline(y=0.71/0.81, color='g', linestyle='--')
    labels = ['PM Avg. Param.', 'SP Avg. Param.','AM Avg. Param.','PM Avg. En.','SP Avg. En.','AM Avg. En','PM Avg. Profile','SP Avg. Profile','AM Avg. Profile']
    for i in range(0,9):
        plt.plot(labels[i],T.iloc[1,i]/T.iloc[0,i], color='r', marker='o')
        plt.plot(labels[i],T.iloc[2,i]/T.iloc[0,i], color='b', marker='^')
        plt.plot(labels[i],T.iloc[2,i]/T.iloc[1,i], color='g', marker='s')
    red_circle = mlines.Line2D([], [], color='r', marker='o', linestyle='None',
                          markersize=14, label='Fibre 2 / Fibre 1')
    blue_triangle = mlines.Line2D([], [], color='blue', marker='^', linestyle='None',
                          markersize=14, label='Fibre 3 / Fibre 1')
    green_square = mlines.Line2D([], [], color='green', marker='s', linestyle='None',
                          markersize=14, label='Fibre 3 / Fibre 2')
    leg = plt.legend(handles=[red_circle, blue_triangle, green_square], fontsize=20, framealpha=0.1)
    for text in leg.get_texts():
        text.set_alpha(0.1)
    plt.xlabel(r'Method', fontsize=20, x=0.5,y=0)
    plt.ylabel(r'$T$ (mm)', fontsize=20)
    plt.show()

def figura8():
    T = {'PAGANIN TODO MEDIA':[0.3849, 0.3113, 0.2698], 'SPECKLE TODO MEDIA':[0.475, 0.3639, 0.3241], 'ARHATARI TODO MEDIA': [0.846, 0.697, 0.602],
         'PAGANIN E MEDIA': [0.463, 0.375, 0.322], 'SPECKLE E MEDIA':[0.3836, 0.2951, 0.2636], 'ARHATARI E MEDIA': [1.015, 0.838, 0.726],
         'PAGANIN PERFIL MEDIO':[1.03, 0.835, 0.719], 'SPECKLE PERFIL PROMEDIO': [0.813, 0.624, 0.55], 'ARHATARI PERFIL PROMEDIO':[2.265, 1.854, 1.6]}
    T = pd.DataFrame(T)
    print(T)
    plt.axhline(y=0.81/1.02, color='r', linestyle='--')
    plt.axhline(y=0.71/1.02, color='b', linestyle='--')
    plt.axhline(y=0.71/0.81, color='g', linestyle='--')
    labels = ['PM Avg. Param.', 'SP Avg. Param.','AM Avg. Param.','PM Avg. En.','SP Avg. En.','AM Avg. En','PM Avg. Profile','SP Avg. Profile','AM Avg. Profile']
    for i in range(0,9):
        plt.plot(labels[i],T.iloc[1,i]/T.iloc[0,i], color='r', marker='o')
        plt.plot(labels[i],T.iloc[2,i]/T.iloc[0,i], color='b', marker='^')
        plt.plot(labels[i],T.iloc[2,i]/T.iloc[1,i], color='g', marker='s')
    red_circle = mlines.Line2D([], [], color='r', marker='o', linestyle='None',
                          markersize=14, label='Fibre 1 / Fibre 2')
    blue_triangle = mlines.Line2D([], [], color='blue', marker='^', linestyle='None',
                          markersize=14, label='Fibre 1 / Fibre 3')
    green_square = mlines.Line2D([], [], color='green', marker='s', linestyle='None',
                          markersize=14, label='Fibre 3 / Fibre 2')
    leg = plt.legend(handles=[red_circle, blue_triangle, green_square], fontsize=20, framealpha=0.1)
    for text in leg.get_texts():
        text.set_alpha(0.1)
    plt.xlabel(r'Method', fontsize=20, x=0.5,y=0)
    plt.ylabel(r'$T$ (mm)', fontsize=20)
    plt.show()

def figuraCongreso():

    df = pd.read_excel(r'D:\TRABAJO UCM\SPECKLE-BASED IMAGING\datosPTFEyNylon.xlsx')

    plt.style.use('classic')
    spectrum = df['fluenceatenuado'][0:1499]
    energies = df['Energia/eV'][0:1499]
    energies /= 1000
     
    plt.plot(energies, spectrum, linewidth=2)
    plt.axvline(10.286, linestyle='--', color='r', linewidth=2)
    plt.xlim([energies[0], energies[1498]])
    plt.xticks(fontsize=24)
    plt.yticks(fontsize=24)
    plt.xlabel(r'$\mathrm{E \;[keV]}$', fontsize=32, loc='right')
    plt.ylabel(r'$\mathrm{D [mm^{-2}mAs^{-1}]}$', fontsize=32, loc='top')
    plt.ticklabel_format(axis='y',style='scientific',scilimits=(0,0))
    plt.legend([r'$\mathrm{Spectrum}$', r"$\mathrm{\overline{E} = 10.3\; keV}$"], fontsize=32)
    plt.grid(1)
    plt.ylim(0)
    

    plt.show()

def figura7():
    df = pd.read_excel(r'D:\TRABAJO UCM\SPECKLE-BASED IMAGING\datosPTFEyNylon.xlsx')

    energies = df['Energia/eV'][0:1499]
    energies /= 1000
    spectrum = df['fluenceatenuado'][0:1499]
    spectrum_diffuser = df['fluenceatenuadodifusor'][0:1499]
    betas = df['beta(nylon)'][0:1499]
    deltas = df['delta(nylon)'][0:1499]

    fig, ax1 = plt.subplots()
    print(np.max(spectrum))
    # Plot data on the original axes
    ax1.plot(energies, spectrum, 'b-')
    ax1.plot(energies, spectrum_diffuser, 'tab:orange')
    ax1.axvline(10.286, linestyle='--', color='b')
    ax1.axvline(11.443, linestyle='--', color='tab:orange')
    #ax1.axhline(spectrum.mean(), color='tab:purple')
    ax1.set_xlabel(r'$E$/keV', fontsize=24)
    ax1.set_ylabel(r'$D/$mm$^{-2}$mAs$^{-1}$', fontsize=24)
    ax1.set_ylim(0)
    ax1.set_xlim([energies[0], energies[1498]])
    ax1.ticklabel_format(axis='y',style='scientific',scilimits=(0,0))
    plt.xticks(fontsize=24)
    plt.yticks(fontsize=24)
    # Create the twin axes
    ax2 = ax1.twinx()
    ax2.tick_params('y',labelsize=20)

    # Plot data on the twin axes
    ax2.semilogy(energies, deltas, 'r-')
    ax2.semilogy(energies, betas, 'k-')
    ax2.semilogy(energies[476], 3.2759498895178106e-06, color='b', marker='X', markersize=9)
    ax2.semilogy(energies[452], 7.574010295710384e-09, color='b', marker='D', markersize=9)
    ax2.semilogy(energies[507], 2.560231874772882e-06, color='tab:orange', marker='X', markersize=9)
    ax2.semilogy(energies[491], 3.6692919802402513e-09, color='tab:orange', marker='D', markersize=9)

    # Show a legend for both sets of data
    blue_line = mlines.Line2D([], [], color='b', marker='None', linestyle='-',
                          markersize=20, label='Source spectrum modulated by the scintillator efficiency')
    red_line = mlines.Line2D([], [], color='r', marker='None', linestyle='-',
                          markersize=20, label=r'$\delta_{Nylon}$')
    black_line = mlines.Line2D([], [], color='k', marker='None', linestyle='-',
                          markersize=20, label=r'$\beta_{Nylon}$')
    orange_line = mlines.Line2D([], [], color='tab:orange', marker='None', linestyle='-',
                          markersize=20, label='Source spectrum modulated by the scintillator efficiency and the diffuser')
    blue_cross = mlines.Line2D([], [], color='b', marker='X', linestyle='None',
                          markersize=8, label=r'$\delta_{avg}$')
    blue_diamond = mlines.Line2D([], [], color='b', marker='D', linestyle='None',
                          markersize=8, label=r'$\beta_{avg}$')
    orange_cross = mlines.Line2D([], [], color='tab:orange', marker='X', linestyle='None',
                          markersize=8, label=r'$\delta_{avg}$')
    orange_diamond = mlines.Line2D([], [], color='tab:orange', marker='D', linestyle='None',
                          markersize=8, label=r'$\beta_{avg}$')
    blue_dotted = mlines.Line2D([], [], color='blue', marker='None', linestyle='--',
                          markersize=20, label=r'$E_{avg}$')
    orange_dotted = mlines.Line2D([], [], color='tab:orange', marker='None', linestyle='--',
                          markersize=20, label=r'$E_{avg}$')
    ax2.legend(handles=[blue_line, red_line, black_line, orange_line], loc='upper right', fontsize=18)

    l = ax2.legend([blue_line, orange_line], ['Source spectrum modulated by the scintillator efficiency', 'Source spectrum modulated by the scintillator efficiency and the diffuser'],
               handler_map={tuple: HandlerTuple(ndivide=None)}, fontsize=16)
    leg = Legend(ax2, 
                 [red_line, black_line, (blue_dotted, orange_dotted), 
                  (blue_cross, orange_cross), (blue_diamond, orange_diamond)], 
                  [r'$\delta$', r'$\beta$', r'$\overline{E}$', 
                   r'$\overline{\delta}$', r'$\overline{\beta}$'], 
                   loc='lower right', fontsize=24, ncol=2)
    ax2.add_artist(leg)
    # Display the graph
    
    plt.show()

def profiles():
    PM_PA_1000,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\PM_PA_1000.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_PAGANIN.tif', display=False)
    SM_PA_1000,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\SM_PA_1000.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_ARH.tif', display=False) 
    AM_PA_1000,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\AM_PA_1000.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_SBI.tif', display=False)

    PM_PA_900,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\PM_PA_900.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_PAGANIN.tif', display=False)
    SM_PA_900,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\SM_PA_900.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_ARH.tif', display=False) 
    AM_PA_900,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\AM_PA_900.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_SBI.tif', display=False)

    PM_PA_800,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\PM_PA_800.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_PAGANIN.tif', display=False)
    SM_PA_800,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\SM_PA_800.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_ARH.tif', display=False) 
    AM_PA_800,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\AM_PA_800.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_SBI.tif', display=False)

    PM_EA_1000,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\PM_EA_1000.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_PAGANIN.tif', display=False)
    SM_EA_1000,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\SM_EA_1000.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_ARH.tif', display=False) 
    AM_EA_1000,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\AM_EA_1000.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_SBI.tif', display=False)

    PM_EA_900,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\PM_EA_900.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_PAGANIN.tif', display=False)
    SM_EA_900,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\SM_EA_900.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_ARH.tif', display=False) 
    AM_EA_900,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\AM_EA_900.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_SBI.tif', display=False)

    PM_EA_800,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\PM_EA_800.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_PAGANIN.tif', display=False)
    SM_EA_800,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\SM_EA_800.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_ARH.tif', display=False) 
    AM_EA_800,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\AM_EA_800.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_SBI.tif', display=False)

    PM_TA_1000,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\PM_TA_1000.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_PAGANIN.tif', display=False)
    SM_TA_1000,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\SM_TA_1000.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_ARH.tif', display=False) 
    AM_TA_1000,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\AM_TA_1000.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_SBI.tif', display=False)

    PM_TA_900,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\PM_TA_900.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_PAGANIN.tif', display=False)
    SM_TA_900,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\SM_TA_900.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_ARH.tif', display=False) 
    AM_TA_900,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\AM_TA_900.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_SBI.tif', display=False)

    PM_TA_800,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\PM_TA_800.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_PAGANIN.tif', display=False)
    SM_TA_800,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\SM_TA_800.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_ARH.tif', display=False) 
    AM_TA_800,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\AM_TA_800.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_SBI.tif', display=False)

    fig, ax = plt.subplots(3,3)

    dx = 225 #900
    PERFIL_PM = 1000*np.mean(PM_EA_800[532:632,dx:(dx+1648)], axis=0) - 1000*np.min(np.mean(PM_EA_800[532:632,dx:(dx+1648)], axis=0))
    PERFIL_AM = 1000*np.mean(AM_EA_800[532:632,dx:(dx+1648)], axis=0) - 1000*np.min(np.mean(AM_EA_800[532:632,dx:(dx+1648)], axis=0))
    PERFIL_SM = 1000*np.mean(SM_EA_800[532:632,:], axis=0)
    x_axis_1 = np.linspace(0,len(PERFIL_AM), len(PERFIL_AM))*13.5e-3/(800/600)
    ax[0,0].plot(x_axis_1, PERFIL_PM, linewidth=2)
    ax[0,0].plot(x_axis_1, PERFIL_AM, linewidth=2)
    ax[0,0].plot(x_axis_1, PERFIL_SM, linewidth=2)
    ax[0,0].legend(['PT','AT','ST'])
    ax[0,0].set_xlim([x_axis_1[0], x_axis_1[-1]])
    ax[0,0].set_ylim([-0.05,1.])
    ax[0,0].set_xlabel(r"$x$ (mm)", fontsize=14)
    ax[0,0].set_ylabel(r"$T$ (mm)", fontsize=14)
    ax[0,0].set_title(r"$\mathbf{\mathrm{(a)}}$", fontsize=20)

    PERFIL_PM = 1000*np.mean(PM_EA_900[532:632,dx:(dx+1648)], axis=0) - 1000*np.min(np.mean(PM_EA_900[532:632,dx:(dx+1648)], axis=0))
    PERFIL_AM = 1000*np.mean(AM_EA_900[532:632,dx:(dx+1648)], axis=0) - 1000*np.min(np.mean(AM_EA_900[532:632,dx:(dx+1648)], axis=0))
    PERFIL_SM = 1000*np.mean(SM_EA_900[532:632,:], axis=0)
    x_axis_1 = np.linspace(0,len(PERFIL_AM), len(PERFIL_AM))*13.5e-3/(900/600)
    ax[0,1].plot(x_axis_1, PERFIL_PM, linewidth=2)
    ax[0,1].plot(x_axis_1, PERFIL_AM, linewidth=2)
    ax[0,1].plot(x_axis_1, PERFIL_SM, linewidth=2)
    ax[0,1].set_xlim([x_axis_1[0], x_axis_1[-1]])
    ax[0,1].set_ylim([-0.05,1.])
    ax[0,1].set_xlabel(r"$x$ (mm)", fontsize=14)
    ax[0,1].set_ylabel(r"$T$ (mm)", fontsize=14)
    ax[0,1].set_title(r"$\mathbf{\mathrm{(b)}}$", fontsize=20)

    PERFIL_PM = 1000*np.mean(PM_EA_1000[532:632,dx:(dx+1648)], axis=0) - 1000*np.min(np.mean(PM_EA_1000[532:632,dx:(dx+1648)], axis=0))
    PERFIL_AM = 1000*np.mean(AM_EA_1000[532:632,dx:(dx+1648)], axis=0) - 1000*np.min(np.mean(AM_EA_1000[532:632,dx:(dx+1648)], axis=0))
    PERFIL_SM = 1000*np.mean(SM_EA_1000[532:632,:], axis=0)
    x_axis_1 = np.linspace(0,len(PERFIL_AM), len(PERFIL_AM))*13.5e-3/(1000/600)
    ax[0,2].plot(x_axis_1, PERFIL_PM, linewidth=2)
    ax[0,2].plot(x_axis_1, PERFIL_AM, linewidth=2)
    ax[0,2].plot(x_axis_1, PERFIL_SM, linewidth=2)
    ax[0,2].set_xlim([x_axis_1[0], x_axis_1[-1]])
    ax[0,2].set_ylim([-0.05,1.])
    ax[0,2].set_xlabel(r"$x$ (mm)", fontsize=14)
    ax[0,2].set_ylabel(r"$T$ (mm)", fontsize=14)
    ax[0,2].set_title(r"$\mathbf{\mathrm{(c)}}$", fontsize=20)

    ##########################################################################################################################

    PERFIL_PM = 1000*np.mean(PM_PA_800[532:632,dx:(dx+1648)], axis=0) - 1000*np.min(np.mean(PM_PA_800[532:632,dx:(dx+1648)], axis=0))
    PERFIL_AM = 1000*np.mean(AM_PA_800[532:632,dx:(dx+1648)], axis=0) - 1000*np.min(np.mean(AM_PA_800[532:632,dx:(dx+1648)], axis=0))
    PERFIL_SM = 1000*np.mean(SM_PA_800[532:632,:], axis=0)
    x_axis_1 = np.linspace(0,len(PERFIL_AM), len(PERFIL_AM))*13.5e-3/(800/600)
    ax[1,0].plot(x_axis_1, PERFIL_PM, linewidth=2)
    ax[1,0].plot(x_axis_1, PERFIL_AM, linewidth=2)
    ax[1,0].plot(x_axis_1, PERFIL_SM, linewidth=2)
    ax[1,0].set_xlim([x_axis_1[0], x_axis_1[-1]])
    ax[1,0].set_ylim([-0.05,0.55])
    ax[1,0].set_xlabel(r"$x$ (mm)", fontsize=14)
    ax[1,0].set_ylabel(r"$T$ (mm)", fontsize=14)
    ax[1,0].set_title(r"$\mathbf{\mathrm{(d)}}$", fontsize=20)

    PERFIL_PM = 1000*np.mean(PM_PA_900[532:632,dx:(dx+1648)], axis=0) - 1000*np.min(np.mean(PM_PA_900[532:632,dx:(dx+1648)], axis=0))
    PERFIL_AM = 1000*np.mean(AM_PA_900[532:632,dx:(dx+1648)], axis=0) - 1000*np.min(np.mean(AM_PA_900[532:632,dx:(dx+1648)], axis=0))
    PERFIL_SM = 1000*np.mean(SM_PA_900[532:632,:], axis=0)
    x_axis_1 = np.linspace(0,len(PERFIL_AM), len(PERFIL_AM))*13.5e-3/(900/600)
    ax[1,1].plot(x_axis_1, PERFIL_PM, linewidth=2)
    ax[1,1].plot(x_axis_1, PERFIL_AM, linewidth=2)
    ax[1,1].plot(x_axis_1, PERFIL_SM, linewidth=2)
    ax[1,1].set_xlim([x_axis_1[0], x_axis_1[-1]])
    ax[1,1].set_ylim([-0.05,0.55])
    ax[1,1].set_xlabel(r"$x$ (mm)", fontsize=14)
    ax[1,1].set_ylabel(r"$T$ (mm)", fontsize=14)
    ax[1,1].set_title(r"$\mathbf{\mathrm{(e)}}$", fontsize=20)

    PERFIL_PM = 1000*np.mean(PM_PA_1000[532:632,dx:(dx+1648)], axis=0) - 1000*np.min(np.mean(PM_PA_1000[532:632,dx:(dx+1648)], axis=0))
    PERFIL_AM = 1000*np.mean(AM_PA_1000[532:632,dx:(dx+1648)], axis=0) - 1000*np.min(np.mean(AM_PA_1000[532:632,dx:(dx+1648)], axis=0))
    PERFIL_SM = 1000*np.mean(SM_PA_1000[532:632,:], axis=0)
    x_axis_1 = np.linspace(0,len(PERFIL_AM), len(PERFIL_AM))*13.5e-3/(1000/600)
    ax[1,2].plot(x_axis_1, PERFIL_PM, linewidth=2)
    ax[1,2].plot(x_axis_1, PERFIL_AM, linewidth=2)
    ax[1,2].plot(x_axis_1, PERFIL_SM, linewidth=2)
    ax[1,2].set_xlim([x_axis_1[0], x_axis_1[-1]])
    ax[1,2].set_ylim([-0.05,0.55])
    ax[1,2].set_xlabel(r"$x$ (mm)", fontsize=14)
    ax[1,2].set_ylabel(r"$T$ (mm)", fontsize=14)
    ax[1,2].set_title(r"$\mathbf{\mathrm{(f)}}$", fontsize=20)

    ##############################################################################################################################

    PERFIL_PM = np.mean(PM_TA_800[:,dx:(dx+1648)], axis=0) - np.min(np.mean(PM_TA_800[:,dx:(dx+1648)], axis=0))
    PERFIL_AM = np.mean(AM_TA_800[:,dx:(dx+1648)], axis=0) - np.min(np.mean(AM_TA_800[:,dx:(dx+1648)], axis=0))
    PERFIL_SM = np.mean(SM_TA_800[:,:], axis=0)
    x_axis_1 = np.linspace(0,len(PERFIL_AM), len(PERFIL_AM))*13.5e-3/(800/600)
    ax[2,0].plot(x_axis_1, PERFIL_PM, linewidth=2)
    ax[2,0].plot(x_axis_1, PERFIL_AM, linewidth=2)
    ax[2,0].plot(x_axis_1, PERFIL_SM, linewidth=2)
    ax[2,0].set_xlim([x_axis_1[0], x_axis_1[-1]])
    ax[2,0].set_ylim([-0.05,1.1])
    ax[2,0].set_xlabel(r"$x$ (mm)", fontsize=14)
    ax[2,0].set_ylabel(r"$T$ (mm)", fontsize=14)
    ax[2,0].set_title(r"$\mathbf{\mathrm{(g)}}$", fontsize=20)

    PERFIL_PM = np.mean(PM_TA_900[:,dx:(dx+1648)], axis=0) - np.min(np.mean(PM_TA_900[:,dx:(dx+1648)], axis=0))
    PERFIL_AM = np.mean(AM_TA_900[:,dx:(dx+1648)], axis=0) - np.min(np.mean(AM_TA_900[:,dx:(dx+1648)], axis=0))
    PERFIL_SM = np.mean(SM_TA_900[:,:], axis=0)
    x_axis_1 = np.linspace(0,len(PERFIL_AM), len(PERFIL_AM))*13.5e-3/(900/600)
    ax[2,1].plot(x_axis_1, PERFIL_PM, linewidth=2)
    ax[2,1].plot(x_axis_1, PERFIL_AM, linewidth=2)
    ax[2,1].plot(x_axis_1, PERFIL_SM, linewidth=2)
    ax[2,1].set_xlim([x_axis_1[0], x_axis_1[-1]])
    ax[2,1].set_ylim([-0.05,1.1])
    ax[2,1].set_xlabel(r"$x$ (mm)", fontsize=14)
    ax[2,1].set_ylabel(r"$T$ (mm)", fontsize=14)
    ax[2,1].set_title(r"$\mathbf{\mathrm{(h)}}$", fontsize=20)

    PERFIL_PM = np.mean(PM_TA_1000[:,dx:(dx+1648)], axis=0) - np.min(np.mean(PM_TA_1000[:,dx:(dx+1648)], axis=0))
    PERFIL_AM = np.mean(AM_TA_1000[:,dx:(dx+1648)], axis=0) - np.min(np.mean(AM_TA_1000[:,dx:(dx+1648)], axis=0))
    PERFIL_SM = np.mean(SM_TA_1000[:,:], axis=0)
    x_axis_1 = np.linspace(0,len(PERFIL_AM), len(PERFIL_AM))*13.5e-3/(1000/600)
    ax[2,2].plot(x_axis_1, PERFIL_PM, linewidth=2)
    ax[2,2].plot(x_axis_1, PERFIL_AM, linewidth=2)
    ax[2,2].plot(x_axis_1, PERFIL_SM, linewidth=2)
    ax[2,2].set_xlim([x_axis_1[0], x_axis_1[-1]])
    ax[2,2].set_ylim([-0.05,1.1])
    ax[2,2].set_xlabel(r"$x$ (mm)", fontsize=14)
    ax[2,2].set_ylabel(r"$T$ (mm)", fontsize=14)
    ax[2,2].set_title(r"$\mathbf{\mathrm{(i)}}$", fontsize=20)

    plt.subplots_adjust(left=0.1,
                    bottom=0.1, 
                    right=0.9, 
                    top=0.9, 
                    wspace=0.6, 
                    hspace=0.6)
    plt.show()    

def figura6():
    I_PAGANIN,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\PM_PA_1000.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_PAGANIN.tif', display=False)
    I_SBI,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\SM_PA_1000.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_ARH.tif', display=False) 
    I_ARH,_ = imIO.load_images(Ir=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\Resultados fibras\AM_PA_1000.tif', Is=r'D:\CODIGOS\PYTHON\MULTIMODAL IMAGING\RESULTS_PAPER_JMI\Nylon\espesor_nylon_SBI.tif', display=False)
    #dx = 225
    dx = 225 #900
    #dx = 215 #800
    PERFIL_PM = 1000*np.mean(I_PAGANIN[:,dx:(dx+1648)], axis=0) - 1000*np.min(np.mean(I_PAGANIN[:,dx:(dx+1648)], axis=0))
    PERFIL_AM = 1000*np.mean(I_ARH[:,dx:(dx+1648)], axis=0) - 1000*np.min(np.mean(I_PAGANIN[:,dx:(dx+1648)], axis=0))
    PERFIL_SM = 1000*np.mean(I_SBI[:,:], axis=0)


    print(PERFIL_SM)
    x_axis_1 = np.linspace(0,len(PERFIL_AM), len(PERFIL_AM))*13.5e-3/(1000/600)
    plt.plot(x_axis_1, PERFIL_PM)
    plt.plot(x_axis_1, PERFIL_AM)
    plt.plot(x_axis_1, PERFIL_SM)
    plt.xlim([x_axis_1[0], x_axis_1[-1]])
    #plt.ylim([-.027, 0.5])
    plt.legend(['PT','AT','ST'], fontsize=24)
    plt.xlabel(r"$x$ (mm)", fontsize=24)
    plt.ylabel(r"$T$ (mm)", fontsize=24)
    plt.xticks(fontsize=24)
    plt.yticks(fontsize=24)
    plt.show()

    #PERFIL_NS = PERFIL_NS
    #PERFIL_WS = PERFIL_WS
    #x_axis = np.linspace(0,len(PERFIL_WS), len(PERFIL_WS))*13.5e-3/1.5666
    #plt.plot(x_axis, PERFIL_NS)
    #plt.plot(x_axis, PERFIL_WS)
    #plt.legend(['Without diffuser', 'With diffuser'], fontsize=24)
    #plt.xlabel(r"$x$ (mm)", fontsize=24)
    ##plt.ylabel(r"$I/I_R$", fontsize=24)
    #plt.xlim([0,x_axis[-1]])
    #plt.xticks(fontsize=24)
    #plt.yticks(fontsize=24)
    #plt.show()

def figura5():
    T = {'940':[0.3849,0.475,0.846,0.463,0.3836,1.015,1.03,0.813,2.265],
         '840':[0.409,0.4919,0.765,0.463,0.3836,0.902,1.078,0.844,2.054],
         '740':[0.4407,0.525,0.589,0.529,0.4268,0.704,1.174,0.9,1.565]}
    T = pd.DataFrame(T)
    plt.axhline(y=1.02, color='r', linestyle='--')
    marker = ['o','^','s','*','P','X','D','p','h']
    colors = ['tab:blue', 'tab:brown', 'tab:pink', 'tab:cyan', 'tab:olive', 'tab:purple', 'tab:red', 'tab:green', 'tab:orange' ]
    for i in range(0,9):
        plt.plot(940,T.loc[i]['940'], color=colors[i], marker=marker[i])
        plt.plot(840,T.loc[i]['840'], color=colors[i], marker=marker[i])
        plt.plot(740,T.loc[i]['740'], color=colors[i], marker=marker[i])
    blue_circle = mlines.Line2D([], [], color='tab:blue', marker='o', linestyle='None',
                          markersize=10, label='PM Avg. Param.')
    brown_triangle = mlines.Line2D([], [], color='tab:brown', marker='^', linestyle='None',
                          markersize=10, label='SP Avg. Param')
    pink_square = mlines.Line2D([], [], color='tab:pink', marker='s', linestyle='None',
                          markersize=10, label='AM Avg. Param.')
    cyan_asterisk = mlines.Line2D([], [], color='tab:cyan', marker='*', linestyle='None',
                          markersize=10, label='PM Avg. En.')
    olive_plus = mlines.Line2D([], [], color='tab:olive', marker='P', linestyle='None',
                          markersize=10, label='SP Avg. En.')
    purple_cross = mlines.Line2D([], [], color='tab:purple', marker='X', linestyle='None',
                          markersize=10, label='AM Avg. En.')
    red_diamond = mlines.Line2D([], [], color='tab:red', marker='D', linestyle='None',
                          markersize=10, label='PM Avg. Profile')
    green_pentagon = mlines.Line2D([], [], color='tab:green', marker='p', linestyle='None',
                          markersize=10, label='SP Avg. Profile')
    orange_hexagon = mlines.Line2D([], [], color='tab:orange', marker='h', linestyle='None',
                          markersize=10, label='AM Avg. Profile')
    plt.legend(handles=[blue_circle, brown_triangle, pink_square,cyan_asterisk,olive_plus,purple_cross,red_diamond,green_pentagon,orange_hexagon], fontsize=10)
    plt.xlabel(r"$SDD$ (mm)",fontsize=20)
    plt.ylabel(r"$T$ (mm)",fontsize=20)
    plt.show()

def figura4_bisbis():
    #T = {'PAGANIN TODO MEDIA':[0.4407, 0.3429, 0.2974], 'SPECKLE TODO MEDIA':[0.525, 0.411, 0.357], 'ARHATARI TODO MEDIA': [0.589, 0.47, 0.41],
    #     'PAGANIN E MEDIA': [0.529, 0.414, 0.359], 'SPECKLE E MEDIA':[0.4296, 0.3331, 0.2922], 'ARHATARI E MEDIA': [0.704, 0.566, 0.493],
    #     'PAGANIN PERFIL MEDIO':[1.174, 0.921, 0.798], 'SPECKLE PERFIL PROMEDIO': [0.9, 0.704, 0.614], 'ARHATARI PERFIL PROMEDIO':[1.565, 1.262, 1.1]}
    #T = {'PAGANIN TODO MEDIA':[0.4334, 0.3393, 0.2947], 'SPECKLE TODO MEDIA':[0.5073, 0.3948, 0.3471], 'ARHATARI TODO MEDIA': [0.3785, 0.3039, 0.2658],
    #     'PAGANIN E MEDIA': [0.9408, 0.7376, 0.6371], 'SPECKLE E MEDIA':[0.4358, 0.3408, 0.2972], 'ARHATARI E MEDIA': [0.8256, 0.6629, 0.5789],
    #     'PAGANIN PERFIL MEDIO':[1.033, 0.8094, 0.69924], 'SPECKLE PERFIL PROMEDIO': [1.0439, 0.8111, 0.7017], 'ARHATARI PERFIL PROMEDIO':[0.9051, 0.7259, 0.6335]}
    T = {'PAGANIN E MEDIA':[0.9418, 0.7372, 0.6352], 'SPECKLE E MEDIA':[0.8302, 0.6516, 0.5566], 'ARHATARI E MEDIA': [0.8302, 0.6642, 0.5762],
         'PAGANIN TODO MEDIA': [0.4304, 0.339, 0.2924], 'SPECKLE TODO MEDIA':[0.495, 0.39, 0.3306], 'ARHATARI TODO MEDIA': [0.381, 0.3056, 0.2676],
         'PAGANIN PERFIL MEDIO':[1.033, 0.8118, 0.7004], 'SPECKLE PERFIL PROMEDIO': [1.0188, 0.784, 0.6854], 'ARHATARI PERFIL PROMEDIO':[0.9114, 0.7288, 0.6382]}
    
    T = pd.DataFrame(T)
    plt.axhline(y=1.02, color='r', linestyle='-')
    plt.axhline(y=0.81, color='b', linestyle='--')
    plt.axhline(y=0.71, color='g', linestyle='-.')
    #labels = ['PM Avg. Param.', 'SP Avg. Param.','AM Avg. Param.','PM Avg. En.','SP Avg. En.','AM Avg. En','PM Avg. Profile','SP Avg. Profile','AM Avg. Profile']
    labels = ['PM-EA', 'SM-EA','AM-EA','PM-PA','SM-PA','AM-PA','PM-TA','SM-TA','AM-TA']
    for i in range(0,9):
        plt.plot(labels[i],T.loc[0][i], color='r', marker='o')
        plt.plot(labels[i],T.loc[1][i], color='b', marker='^')
        plt.plot(labels[i],T.loc[2][i], color='g', marker='s')
    red_circle = mlines.Line2D([], [], color='r', marker='o', linestyle='None',
                          markersize=14, label='Fibre 1')
    blue_triangle = mlines.Line2D([], [], color='blue', marker='^', linestyle='None',
                          markersize=14, label='Fibre 2')
    green_square = mlines.Line2D([], [], color='green', marker='s', linestyle='None',
                          markersize=14, label='Fibre 3')
    plt.legend(handles=[red_circle, blue_triangle, green_square], fontsize=20)
    plt.xticks(fontsize=24)
    plt.yticks(fontsize=24)
    plt.xlabel(r'Method', fontsize=24, x=0.5,y=0)
    plt.ylabel(r'$d_T$ (mm)', fontsize=24)
    plt.show()

def figura4_bis():
    #T = {'PAGANIN TODO MEDIA':[0.409, 0.3356, 0.2888], 'SPECKLE TODO MEDIA':[0.4919, 0.4144, 0.3508], 'ARHATARI TODO MEDIA': [0.765, 0.647, 0.56],
    #     'PAGANIN E MEDIA': [0.482, 0.403, 0.345], 'SPECKLE E MEDIA':[0.3999, 0.3364, 0.2823], 'ARHATARI E MEDIA': [0.902, 0.78, 0.673],
    #     'PAGANIN PERFIL MEDIO':[1.078, 0.896, 0.767], 'SPECKLE PERFIL PROMEDIO': [0.844, 0.624, 0.55], 'ARHATARI PERFIL PROMEDIO':[2.054, 1.735, 1.49]}
    #T = {'PAGANIN TODO MEDIA':[0.3952, 0.3204, 0.2766], 'SPECKLE TODO MEDIA':[0.4766, 0.4023, 0.3349], 'ARHATARI TODO MEDIA': [0.3515, 0.2901, 0.2523],
    #     'PAGANIN E MEDIA': [0.8599, 0.6956, 0.5968], 'SPECKLE E MEDIA':[0.4092, 0.3418, 0.2868], 'ARHATARI E MEDIA': [0.7673, 0.6322, 0.5481],
    #     'PAGANIN PERFIL MEDIO':[0.9439, 0.7637, 0.6545], 'SPECKLE PERFIL PROMEDIO': [1.016, 0.7861, 0.6755], 'ARHATARI PERFIL PROMEDIO':[0.8398, 0.6905, 0.5965]}
    T = {'PAGANIN E MEDIA':[0.864, 0.6946, 0.5912], 'SPECKLE E MEDIA':[0.7904, 0.638, 0.5472], 'ARHATARI E MEDIA': [0.871, 0.6946, 0.5912],
         'PAGANIN TODO MEDIA': [0.3988, 0.319, 0.275], 'SPECKLE TODO MEDIA':[0.474, 0.3814, 0.3282], 'ARHATARI TODO MEDIA': [0.3593, 0.2902, 0.2524],
         'PAGANIN PERFIL MEDIO':[0.9539, 0.7608, 0.6478], 'SPECKLE PERFIL PROMEDIO': [0.9954, 0.7608, 0.6728], 'ARHATARI PERFIL PROMEDIO':[0.8496, 0.6946, 0.5794]}
    T = pd.DataFrame(T)
    plt.axhline(y=1.02, color='r', linestyle='-')
    plt.axhline(y=0.81, color='b', linestyle='--')
    plt.axhline(y=0.71, color='g', linestyle='-.')
    #labels = ['PM Avg. Param.', 'SP Avg. Param.','AM Avg. Param.','PM Avg. En.','SP Avg. En.','AM Avg. En','PM Avg. Profile','SP Avg. Profile','AM Avg. Profile']
    labels = ['PM-EA', 'SM-EA','AM-EA','PM-PA','SM-PA','AM-PA','PM-TA','SM-TA','AM-TA']
    for i in range(0,9):
        plt.plot(labels[i],T.loc[0][i], color='r', marker='o')
        plt.plot(labels[i],T.loc[1][i], color='b', marker='^')
        plt.plot(labels[i],T.loc[2][i], color='g', marker='s')
    red_circle = mlines.Line2D([], [], color='r', marker='o', linestyle='None',
                          markersize=14, label='Fibre 1')
    blue_triangle = mlines.Line2D([], [], color='blue', marker='^', linestyle='None',
                          markersize=14, label='Fibre 2')
    green_square = mlines.Line2D([], [], color='green', marker='s', linestyle='None',
                          markersize=14, label='Fibre 3')
    plt.legend(handles=[red_circle, blue_triangle, green_square], fontsize=20)
    plt.xticks(fontsize=24)
    plt.yticks(fontsize=24)
    plt.xlabel(r'Method', fontsize=24, x=0.5,y=0)
    plt.ylabel(r'$d_T$ (mm)', fontsize=24)
    plt.show()

def figura4():
    #T = {'PAGANIN E MEDIA':[0.8238, 0.662, 0.477], 'SPECKLE E MEDIA':[0.736, 0.5744, 0.5094], 'ARHATARI E MEDIA': [0.8284, 0.663, 0.567],
    #     'PAGANIN TODO MEDIA': [0.3804, 0.3052, 0.2638], 'SPECKLE TODO MEDIA':[0.4426, 0.3462, 0.3086], 'ARHATARI TODO MEDIA': [0.3426, 0.2786, 0.2428],
    #     'PAGANIN PERFIL MEDIO':[0.909, 0.7274, 0.6226], 'SPECKLE PERFIL PROMEDIO': [0.9458, 0.7316, 0.6266], 'ARHATARI PERFIL PROMEDIO':[0.8134, 0.6654, 0.577]}
    
    #d_T 740 mm
    #T = {'PAGANIN E MEDIA':[0.9396,0.7403,0.6385], 'SPECKLE E MEDIA':[0.8279,0.6539,0.5569], 'ARHATARI E MEDIA': [0.8268,0.6686,0.583],
    #     'PAGANIN TODO MEDIA': [0.4321,0.3389,0.2918], 'SPECKLE TODO MEDIA':[0.5,0.3885,0.34], 'ARHATARI TODO MEDIA': [0.3815,0.3064,0.2662],
    #     'PAGANIN PERFIL MEDIO':[1.038,0.8093,0.7011], 'SPECKLE PERFIL PROMEDIO': [1.02,0.7921,0.6908], 'ARHATARI PERFIL PROMEDIO':[0.9095,0.731,0.6373]}
    
    #d_T 840 mm
    #T = {'PAGANIN E MEDIA':[0.8722,0.6935,0.595], 'SPECKLE E MEDIA':[0.7914,0.6502,0.5436], 'ARHATARI E MEDIA': [0.77,0.6323,0.5444],
    #     'PAGANIN TODO MEDIA': [0.397,0.319,0.2801], 'SPECKLE TODO MEDIA':[0.4685,0.398,0.3343], 'ARHATARI TODO MEDIA': [0.3499,0.2913,0.2477],
    #     'PAGANIN PERFIL MEDIO':[0.9484,0.761,0.6486], 'SPECKLE PERFIL PROMEDIO': [1,0.7602,0.6726], 'ARHATARI PERFIL PROMEDIO':[0.8489,0.6935,0.5964]}
    
    #d_T 940 mm
    #T = {'PAGANIN E MEDIA':[0.8199,0.6625,0.568], 'SPECKLE E MEDIA':[0.7412,0.5783,0.5097], 'ARHATARI E MEDIA': [0.7458,0.6074,0.5258],
    #     'PAGANIN TODO MEDIA': [0.3804,0.3055,0.2653], 'SPECKLE TODO MEDIA':[0.4507,0.3454,0.3067], 'ARHATARI TODO MEDIA': [0.3451,0.2794,0.241],
    #     'PAGANIN PERFIL MEDIO':[0.8489,0.694,0.5964], 'SPECKLE PERFIL PROMEDIO': [0.98,0.7317,0.62], 'ARHATARI PERFIL PROMEDIO':[0.8178,0.6676,0.5776]}

    #d_x 740 mm
    #T = {'PAGANIN E MEDIA':[1.131,0.8545,0.7386], 'SPECKLE E MEDIA':[1.154,0.8574,0.7136], 'ARHATARI E MEDIA': [1.128,0.8619,0.7426],
    #     'PAGANIN TODO MEDIA': [1.122,0.8637,0.7518], 'SPECKLE TODO MEDIA':[1.111,0.8774,0.7034], 'ARHATARI TODO MEDIA': [1.132,0.8703,0.7557],
    #     'PAGANIN PERFIL MEDIO':[1.109,0.8553,0.7369], 'SPECKLE PERFIL PROMEDIO': [1.08,0.8196,0.7383], 'ARHATARI PERFIL PROMEDIO':[1.136,0.8723,0.7545]}
    
    #d_x 840 mm
    #T = {'PAGANIN E MEDIA':[1.101,0.8442,0.7345], 'SPECKLE E MEDIA':[1.107,0.835,0.7208], 'ARHATARI E MEDIA': [1.145,0.8598,0.7564],
    #     'PAGANIN TODO MEDIA': [1.124,0.8587,0.7453], 'SPECKLE TODO MEDIA':[1.118,0.8326,0.7156], 'ARHATARI TODO MEDIA': [1.12,0.8501,0.7482],
    #     'PAGANIN PERFIL MEDIO':[1.115,0.8455,0.7419], 'SPECKLE PERFIL PROMEDIO': [1.077,0.8451,0.7244], 'ARHATARI PERFIL PROMEDIO':[1.133,0.8582,0.7557]}
    
    #d_T 940 mm
    T = {'PAGANIN E MEDIA':[1.094,0.8402,0.7195], 'SPECKLE E MEDIA':[1.097,0.8377,0.7134], 'ARHATARI E MEDIA': [1.128,0.8602,0.7361],
         'PAGANIN TODO MEDIA': [1.111,0.8549,0.7357], 'SPECKLE TODO MEDIA':[1.103,0.8528,0.7229], 'ARHATARI TODO MEDIA': [1.119,0.858,0.7394],
         'PAGANIN PERFIL MEDIO':[1.133,0.8577,0.7557], 'SPECKLE PERFIL PROMEDIO': [0.9975,0.8349,0.7277], 'ARHATARI PERFIL PROMEDIO':[1.108,0.8478,0.725]}

    T = pd.DataFrame(T)
    plt.axhline(y=1.02, color='r', linestyle='-')
    plt.axhline(y=0.81, color='b', linestyle='--')
    plt.axhline(y=0.71, color='g', linestyle='-.')
    labels = ['PT-EA', 'ST-EA','AT-EA','PT-PA','ST-PA','AT-PA','PT-TA','ST-TA','AT-TA']
    #labels =  [r'PM-PA', r'PM-EA', r'PM-TA', r'SM-PA', r'SM-EA', r'SM-TA', r'AM-PA', r'AM-EA', r'AM-TA']
    for i in range(0,9):
        plt.plot(labels[i],T.loc[0][i], color='r', marker='o')
        plt.plot(labels[i],T.loc[1][i], color='b', marker='^')
        plt.plot(labels[i],T.loc[2][i], color='g', marker='s')
    red_circle = mlines.Line2D([], [], color='r', marker='o', linestyle='None',
                          markersize=14, label='Fibre 1')
    blue_triangle = mlines.Line2D([], [], color='blue', marker='^', linestyle='None',
                          markersize=14, label='Fibre 2')
    green_square = mlines.Line2D([], [], color='green', marker='s', linestyle='None',
                          markersize=14, label='Fibre 3')
    plt.legend(handles=[red_circle, blue_triangle, green_square], fontsize=20, loc=[0.007,0.4])
    plt.xticks(fontsize=24)
    plt.yticks(fontsize=24)
    plt.xlabel(r'Method', fontsize=24, x=0.5,y=0)
    plt.ylabel(r'$d_x$ (mm)', fontsize=24)
    plt.show()

def figura3():
    X = pd.read_csv('PerfilIntensidadPos3_2.txt', sep="\t", header=None)
    y_axis = list(X[1][1:])
    x_axis = list(X[0][1:])

    M = 740/600
    px = 13.5e-3/M #mm        

    for i in range(0, len(y_axis)):
        y_axis[i] = float(y_axis[i])
        x_axis[i] = float(x_axis[i])*px
        

    plt.plot(x_axis, y_axis)
    plt.xlabel(r"$x$ (mm)", fontsize=20)
    plt.ylabel(r"I/A.U.", fontsize=20)
    #x_ticks = np.arange(0, x_axis[-1], 0.5)
    #x_tick_labels = ['' if i % 2 != 0 else str(i) for i in x_ticks]
    #plt.xticks(x_ticks, x_tick_labels, fontsize=12)  # Set the X-axis tick positions and labels
    #y_ticks = np.arange(0.8, 1.1, (1.1-0.7)/25)
    #y_ticks = y_ticks[0:25]
    #y_tick_labels = ['' if i % 2 != 0 else f"{y_ticks[i]:0.2f}" for i in range(0,len(y_ticks))]
    #plt.yticks(y_ticks, y_tick_labels, fontsize=12)
    
    plt.xlim([0, x_axis[-1]])
    plt.show()

def figura_rev_740():
    T = {'PAGANIN E MEDIA':[0.113279327,0.077866385, 0.065755317], 'SPECKLE E MEDIA':[0.146358545,0.103034662,0.083260266], 'ARHATARI E MEDIA': [0.133225932,0.088056783,0.072749336],
         'PAGANIN TODO MEDIA': [0.328901499,0.213789451,0.16944112], 'SPECKLE TODO MEDIA':[0.294859336,0.195606089,0.155878408], 'ARHATARI TODO MEDIA': [0.358867488,0.228838245,0.179529197],
         'PAGANIN PERFIL MEDIO':[0.099393669,0.068228458,0.057930452], 'SPECKLE PERFIL PROMEDIO': [0.12329093,0.083263094,0.065815444], 'ARHATARI PERFIL PROMEDIO':[0.112347385,0.074941642,0.062636534]}
    
    
    T = pd.DataFrame(T)
    labels = ['PM-EA', 'SM-EA','AM-EA','PM-PA','SM-PA','AM-PA','PM-TA','SM-TA','AM-TA']
    for i in range(0,9):
        plt.plot(labels[i],T.loc[0][i], color='r', marker='o')
        plt.plot(labels[i],T.loc[1][i], color='b', marker='^')
        plt.plot(labels[i],T.loc[2][i], color='g', marker='s')
    red_circle = mlines.Line2D([], [], color='r', marker='o', linestyle='None',
                          markersize=14, label='Fibre 1')
    blue_triangle = mlines.Line2D([], [], color='blue', marker='^', linestyle='None',
                          markersize=14, label='Fibre 2')
    green_square = mlines.Line2D([], [], color='green', marker='s', linestyle='None',
                          markersize=14, label='Fibre 3')
    plt.legend(handles=[red_circle, blue_triangle, green_square], fontsize=20)
    plt.xticks(fontsize=24)
    plt.yticks(fontsize=24)
    plt.xlabel(r'Method', fontsize=24, x=0.5,y=0)
    plt.ylabel(r'MSE', fontsize=24)
    plt.show()

def figura_rev_840():
    T = {'PAGANIN E MEDIA':[0.092632174,0.064942669,0.0525037], 'SPECKLE E MEDIA':[0.108978211,0.081234888,0.069082363], 'ARHATARI E MEDIA': [0.092632174,0.064942669,0.0525037],
         'PAGANIN TODO MEDIA': [0.32344475,0.20867541,0.164141458], 'SPECKLE TODO MEDIA':[0.26875064,0.177825423,0.143301219], 'ARHATARI TODO MEDIA': [0.351397754,0.222936751,0.173704195],
         'PAGANIN PERFIL MEDIO':[0.074949704,0.053586892,0.042942487], 'SPECKLE PERFIL PROMEDIO': [0.07786866,0.060320641,0.045977938], 'ARHATARI PERFIL PROMEDIO':[0.091285406,0.061537177,0.048789521]}
    
    
    T = pd.DataFrame(T)
    labels = ['PM-EA', 'SM-EA','AM-EA','PM-PA','SM-PA','AM-PA','PM-TA','SM-TA','AM-TA']
    for i in range(0,9):
        plt.plot(labels[i],T.loc[0][i], color='r', marker='o')
        plt.plot(labels[i],T.loc[1][i], color='b', marker='^')
        plt.plot(labels[i],T.loc[2][i], color='g', marker='s')
    red_circle = mlines.Line2D([], [], color='r', marker='o', linestyle='None',
                          markersize=14, label='Fibre 1')
    blue_triangle = mlines.Line2D([], [], color='blue', marker='^', linestyle='None',
                          markersize=14, label='Fibre 2')
    green_square = mlines.Line2D([], [], color='green', marker='s', linestyle='None',
                          markersize=14, label='Fibre 3')
    plt.legend(handles=[red_circle, blue_triangle, green_square], fontsize=20)
    plt.xticks(fontsize=24)
    plt.yticks(fontsize=24)
    plt.xlabel(r'Method', fontsize=24, x=0.5,y=0)
    plt.ylabel(r'MSE', fontsize=24)
    plt.show()

def figura_rev_940():
    T = {'PAGANIN E MEDIA':[0.066576512,0.046946205,0.044567945], 'SPECKLE E MEDIA':[0.096795689,0.072078837,0.059341152], 'ARHATARI E MEDIA': [0.066576512,0.046946205,0.044567945],
         'PAGANIN TODO MEDIA': [0.310230392,0.198647811,0.159786835], 'SPECKLE TODO MEDIA':[0.26321819,0.175744989,0.136862183], 'ARHATARI TODO MEDIA': [0.338312475,0.213221357,0.169376101],
         'PAGANIN PERFIL MEDIO':[0.047127305,0.034636674,0.03780964], 'SPECKLE PERFIL PROMEDIO': [0.048605175,0.040705353,0.034073725], 'ARHATARI PERFIL PROMEDIO':[0.065614876,0.043709603,0.043998458]}
    
    
    T = pd.DataFrame(T)
    labels = ['PM-EA', 'SM-EA','AM-EA','PM-PA','SM-PA','AM-PA','PM-TA','SM-TA','AM-TA']
    for i in range(0,9):
        plt.plot(labels[i],T.loc[0][i], color='r', marker='o')
        plt.plot(labels[i],T.loc[1][i], color='b', marker='^')
        plt.plot(labels[i],T.loc[2][i], color='g', marker='s')
    red_circle = mlines.Line2D([], [], color='r', marker='o', linestyle='None',
                          markersize=14, label='Fibre 1')
    blue_triangle = mlines.Line2D([], [], color='blue', marker='^', linestyle='None',
                          markersize=14, label='Fibre 2')
    green_square = mlines.Line2D([], [], color='green', marker='s', linestyle='None',
                          markersize=14, label='Fibre 3')
    plt.legend(handles=[red_circle, blue_triangle, green_square], fontsize=20)
    plt.xticks(fontsize=24)
    plt.yticks(fontsize=24)
    plt.xlabel(r'Method', fontsize=24, x=0.5,y=0)
    plt.ylabel(r'MSE', fontsize=24)
    plt.show()

if __name__ == '__main__':
    main()
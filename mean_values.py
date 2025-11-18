import numpy as np
import tkinter as tk
import sys
import pandas as pd

from scipy import integrate
from tkinter import filedialog
from tkinter import simpledialog

"""
    This just calculates a bunch of average quantities. Nothing fancy.
"""
def main():
    root = tk.Tk()
    root.withdraw()

    file_path = filedialog.askopenfilename(title="Select data file", filetypes=[('XLSX files', '*.xlsx')])
    
    material = simpledialog.askstring("Material", "Insert material name")
    try:
        material = material.strip().lower()
    except:
        sys.exit("Invalid material name. Exiting.")
    
    spec_type = simpledialog.askstring("Spectrum", "Insert spectrum name (fluence, fluenceatenuado, fluenceatenuadodifusor)")
    try:
        spec_type = spec_type.strip().lower()
    except:
        sys.exit("Invalid spectrum type. Exiting.")

    int_type = simpledialog.askstring("Integral", "Insert integration method (trapezoid or simpson)")
    try:
        int_type = int_type.strip().lower()
    except:
        sys.exit("Invalid spectrum type. Exiting.")

    try: 
        df = pd.read_excel(file_path)
    except:
        sys.exit("Unable to open file or no file selected. Exiting.")

    try:
        spectrum = df[spec_type]
        energies = df['Energia/eV']
        lambdas = df['lambda/m']
        deltas = df[f'delta({material})']
        betas = df[f'beta({material})']
        mus = df[f'mu({material})']
    except KeyError:
        sys.exit('Data column not found. Exiting.')

    n_data = len(spectrum)
    inf_range = 0
    sup_range = -1
    while (inf_range > sup_range or inf_range == sup_range):
        print("Please, insert a valid range.")
        inf_range = simpledialog.askinteger("Lower limit", f"{n_data} values avaliable. Insert where to begin the integration")
        sup_range = simpledialog.askinteger("Upper limit", f"{n_data} values avaliable. Insert where to end the integration")

    min_en = energies[inf_range]
    max_en = energies[sup_range]
    spectrum = spectrum[inf_range:sup_range]
    energies = energies[inf_range:sup_range]
    lambdas = lambdas[inf_range:sup_range]
    deltas = deltas[inf_range:sup_range]
    betas = betas[inf_range:sup_range]
    mus = mus[inf_range:sup_range]

    code1 = f"integrate.{int_type}(spectrum,energies, axis=0)"
    try:
        spectrum_avg = eval(code1)
    except:
        sys.exit("Integration error. Exiting.")
    
    code2 = f"integrate.{int_type}((energies-12068.66)*(energies-12068.66)*spectrum,energies, axis=0)"
    code3 = f"integrate.{int_type}(lambdas*spectrum,energies, axis=0)"
    code4 = f"integrate.{int_type}(deltas*spectrum,energies, axis=0)"
    code5 = f"integrate.{int_type}(betas*spectrum,energies, axis=0)"
    code6 = f"integrate.{int_type}(mus*spectrum,energies, axis=0)"
    try:
        energies_avg = np.sqrt(eval(code2)/spectrum_avg)
        lambdas_avg = eval(code3)/spectrum_avg
        deltas_avg = eval(code4)/spectrum_avg
        betas_avg = eval(code5)/spectrum_avg
        mus_avg = eval(code6)/spectrum_avg
    except:
        sys.exit("Integration error. Exiting.")
    
    labels = ['Spectrum', 'Energy', 'Lambda', 'Delta', 'Beta', 'Mu']
    units = ['A.U.', 'eV', 'm', '', '', 'm^-1']
    results = [spectrum_avg, energies_avg, lambdas_avg, deltas_avg, betas_avg, mus_avg]

    heading = f'===== Average values. Material: {material}. Range: [{min_en}, {max_en}] eV. Spectrum: {spec_type}. Integration method: {int_type} ====='
    print(heading)
    print()
    for i in range(0, len(labels)):
        line = f"Average {labels[i]} = {results[i]} {units[i]}"
        print(" "*int(((len(heading) - len(line))/2)),end='')
        print(line)
    print()
    print('='*len(heading))




if __name__ == '__main__':
    main()









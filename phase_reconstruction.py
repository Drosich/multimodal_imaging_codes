import sys
import numpy as np
from termcolor import colored
from numpy.fft import fftshift as fftshift
from numpy.fft import ifftshift as ifftshift
from numpy.fft import fft2 as fft2
from numpy.fft import ifft2 as ifft2
import matplotlib.pyplot as plt
from PIL import Image


##THE DEFAULT VALUE FOR Iin IS -1, YOU DUMB FUCK!!!!!!!!
def TIE_homogeneous_sample_no_speckle(
    Is: np.ndarray = -1, Iin: np.ndarray = -1,
    mu: float = 1.0, M: float = 1.0,
    delta: float = 1.0, beta: float = 1.0,
    wlength: float = 0, R2: float = 1.0,
    px: float = 1.0, py: float = 1.0, sigma: float = 0.0
):

    if np.isscalar(Is): sys.exit(colored("No image was provided.", "red"))

    Ny, Nx = np.shape(Is)
    T = np.zeros((Ny, Nx))
    w_number = 2*np.pi/wlength

    # Create freq space. NOTE: There's no 2pi, it is implicit in the denominator of the equation
    dfx = 1 / (Nx * (px/M))
    dfy = 1 / (Ny * (py/M))
    ky, kx = np.meshgrid((np.arange(0, Nx) - np.floor(Nx / 2) - 1) * dfx, (np.arange(0, Ny) - np.floor(Ny / 2) - 1) * dfy)

    num = fftshift(fft2(Is)) / Iin
    den = 1 + np.pi * ((delta / beta) * (R2/M) - w_number * sigma ** 2) * wlength * (kx ** 2 + ky ** 2)

    frac = num / den
    frac[np.isnan(frac)] = 0 
    T = np.real(ifft2(ifftshift(frac)))
    T[T<=0]=0.00000000001
    
    T = -(1 / mu) * np.log(T)
    bg = np.mean(T[432:432+256,1672:1672+256]) #nylon
    #bg = np.mean(T[76:76+256,1000:1000+256])
    #bg = np.mean(T[96:96+256,972:972+256])
    T -= bg

    phase = -w_number*delta*T

    dtdx = ifft2(ifftshift(1j * ky * fftshift(fft2(phase))))
    dtdy = ifft2(ifftshift(1j * kx * fftshift(fft2(phase))))
    dtdx = dtdx/w_number
    dtdx = dtdx * R2 / px

    return T, phase, dtdx.real, dtdy.real

def TIE_homogeneous_sample_no_speckle_multi(
    Is: np.ndarray = -1, Iin: np.ndarray = -1,
    mu: float = 1.0, M: float = 1.0,
    delta: float = 1.0, beta: float = 1.0,
    wlength: float = 0, R2: float = 1.0,
    px: float = 1.0, py: float = 1.0, sigma: float = 0.0, mu_bg: float = 0.0
):
    #print(f"delta = {delta}, beta = {beta}, mu = {mu}, mu_bg = {mu_bg}")
    if np.isscalar(Is): sys.exit(colored("No image was provided.", "red"))
    Ny, Nx = np.shape(Is)
    T = np.zeros((Ny, Nx))
    w_number = 2*np.pi/wlength

    # Create freq space. NOTE: There's no 2pi, it is implicit in the denominator of the equation
    dfx = 1 / (Nx * (px/M))
    dfy = 1 / (Ny * (py/M))
    ky, kx = np.meshgrid((np.arange(0, Nx) - np.floor(Nx / 2) - 1) * dfx, (np.arange(0, Ny) - np.floor(Ny / 2) - 1) * dfy)

    num = fftshift(fft2(Is/np.exp(-mu_bg*10e-3))) / Iin
    den = 1 + np.pi * ((delta / beta) * (R2/M) - w_number * sigma ** 2) * wlength * (kx ** 2 + ky ** 2)

    frac = num / den
    frac[np.isnan(frac)] = 0 
    T = np.real(ifft2(ifftshift(frac)))
    T[T<=0]=0.00000000001
    
    T = -(1 / mu) * np.log(T)
    #bg = np.mean(T[432:432+256,1672:1672+256]) #nylon
    #bg = np.mean(T[76:76+256,1000:1000+256])
    #bg = np.mean(T[96:96+256,972:972+256])
    #bg = np.mean(T[1660:1660+250,610:610+420]) #mama
    #T -= bg

    phase = -w_number*delta*T

    dtdx = ifft2(ifftshift(1j * ky * fftshift(fft2(phase))))
    dtdy = ifft2(ifftshift(1j * kx * fftshift(fft2(phase))))
    dtdx = dtdx/w_number
    dtdx = dtdx * R2 / px

    return T, phase, dtdx.real, dtdy.real

def TIE_homogeneous_sample_with_speckle(
    Ir: np.ndarray = -1, Is: np.ndarray = -1, mu: float = 1.0,
    delta: float = 1.0, beta: float = 1.0, wlength: float = 1.0, sigma: float = 0.0,
    sigma_source: float = 0.0, M: float = 1.0, R2: float = 1.0, px: float = 1.0,
    py: float = 1.0
):
    if np.isscalar(Is):
        sys.exit(colored("No sample image was provided.", "red"))
    if np.isscalar(Ir):
        sys.exit(colored("No reference image was provided.", "red"))
    
    w_number = 2*np.pi/wlength
    Ny, Nx = np.shape(Is)
    T = np.zeros((Ny, Nx))
    wnumber = 2*np.pi / wlength

    # Create freq space
    dfx = 1 / (Nx * (px / M))
    dfy = 1 / (Nx * (py / M))
    ky, kx = np.meshgrid(
        (np.arange(0, Nx) - np.floor(Nx / 2) - 1) * dfx,
        (np.arange(0, Ny) - np.floor(Ny / 2) - 1) * dfy,
    )
    
    num = fftshift(fft2(Is/Ir))
    den = 1 + np.pi * ((delta / beta) * R2/M - wnumber * sigma ** 2) * wlength * (kx ** 2 + ky ** 2)
    frac = num / den
    T = np.real(ifft2(ifftshift(frac)))
    T[T<=0]=0.000000001

    T = -(1/mu) * np.log(T)
    bg = np.mean(T[291:291+200,1370:1370+200]) #nylon
    #bg = np.mean(T[76:76+256,1370:1370+256])
    T -= bg

    phase = -wnumber * delta * T

    dtdx = ifft2(ifftshift(1j * ky * fftshift(fft2(phase))))
    dtdy = ifft2(ifftshift(1j * kx * fftshift(fft2(phase))))
    dtdx = dtdx/w_number
    dtdx = dtdx * R2 / px

    return T, phase, dtdx.real, dtdy.real

def TIE_Arhatari(Is: np.ndarray = -1, Iin: np.ndarray = -1,
    mu: float = 1.0, M: float = 1.0,
    delta: float = 1.0, beta: float = 1.0,
    wlength: float = 0, R2: float = 1.0,
    px: float = 1.0, py: float = 1.0, sigma: float = 0.0
):

    if np.isscalar(Is): sys.exit(colored("No image was provided.", "red"))

    Ny, Nx = np.shape(Is)
    T = np.zeros((Ny, Nx))
    w_number = 2*np.pi/wlength

    # Create freq space. NOTE: There's no 2pi, it is implicit in the denominator of the equation
    dfx = 2*np.pi / (Nx * (px/M))
    dfy = 2*np.pi / (Ny * (py/M))
    ky, kx = np.meshgrid((np.arange(0, Nx) - np.floor(Nx / 2) - 1) * dfx, (np.arange(0, Ny) - np.floor(Ny / 2) - 1) * dfy)

    num = fftshift(fft2((Is/Iin)-1))
    den = mu + (R2/M) * delta * (kx ** 2 + ky ** 2)

    frac = num / den
    frac[np.isnan(frac)] = 0 
    T = -np.real(ifft2(ifftshift(frac)))
    bg = np.mean(T[432:432+256,1672:1672+256]) #nylon
    #bg = np.mean(T[96:96+256,972:972+256])
    T -= bg

    phase = -w_number*delta*T

    dtdx = ifft2(ifftshift(1j * ky * fftshift(fft2(phase))))
    dtdy = ifft2(ifftshift(1j * kx * fftshift(fft2(phase))))
    dtdx = dtdx/w_number
    dtdx = dtdx * R2 / px

    return T, phase, dtdx.real, dtdy.real
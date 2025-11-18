import sys
import numpy as np
from termcolor import colored
import progressbar
import time
from scipy import signal as sg
#import utils_SBIPY


def calc_Transmission_XST(
    Is: np.ndarray = -1,
    Ir: np.ndarray = -1,
    ROI_X: int = 0,
    ROI_Y: int = 0,
    ROI_height: int = 0,
    ROI_width: int = 0,
    win: int = 3,
) -> np.ndarray:
    """
    Simple retrieval of the transmission signal. It uses the method described in [1].
    Please note that this calculation assumes that the speckle displacements are
    smaller than 1 pixel or that they have been already compensated in the input
    images. If this conditions are not met the results will be meaningless.
    
    Author: Diego Rosich Velarde (Universidad Complutense de Madrid)
    Date: January 2023
    References:
    [1] Marie-Christine Zdora, Pierre Thibault, Franz Pfeiffer, and Irene Zanette , 
    "Simulations of x-ray speckle-based dark-field and phase-contrast imaging with 
    a polychromatic beam", Journal of Applied Physics 118, 113105 (2015) https://doi.org/10.1063/1.4931145
    
    :param Ir: Reference image
    :type Ir: numpy ndarray
    :param Is: Sample image
    :type Is: numpy ndarray
    :param ROI_X: x coordinate of the upper-left corner of the Region Of Interest that will be analysed
    :type ROI_X: int
    :param ROI_Y: y coordinate of the upper-left corner of the Region Of Interest that will be analysed
    :type ROI_Y: int
    :param ROI_height: Height of the Region Of Interest
    :type ROI_height: int
    :param ROI_width: width of the Region Of Interest
    :type ROI_Y: int
    :param win: half the width of the analysis window used for the calculation
    :type win: int    

    :return T: Retrieved transmission image
    :rtype Ir: numpy ndarray
    """

    if np.shape(Is[:,:]) == ():
        sys.exit("No sample image was provided.")
    elif np.shape(Ir[:,:]) == ():
        sys.exit("No reference image was provided.")

    im_height, im_width = np.shape(Is[:,:])
    if (
        ROI_X + ROI_width > im_width
        or ROI_Y + ROI_height > im_height
        or ROI_width == 0
        or ROI_height == 0
    ):
        print(
            colored("Warning: Invalid ROI. The whole image WILL be processed", "yellow")
        )
        ROI_width = im_width
        ROI_height = im_height
        ans = input("Do you wish to continue? (Y/N)")
        if ans == "N" or ans == "n":
            sys.exit()
    #cdnc
    T = np.zeros((ROI_width - 2 * win, ROI_height - 2 * win))
    ROIx_idx = np.arange(ROI_X + win, (ROI_X + ROI_width) - win, 1)
    ROIy_idx = np.arange(ROI_Y + win, (ROI_Y + ROI_height) - win, 1)

    print("\nCalculating transmission image...")
    start = time.time()
    bar = progressbar.ProgressBar(
        maxval=ROI_width - 2 * win,
        widgets=[progressbar.Bar("=", "[", "]"), " ", progressbar.Percentage()],
    )
    bar.start()
    for i, ix in enumerate(ROIy_idx):
        for j, jx in enumerate(ROIx_idx):
            T[i, j] = np.mean(
                Is[(ix - win) : (ix + win), (jx - win) : (jx + win)]
            ) / np.mean(Ir[(ix - win) : (ix + win), (jx - win) : (jx + win)])
        bar.update(i + 1)
    bar.finish()
    end = time.time()
    print(f"\nFinished. Elapsed time: {(end - start):.2f} s.")

    return T


def calc_DarkField_XST(
    Is: np.ndarray = -1,
    Ir: np.ndarray = -1,
    ROI_X: int = 0,
    ROI_Y: int = 0,
    ROI_height: int = 0,
    ROI_width: int = 0,
    win: int = 3,
) -> np.ndarray:
    """
    Simple retrieval of the dark-field signal. It uses the method described in [1].
    Please note that this calculation assumes that the speckle displacements are
    smaller than 1 pixel or that they have been already compensated in the input
    images. If this conditions are not met the results will be meaningless.
    
    Author: Diego Rosich Velarde (Universidad Complutense de Madrid)
    Date: January 2023
    References:
    [1] Marie-Christine Zdora, Pierre Thibault, Franz Pfeiffer, and Irene Zanette , 
    "Simulations of x-ray speckle-based dark-field and phase-contrast imaging with 
    a polychromatic beam", Journal of Applied Physics 118, 113105 (2015) https://doi.org/10.1063/1.4931145
    
    :param Ir: Reference image
    :type Ir: numpy ndarray
    :param Is: Sample image
    :type Is: numpy ndarray
    :param ROI_X: x coordinate of the upper-left corner of the Region Of Interest that will be analysed
    :type ROI_X: int
    :param ROI_Y: y coordinate of the upper-left corner of the Region Of Interest that will be analysed
    :type ROI_Y: int
    :param ROI_height: Height of the Region Of Interest
    :type ROI_height: int
    :param ROI_width: width of the Region Of Interest
    :type ROI_Y: int
    :param win: half the width of the analysis window used for the calculation
    :type win: int    

    :return D: Retrieved dark-field image
    :rtype Ir: numpy ndarray
    """
    print("HOLA")
    if np.shape(Is[:,:]) == ():
        sys.exit("No sample image was provided.")
    elif np.shape(Ir[:,:]) == ():
        sys.exit("No reference image was provided.")

    im_height, im_width = np.shape(Is[:,:])
    if (
        ROI_X + ROI_width > im_width
        or ROI_Y + ROI_height > im_height
        or ROI_width == 0
        or ROI_height == 0
    ):
        print(
            colored("Warning: Invalid ROI. The whole image WILL be processed", "yellow")
        )
        ROI_width = im_width
        ROI_height = im_height
        ans = input("Do you wish to continue? (Y/N)")
        if ans == "N" or ans == "n":
            sys.exit()

    D = np.zeros((ROI_height - 2 * win, ROI_width - 2 * win))
    ROIy_idx = np.arange(ROI_Y + win, (ROI_Y + ROI_height) - win)
    ROIx_idx = np.arange(ROI_X + win, (ROI_X + ROI_width) - win)
    print(ROIx_idx)
    print(ROIy_idx)

    print("\nCalculating dark-field image...")
    start = time.time()
    #bar = progressbar.ProgressBar(
    #    maxval=ROI_width - 2 * win,
    #    widgets=[progressbar.Bar("=", "[", "]"), " ", progressbar.Percentage()],
    #)
    #bar.start()
    for i, ix in enumerate(ROIy_idx):
        for j, jx in enumerate(ROIx_idx):
            D[i, j] = (np.std(Is[(ix - win) : (ix + win), (jx - win) : (jx + win)]) / np.mean(Is[(ix - win) : (ix + win), (jx - win) : (jx + win)])
            ) / (
                np.std(Ir[(ix - win) : (ix + win), (jx - win) : (jx + win)])
               / np.mean(Ir[(ix - win) : (ix + win), (jx - win) : (jx + win)])
            )
        #bar.update(i + 1)
    #bar.finish()
    end = time.time()
    print(f"\nFinished. Elapsed time: {(end - start):.2f} s.")

    return D


def calc_dispMaps_XST(
    Is: np.ndarray = -1,
    Ir: np.ndarray = -1,
    ROI_X: int = 0,
    ROI_Y: int = 0,
    ROI_height: int = 0,
    ROI_width: int = 0,
    win: int = 3,
    pad: int = 2,
) -> np.ndarray:
    """
    Simple 2D correlation-based retrieval of the displacement maps. 
    It uses the method described in [1].
    This maps can then be converted to phase gradient images and finally integrated
    to yield the phase contrast image.
    Please note that this calculation assumes that the speckle displacements are
    smaller than 1 pixel or that they have been already compensated in the input
    images. If this conditions are not met the results will be meaningless.
    
    Author: Diego Rosich Velarde (Universidad Complutense de Madrid)
    Date: January 2023
    References:
    [1] Marie-Christine Zdora, Pierre Thibault, Franz Pfeiffer, and Irene Zanette , 
    "Simulations of x-ray speckle-based dark-field and phase-contrast imaging with 
    a polychromatic beam", Journal of Applied Physics 118, 113105 (2015) https://doi.org/10.1063/1.4931145
    
    :param Ir: Reference image
    :type Ir: numpy ndarray
    :param Is: Sample image
    :type Is: numpy ndarray
    :param ROI_X: x coordinate of the upper-left corner of the Region Of Interest that will be analysed
    :type ROI_X: int
    :param ROI_Y: y coordinate of the upper-left corner of the Region Of Interest that will be analysed
    :type ROI_Y: int
    :param ROI_height: Height of the Region Of Interest
    :type ROI_height: int
    :param ROI_width: width of the Region Of Interest
    :type ROI_Y: int
    :param win: half the width of the analysis window used for the calculation
    :type win: int    

    :return dispX: Retrieved displacement map in the x direction
    :rtype Ir: numpy ndarray
    :return dispY: Retrieved displacement map in the y direction
    :rtype Ir: numpy ndarray
    """
    if np.isscalar(Is) == True:
        sys.exit(colored("No sample image was provided.", "red"))
    elif np.isscalar(Ir) == True:
        sys.exit(colored("No reference image was provided.", "red"))

    im_height, im_width = np.shape(Is)
    if (
        ROI_X + ROI_width > im_width
        or ROI_Y + ROI_height > im_height
        or ROI_width == 0
        or ROI_height == 0
    ):
        print(
            colored("Warning: Invalid ROI. The whole image WILL be processed", "yellow")
        )
        ROI_width = im_width
        ROI_height = im_height
        ans = input("Do you wish to continue? (Y/N)")
        if ans == "N" or ans == "n":
            sys.exit()

    dispX = np.zeros((ROI_width - 2 * win, ROI_height - 2 * win))
    dispY = np.zeros((ROI_width - 2 * win, ROI_height - 2 * win))
    ROIx_idx = np.arange(ROI_X + win, (ROI_X + ROI_width) - win, 1)
    ROIy_idx = np.arange(ROI_Y + win, (ROI_Y + ROI_height) - win, 1)

    print("\nCalculating displacement maps...")
    start = time.time()
    bar = progressbar.ProgressBar(
        maxval=ROI_width - 2 * win,
        widgets=[progressbar.Bar("=", "[", "]"), " ", progressbar.Percentage()],
    )
    bar.start()
    for i, ix in enumerate(ROIy_idx):
        for j, jx in enumerate(ROIx_idx):
            win_r = Ir[(ix - win) : (ix + win), (jx - win) : (jx + win)]
            win_r_search = Ir[(ix - (win + pad)) : (ix + (win + pad)), (jx - (win + pad)) : (jx + (win + pad))]
            win_s_search = Is[(ix - (win + pad)) : (ix + (win + pad)), (jx - (win + pad)) : (jx + (win + pad))]

            c_r_r = utils_SBIPY.my_corr(win_r, win_r_search, mode = 'full')
            c_r_s = utils_SBIPY.my_corr(win_r, win_s_search, mode = 'full')
            

            y1, x1 = np.unravel_index(c_r_r.argmax(), c_r_r.shape)
            y2, x2 = np.unravel_index(c_r_s.argmax(), c_r_s.shape)

            dispX[i,j] = y2 - y1
            dispY[i,j] = x2 - x1
        bar.update(i + 1)
    bar.finish()
    end = time.time()
    print(f"\nFinished. Elapsed time: {(end - start):.2f} s.")

    return dispY, dispX
import sys
import emoji as em
import numpy as np
import PIL
import matplotlib.pyplot as plt
from PIL import Image

def load_images(Ir: str = "", Is: str = "", display: bool = True) -> np.ndarray:
    if Ir == "":
        sys.exit(
            em.emojize(
                "Invalid usage: missing input images path :anguished:", language="alias"
            )
        )
    elif Is == "":
        sys.exit(
            em.emojize(
                "Invalid usage: missing sample image path :grimacing:", language="alias"
            )
        )

    ref_path = Ir.strip()
    sample_path = Is.strip()

    try:
        Ir = np.array(Image.open(ref_path))
    except (FileNotFoundError, PIL.UnidentifiedImageError):
        sys.exit(
            "ERROR: reference image not found. Hint: Only .tif images are supported."
        )

    try:
        Is = np.array(Image.open(sample_path))
    except FileNotFoundError:
        sys.exit("ERROR: sample image not found. Hint: Only .tif images are supported.")

    hr, wr = np.shape(Ir)
    hs, ws = np.shape(Is)    

    Ir = np.nan_to_num(Ir)
    Is = np.nan_to_num(Is)

    #print(em.emojize("Image loaded correctly. :tada:", language="alias"))

    if display:
        print(
            em.emojize(
                "Displaying input images. To start calculating close the window. :wink:",
                language="alias",
            )
        )
        plt.subplot(1, 2, 1)
        plt.imshow(Ir, cmap="gray")
        plt.title("Reference image")
        plt.subplot(1, 2, 2)
        plt.imshow(Is, cmap="gray")
        plt.title("Sample image")
        plt.show()

    Is_final = np.zeros((hs, ws))
    Ir_final = np.zeros((hr, wr))
    Is_final = Is
    Ir_final = Ir
    Ir_final[Ir_final == 0] = np.finfo(float).eps
    Is_final[Is_final == 0] = np.finfo(float).eps

    return Ir_final, Is_final
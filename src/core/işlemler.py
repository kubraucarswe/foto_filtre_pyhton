import numpy as np
from PIL import Image as ımage


def yukle(yol: str) -> np.ndarray:
    return np.array(ımage.open(yol).convert("RGB"))

def kaydet(d: np.ndarray, yol: str) -> None:
    ımage.fromarray(d.astype(np.uint8)).save(yol)

def gri_tonlama(d: np.ndarray) -> np.ndarray:
    agirliklar = 0.299 * d[:, :, 0] + 0.587 * d[:, :, 1] + 0.114 * d[:, :, 2]
    return np.stack([agirliklar] * 3, axis=2)

def parlaklik(d: np.ndarray, miktar: int) -> np.ndarray:
    cikti = d.astype(np.int16) + miktar
    return np.clip(cikti, 0, 255).astype(np.uint8)

def negatif(d: np.ndarray) -> np.ndarray:
    return (255 -d).astype(np.uint8)

def esikleme(d: np.ndarray, t: int=128) -> np.ndarray:
    agirliklar=gri_tonlama(d)[:, :, 0]
    bw = np.where(agirliklar >= t, 255, 0).astype(np.uint8)
    return np.stack([bw] * 3, axis=2)

def sepya(d: np.ndarray) -> np.ndarray:
    agirliklar = gri_tonlama(d)[:, :, 0]
    sepya_r = np.clip(agirliklar * 1.2, 0, 255)
    sepya_g = np.clip(agirliklar * 1.0, 0, 255)
    sepya_b = np.clip(agirliklar * 0.8, 0, 255)
    return np.stack([sepya_r, sepya_g, sepya_b], axis=2).astype(np.uint8)

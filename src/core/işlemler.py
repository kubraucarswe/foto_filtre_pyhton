import numpy as np
from PIL import Image, ImageFilter, ImageDraw


def yukle(yol: str) -> np.ndarray:
    return np.array(Image.open(yol).convert("RGB"))

def kaydet(d: np.ndarray, yol: str) -> None:
    Image.fromarray(d.astype(np.uint8)).save(yol)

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

def bulaniklastirma(d: np.ndarray, yaricap: float=3) -> np.ndarray:
    im = Image.fromarray(d).filter(Image.Filter.GaussianBlur(yaricap))
    return np.array(im)

def kenar_bulma(d: np.ndarray) -> np.ndarray:
    im = Image.fromarray(d).convert("L").filter(Image.Filter.FIND_EDGES)
    return np.stack([np.array(im)] * 3, axis=2).astype(np.uint8)

def damga(d, metin='foto_filtre'):
    im = Image.fromarray(d).convert("RGBA")
    katman = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ciz = Image.ImageDraw.Draw(katman)
    ciz.rectangle([...], fill=(0,0,0,110))
    ciz.text([...], metin, fill=(255, 255, 255, 235))
    return np.array(Image.alpha_composite(im, katman).convert("RGB"))

def döndür(d: np.ndarray) -> np.ndarray:
    return np.rot90(d, k=-1).copy()


def aynalama(d: np.ndarray) -> np.ndarray:
    return np.fliplr(d).copy()

def keskinlestirme(d: np.ndarray) -> np.ndarray:
    im = Image.fromarray(d).filter(ImageFilter.SHARPEN)
    return np.array(im)

def sobel_kenar_bulma(d: np.ndarray) -> np.ndarray:
    # Görüntüyü gri tona dönüştür
    gri = gri_tonlama(d)[:, :, 0].astype(np.float32)

    # Sobel yatay ve dikey çekirdekleri
    sobel_x = np.array([
        [-1, 0, 1],
        [-2, 0, 2],
        [-1, 0, 1]
    ])

    sobel_y = np.array([
        [-1, -2, -1],
        [0, 0, 0],
        [1, 2, 1]
    ])

    # Görüntü boyutları
    yukseklik, genislik = gri.shape

    gx = np.zeros_like(gri)
    gy = np.zeros_like(gri)

    # Sobel filtreleme işlemi
    for y in range(1, yukseklik - 1):
        for x in range(1, genislik - 1):
            bolge = gri[y-1:y+2, x-1:x+2]

            gx[y, x] = np.sum(bolge * sobel_x)
            gy[y, x] = np.sum(bolge * sobel_y)

    # Kenar büyüklüğünü hesapla
    buyukluk = np.sqrt(gx**2 + gy**2)

    # 0-255 aralığına dönüştür
    buyukluk = np.clip(buyukluk, 0, 255).astype(np.uint8)

    # RGB görüntüye dönüştür
    return np.stack([buyukluk] * 3, axis=2)

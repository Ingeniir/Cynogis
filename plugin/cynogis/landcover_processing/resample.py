"""Rééchantillonnage OBIA par moyenne de blocs, NumPy seulement (sans QGIS ni GDAL).

Un pixel de travail = un bloc de k x k pixels natifs. Sa valeur est la moyenne des
seuls pixels natifs valides du bloc (arrondie à l'entier, 0..255) ; il est valide si au
moins la moitié des k² pixels natifs le sont. Les pixels hors du raster (bord droit ou
bas d'un dernier bloc incomplet) comptent comme invalides.
"""
from __future__ import annotations

MIN_VALID_FRACTION = 0.5


def block_mean(bands, valid, factor: int):
    """Moyenne par blocs des bandes, en ne comptant que les pixels valides.

    bands : tableau (B, H, W) d'entiers 0..255 ; valid : (H, W) booléen.
    H et W multiples de factor. Retour : (bandes uint8 (B, H/k, W/k), validité (H/k, W/k)).

    >>> import numpy as np
    >>> bands = np.array([[[10, 20, 200, 200], [30, 40, 200, 200]]], dtype=np.uint8)
    >>> valid = np.array([[True, True, True, False], [True, True, False, False]])
    >>> mean, ok = block_mean(bands, valid, 2)
    >>> mean.tolist(), ok.tolist()
    ([[[25, 200]]], [[True, False]])
    """
    import numpy as np

    count, height, width = bands.shape
    if height % factor or width % factor or valid.shape != (height, width):
        raise ValueError("Dimensions incompatibles avec le facteur de rééchantillonnage.")
    shape = (height // factor, factor, width // factor, factor)
    weights = valid.reshape(shape).sum(axis=(1, 3))
    sums = (bands.astype(np.float64) * valid).reshape((count, *shape)).sum(axis=(2, 4))
    means = sums / np.maximum(weights, 1)       # bloc sans pixel valide : 0, masqué
    validity = weights >= MIN_VALID_FRACTION * factor * factor
    return np.rint(means).astype(np.uint8), validity

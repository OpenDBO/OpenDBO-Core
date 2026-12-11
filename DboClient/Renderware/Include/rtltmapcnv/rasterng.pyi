# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtltmapcnv/rasterng.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtltmapcnv/rasterng.h` (12 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef RASTERNG_H  (preprocessor? i barely know her)
RASTERNG_H = True

void: "extern" = None
_rtltmapUVRemaperNonGreedy(RwImage *dstImg, RwTexCoords *dstUV, RwImage *srcImg, RwTexCoords *srcUV, RwReal rejectionSize)

# #endif /*RASTERNG_H*/

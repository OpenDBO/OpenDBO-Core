# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtltmapcnv/rasterg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtltmapcnv/rasterg.h` (12 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef RASTERG_H  (preprocessor? i barely know her)
RASTERG_H = True

void: "extern" = None
_rtltmapUVRemaperGreedy(RwImage *dstImg, RwTexCoords *dstUV, RwImage *srcImg, RwTexCoords *srcUV, RwReal rejectionSize)

# #endif /*RASTERG_H*/

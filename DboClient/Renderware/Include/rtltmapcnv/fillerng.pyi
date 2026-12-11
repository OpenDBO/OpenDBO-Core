# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtltmapcnv/fillerng.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtltmapcnv/fillerng.h` (11 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef FILLERNG_H  (preprocessor? i barely know her)
FILLERNG_H = True

void: "extern" = None
_rtltmapFillerNonGreedy(RwImage *dstImg, RwTexCoords *dstUV, RwRGBA *color, RwReal rejectionSize)

# #endif /*FILLERNG_H*/

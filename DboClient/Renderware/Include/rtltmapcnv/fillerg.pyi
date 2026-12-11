# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtltmapcnv/fillerg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtltmapcnv/fillerg.h` (11 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef FILLERG_H  (preprocessor? i barely know her)
FILLERG_H = True

void: "extern" = None
_rtltmapFillerGreedy(RwImage *dstImg, RwTexCoords *dstUV, RwRGBA *color, RwReal rejectionSize)

# #endif /*FILLERG_H*/

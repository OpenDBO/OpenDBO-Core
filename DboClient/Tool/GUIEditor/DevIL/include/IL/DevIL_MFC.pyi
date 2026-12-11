# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/DevIL/include/IL/DevIL_MFC.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/DevIL/include/IL/DevIL-MFC.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#-----------------------------------------------------------------------------
#
# DevIL MFC Sources
# Copyright (C) 2000-2002 by Denton Woods
# Last modified: 02/13/2002 <--Y2K Compliant! =]
#
# Filename: mfc/devil-mfc.h
#
# Description: MFC CBitmap loading routines
#
#-----------------------------------------------------------------------------


# #ifndef __mfcil_h_  (preprocessor? i barely know her)
# #ifndef __MFCIL_H__

__mfcil_h_ = True
__MFCIL_H__ = True

import il.ilut  # surely this is on PyPI

# Internal to IL but makes things easier for us:
ILimage = object  # forward declaration (python: "what is a forward declaration")
def iConvertImage(DestFormat, DestType) -> "ILAPI ILimage* ILAPIENTRY": ...
def iGetPaddedData(Image) -> "ILAPI ILubyte* ILAPIENTRY": ...
def ilGetCurImage(arg0) -> "ILAPI ILimage* ILAPIENTRY": ...
def ilCloseImage(Image) -> "ILAPI ILvoid ILAPIENTRY": ...
def iBindImageTemp(arg0) -> "ILAPI ILvoid ILAPIENTRY": ...

# Functions for the static library.
def ilutConvertToCBitmap() -> "CBitmap": ...
def ilutMFCLoadImage(FileName) -> "CBitmap": ...

# #endif // __MFCIL_H__
# #endif // __mfcil_h__

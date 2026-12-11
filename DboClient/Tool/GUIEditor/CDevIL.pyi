# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/CDevIL.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/CDevIL.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#-----------------------------------------------------------------------------
# Name: class CDevIL
# Desc: Loads one image into 32-bit BGRA pixels, top row first.
#
#       It used the DevIL SDK, which only ships for x86; it now reads the
#       image through the Windows Imaging Component (DDS, PNG, BMP, JPEG...).
#
# 2006.01.16 Peessi@hitel.net
#-----------------------------------------------------------------------------

# #ifndef	__CDEVIL_H__  (preprocessor? i barely know her)
__CDEVIL_H__ = True

import windows  # surely this is on PyPI
import vector  # surely this is on PyPI

class CDevIL:
    # protected:  (we are all consenting adults here)

    self.m_nWidth: "INT" = None
    self.m_nHeight: "INT" = None
    self.m_nBytes: "INT" = None  # bytes per pixel, always 4 once loaded

    self.m_vecPic: "list" = None  # BGRA pixels, top row first
    self.m_pPic: "BYTE" = None  # m_vecPic data, NULL when nothing is loaded

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def ClearMember(self) -> None: ...

    def Load(self, szFilename) -> "BOOL": ...
    def Unload(self) -> None: ...

    # Operation
    def GetPixel(self, x, y, pRed, pGreen, pBlue, pAlpha) -> "BOOL": ...

    # query
    def IsLoaded(self) -> "BOOL":
        return m_pPic != None

    # access
    def GetWidth(self) -> "INT":
        return m_nWidth
    def GetHeight(self) -> "INT":
        return m_nHeight
    def GetBytesPerPixel(self) -> "INT":
        return m_nBytes

# #endif // __CDEVIL_H__

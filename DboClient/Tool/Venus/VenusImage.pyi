# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusImage.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/VenusImage.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

import vector  # surely this is on PyPI

#
# \brief A picture file in memory, as the dialogs of the editor draw it: 24-bit BGR rows from the bottom up,
# each padded to four bytes like the bits of a DIB.
#
# Reads through the Windows Imaging Component (dds, png, bmp, jpg); it replaces the GFL library, which only exists for x86.
class CVenusImage:
    # public:  (we are all consenting adults here)
    #/ Reads a picture file; FALSE leaves the image empty.
    def Load(self, pszPathName) -> "BOOL": ...

    #/ Scales the picture to the size, bilinear.
    def Resize(self, nWidth, nHeight) -> None: ...

    #/ Draws the whole picture stretched to the rectangle.
    def Draw(self, hDC, x, y, nWidth, nHeight) -> None: ...

    def IsEmpty(self) -> "BOOL":
        return m_vecBits.empty()
    def GetWidth(self) -> "int":
        return m_nWidth
    def GetHeight(self) -> "int":
        return m_nHeight

    # private:  (we are all consenting adults here)
    def GetStride(self) -> "int":
        return (m_nWidth * 3 + 3) & ~3

    self.m_nWidth = 0
    self.m_nHeight = 0
    self.m_vecBits: "list" = None

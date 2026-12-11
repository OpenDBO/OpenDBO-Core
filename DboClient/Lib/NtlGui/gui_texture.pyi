# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_texture.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_texture.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_TEXTURE_H__  (preprocessor? i barely know her)
__GUI_TEXTURE_H__ = True

from gui_define import *  # noqa: F403 (it is fine)

START_GUI

class CTexture:
    # private:  (we are all consenting adults here)



    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Load(self, pFileName) -> "bool": ...
    def Load(self, pRwTexture) -> "bool": ...
    def Unload(self, arg1) -> "VOID": ...

    def GetName(self, arg1) -> "char": ...
    def GetWidth(self, arg1) -> "int": ...
    def GetHeight(self, arg1) -> "int": ...
    def GetStride(self, arg1) -> "int": ...
    def GetFormat(self, arg1) -> "int": ...
    def IsMaskColor(self, nX, nY, dwMaskColor=0) -> "bool": ...

    def LockWrite(self, arg1) -> "char": ...
    def UnLock(self, arg1) -> "VOID": ...

    def FillClear(self, arg1) -> "VOID": ...

    def GetTexture(self, arg1) -> "RwTexture": ...

    def IsValid(self, arg1) -> "bool": ...

    # private:  (we are all consenting adults here)

    self.m_pTexture: "RwTexture" = None

END_GUI

# #endif

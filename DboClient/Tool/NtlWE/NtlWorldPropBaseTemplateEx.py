# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWorldPropBaseTemplateEx.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWorldPropBaseTemplateEx.cpp` (116 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlWEFrm import *  # noqa: F403 (it is fine)

from NtlWorldPropBaseTemplateEx import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# CNtlWorldPropBaseTemplateEx
#////////////////////////////////////////////////////////////////////////

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def UpdatePropertyPosInWorld(self, vPos) -> None:
    if IsLoaded(GetIndexPosInWorld(vPos)):
        UpdatePropertyPosInLoadedWorld(vPos)
    else:
        UpdatePropertyPosInUnloadedWorld(vPos)

def SetARGB(self, _pImg, x, y, RGBA) -> None:
    RwImgW = RwImageGetWidth(_pImg)
    RwImgH = RwImageGetHeight(_pImg)

    NTL_ASSERTE((x < RwImgW) and (x >= 0))
    NTL_ASSERTE((y < RwImgH) and (y >= 0))

    pDest: "DWORD" = None
    pBits = RwImageGetPixels(_pImg)

    pDest = pBits + (RwImgW * y) + x
    (*pDest) = (RGBA.alpha << 24) | (RGBA.blue << 16) | (RGBA.green << 8) | (RGBA.red << 0)

def GetARGB(self, _pImg, x, y, RGBA) -> None:
    RwImgW = RwImageGetWidth(_pImg)
    RwImgH = RwImageGetHeight(_pImg)

    NTL_ASSERTE((x < RwImgW) and (x >= 0))
    NTL_ASSERTE((y < RwImgH) and (y >= 0))

    # Pixel format for RwImage:
    # Red		: bits 00 - 07
    # Green	: bits 08 - 15
    # Blue		: bits 16 - 23
    # Alpha	: bits 24 - 31

    pDest: "DWORD" = None
    Texel: "DWORD" = None
    pBits = RwImageGetPixels(_pImg)

    pDest = pBits + (RwImgW * y) + x
    Texel = (*pDest)
    RGBA.alpha = ((Texel & 0xff000000) >> 24)
    RGBA.blue = ((Texel & 0x00ff0000) >> 16)
    RGBA.green = ((Texel & 0x0000ff00) >> 8)
    RGBA.red = ((Texel & 0x000000ff) >> 0)

#////////////////////////////////////////////////////////////////////////
# CNtlWorldPropBaseTemplateExSector
#////////////////////////////////////////////////////////////////////////

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetIndexPosInWorld(self, vPos) -> "RwInt32":
    return dGETMGR().GetSectorIdx(vPos)

def IsLoaded(self, iIndex) -> "RwBool":
    return dGETMGR().IsSectorLoaded(iIndex)

#////////////////////////////////////////////////////////////////////////
# CNtlWorldPropBaseTemplateExField
#////////////////////////////////////////////////////////////////////////

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetIndexPosInWorld(self, vPos) -> "RwInt32":
    return dGETMGR().GetFieldIdx(vPos)

def IsLoaded(self, iIndex) -> "RwBool":
    return dGETMGR().IsFieldLoaded(iIndex)

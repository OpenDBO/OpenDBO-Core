# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLPlantProperty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLPlantProperty.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __NTL_PLPLANT_PROPERTY_H__  (preprocessor? i barely know her)
__NTL_PLPLANT_PROPERTY_H__ = True

from NtlPLProperty import *  # noqa: F403 (it is fine)

#
# \ingroup NtlPresentation
# CNtlPLPlant에 해당하는 property class이다.
# property data는 xml file로 작성되어져 있다.
#

class CNtlPLPlantProperty(CNtlPLProperty):
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sPLANT_PROP:
        self.strName: "str" = None
        self.iNumMin: "RwInt32" = None
        self.iNumMax: "RwInt32" = None
        self.fScaleMin: "RwReal" = None
        self.fScaleMax: "RwReal" = None
        self.bIsRotationTerrain: "RwBool" = None
        self.vecstrResourceName: "list" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Load(self, pDoc, pNode) -> "RwBool": ...
    def Save(self, pDoc, pNode) -> "RwBool": ...

    def SetResourceFilePath(self, pName) -> None:
        m_strResourceFilePath = pName
    def GetResourceFilePath(self) -> "RwChar":
        return m_strResourceFilePath.c_str()

    def SetTextureFilePath(self, pName) -> None:
        m_strTextureFilePath = pName
    def GetTextureFilePath(self) -> "RwChar":
        return m_strTextureFilePath.c_str()

    def SetClipDistance(self, fDist) -> None:
        m_fClipDistance = fDist
    def GetClipDistance(self) -> "RwReal":
        return m_fClipDistance

    # public:  (we are all consenting adults here)
    PROPERTY_MAP = dict
    PROPERTY_MAP_IT = PROPERTY_MAP.iterator
    self.m_mapProperty: "PROPERTY_MAP" = None

    # protected:  (we are all consenting adults here)
    self.m_strResourceFilePath: "str" = None
    self.m_strTextureFilePath: "str" = None
    self.m_fClipDistance: "RwReal" = None

# #endif

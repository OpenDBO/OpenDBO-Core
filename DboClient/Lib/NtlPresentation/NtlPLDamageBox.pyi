# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLDamageBox.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLDamageBox.h` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLDamageBox.h
# Author		: HyungSuk Jang
# Copyright	: (주)NTL
# Date			: 2005. 11. 28
# Abstract		: Presentation layer damage box entity class
#
# Desc         :
#

# #ifndef __NTL_PLDAMAGEBOX_H__  (preprocessor? i barely know her)
__NTL_PLDAMAGEBOX_H__ = True

from NtlPLEntity import *  # noqa: F403 (it is fine)

@dataclass  # was a struct
class SPLDamageBoxCreateParam(SPLEntityCreateParam):
    self.uiDamage: "RwUInt32" = None
    self.iClolorType: "RwInt32" = None

class AnonymousEnum7452(IntEnum):
    DAMAGEBOX_COLOR_PC = auto()
    DAMAGEBOX_COLOR_MOB = auto()
    DAMAGEBOX_COLOR_PC_HEAL = auto()
    DAMAGEBOX_COLOR_MOB_HEAL = auto()
    MAX_DAMAGEBOX_COLOR = auto()

class AnonymousEnum8772(IntEnum):
    MAX_DAMAGEBOX_IMAGE_COUNT = 10


class CNtlPLDamageBox(CNtlPLEntity):
    # private:  (we are all consenting adults here)

    static RwTexture *m_ppTexture[MAX_DAMAGEBOX_COLOR][MAX_DAMAGEBOX_IMAGE_COUNT]

    self.m_fLifeTime: "RwReal" = None
    self.m_iImageCount: "RwInt32" = None
    self.m_byColorType: "RwUInt8" = None
    self.m_byImageIdx = [None] * 10  # was RwUInt8[10]

    self.m_vCurrPos: "RwV3d" = None
    RwV3d m_vPos[MAX_DAMAGEBOX_IMAGE_COUNT][4]
    RwIm3DVertex m_Vertices[MAX_DAMAGEBOX_IMAGE_COUNT][4]
    self.m_matWorld: "RwMatrix" = None

    # private:  (we are all consenting adults here)

    def VertexAssin(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def CreateResource(self) -> None: ...
    def DestroyResource(self) -> None: ...

    def Create(self, pParam=None) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> "RwBool": ...
    def Render(self) -> "RwBool": ...
    def SetProperty(self, pData) -> "RwBool": ...

    def __operator__6e_65_77__(self, size) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...



# #endif

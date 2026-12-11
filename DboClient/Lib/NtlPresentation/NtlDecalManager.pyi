# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlDecalManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlDecalManager.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlDecalManager.h
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2005. 12. 12 (Prototype 형석씨가 만든거 복사)
# Abstract		: Decal Shadow Class
#
# Desc         :
#
# #ifndef _NTL_DECAL_MANAGER_  (preprocessor? i barely know her)
_NTL_DECAL_MANAGER_ = True

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rpcollis import *  # noqa: F403 (it is fine)

MAX_DECAL_IM3D = 5000

class CNtlDecalManager:
    # private:  (we are all consenting adults here)

    self.m_matTrans: "RwMatrix" = None
    self.m_nIm3DBufferCnt: "RwUInt32" = None
    self.m_pIm3DBuffer = [None] * MAX_DECAL_IM3D  # was RwIm3DVertex[MAX_DECAL_IM3D]

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def RwRender(self, pWorld, pCamera, pPos, fIntersectionRadius, fScale, fVisibleSquaredDist, pTexture) -> None: ...
    def TerrainRender(self, pWorld, pCamara, pPos, size, fVisibleSquaredDist, pTexture) -> None: ...

    def SetAlpha(self, byAlpha) -> None: ...
    def SetColor(self, byRed, byGreen, byBlue) -> None: ...

def GetDecalManager() -> "CNtlDecalManager": ...

# #endif

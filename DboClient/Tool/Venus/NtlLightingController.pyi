# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/NtlLightingController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/NtlLightingController.h` (78 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	CNtlLightingController.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************
# pragma once: Python only imports a module once, so this is now a feature

from ..ntllighting import *  # noqa: F403 (it is fine)

#-------------------------------------------------------------
# texture name

LIGHTNING_TEX_NAME = "lightning"
LIGHTNING_GLOW_TEX_NAME = "lightning_glow"
LIGHTNING_FLASH_TEX_NAME = "lightning_flash"
LIGHTNING_CLOUDFLASH_TEX_NAME = "lightning_cloudflash"

#-------------------------------------------------------------
# 번개 속성.

LIGHTNING_LEVEL = 5
LIGHTNING_SUBCOUNT = 2
LIGHTNING_SRATIO = 0.2 // start width
LIGHTNING_ERATIO = 0.2 // end width
LIGHTNING_AMP = 1.0 // 번개가 옆으로 벗어나는 단위
LIGHTNING_ROUGH = 1.0 // 번개가 찢어지는 단위


LIGHTNING_SHOW_TIME = 30.0


class CNtlLightingController:
    # private:  (we are all consenting adults here)
    class AnonymousEnum587(IntEnum):
        MAX_RANDOM_VALUE = 20

    class AnonymousEnum4032(IntEnum):
        LIGHTNING_NONE = auto()
        LIGHTNING_READY = auto()
        LIGHTNING_ACTIVE = auto()
        LIGHTNING_DESTROY = auto()


    self.m_fActiveTime: "RwReal" = None
    self.m_fCurrTime: "RwReal" = None
    self.m_nState: "RwInt32" = None
    self.m_nRVIdx: "RwInt32" = None
    self.m_pLightning: "CNtlLighting" = None


    # private:  (we are all consenting adults here)
    def FindEmpty(self) -> "RwInt32": ...
    def CreateLighting(self, fWitdh, fDelayTime, vStart, bRandom) -> "CNtlLighting": ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def CreateData(self) -> "HRESULT": ...
    def DeleteData(self) -> "HRESULT": ...

    def FrameMove(self, matView, fElapsedTime) -> "HRESULT": ...

    def Render(self) -> "HRESULT": ...

    def EnterState(self, nState) -> None: ...
    def ExitState(self, nState) -> None: ...
    def SetState(self, nState) -> None: ...

    def Active(self, bActive, dwSeed, fElapsedTime) -> None: ...

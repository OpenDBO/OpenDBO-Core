# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLSkyDragon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLSkyDragon.h` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __NTL_PLSKYDRAGON_H__  (preprocessor? i barely know her)
__NTL_PLSKYDRAGON_H__ = True


from NtlPLSky import *  # noqa: F403 (it is fine)


class eCUR_FADE_STATUS(IntEnum):
    eCFS_NOTHING = 0
    eCFS_IN = auto()
    eCFS_OUT = auto()

dSKY_DRAGON_FADE_VARIATION_TIME = (2.0)


dSKY_DRAGON_LAYER0_ROTATION_SPEED = (+0.003)
dSKY_DRAGON_LAYER1_ROTATION_SPEED = (+0.005)
dSKY_DRAGON_LAYER2_ROTATION_SPEED = (-0.002)


class CNtlPLSkyDragon(CNtlPLSky):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pParam=None) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> "RwBool": ...
    def HandleEvents(self, pMsg) -> None: ...
    def UpdateFieldVariation(self, fElapsed) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_CFSIdx: "eCUR_FADE_STATUS" = None

    # protected:  (we are all consenting adults here)
    def FadeLerp(self, _CFS, _pAtom, _STime, _ETime) -> "VOID": ...
    def VisibilitySwitch(self, _Switch) -> "VOID": ...
    def VisibilitySwitchOfMainSky(self, _Switch) -> "VOID": ...

    # public:  (we are all consenting adults here)

    # Dragon appearance direction
    def FadeIn(self) -> "VOID": ...

    # Dragon disappearance direction
    def FadeOut(self) -> "VOID": ...

    def GetFadeStatus(self) -> "eCUR_FADE_STATUS":
        return m_CFSIdx

# #endif //__NTL_PLSKYDRAGON_H__

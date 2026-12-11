# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlAnimChannel.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlAnimChannel.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __NTL_ANIM_CHANNEL_H__  (preprocessor? i barely know her)
__NTL_ANIM_CHANNEL_H__ = True

from NtlInstanceAnimData import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

# !
# \Animation
# Animation Channel(하나)를 처리 한다.
#
class CNtlAnimChannel:
    # public:  (we are all consenting adults here)
    def __init__(self, FALSE):
        pass
    def __del__(self):
        pass

    # protected:  (we are all consenting adults here)
    self.m_pHierarchy: "RpHAnimHierarchy" = None  #/< Hierarchy
    self.m_pAnimData: "SInstanceAnimData" = None  #/< Animation Instance Data Reference

    self.m_bLoop: "RwBool" = None  #/< Loop Animation
    self.m_bAnimEnd: "RwBool" = None  #/< Loop가 아닐경우 Animation이 끝났는지

    # public:  (we are all consenting adults here)
    def Create(self, pBaseHierarchy) -> "RwBool": ...
    def Update(self, fElapsed) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def GetHierarchy(self) -> "RpHAnimHierarchy": ...  #/< Get Hierarchy

    def SetAnimData(self, pInstanceAnimData) -> None: ...  #/< Set AnimData
    def GetAnimData(self) -> "SInstanceAnimData": ...  #/< Get AnimData

    def SetLoop(self, bLoop) -> None:
        m_bLoop = bLoop
    def GetLoop(self) -> "RwBool":
        return m_bLoop

    def SetAnimEnd(self, bAnimEnd) -> None:
        m_bAnimEnd = bAnimEnd
    def GetAnimEnd(self) -> "RwBool":
        return m_bAnimEnd

# #endif

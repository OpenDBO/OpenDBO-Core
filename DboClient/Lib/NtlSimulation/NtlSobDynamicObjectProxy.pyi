# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobDynamicObjectProxy.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobDynamicObjectProxy.h` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: CNtlSobDynamicObjectProxy
# Author		: Haesung, Cho
# Copyright		: (주)NTL
# Date			: 2008. 12. 16
# Abstract		: Simulation Dynamic object proxy
#
# Desc         :
#

# #ifndef __NTL_SOB_DYNAMIC_OBJECT_PROXY_H__  (preprocessor? i barely know her)
__NTL_SOB_DYNAMIC_OBJECT_PROXY_H__ = True

from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlPLPlayerName import *  # noqa: F403 (it is fine)

CNtlShareTargetMark = object  # forward declaration (python: "what is a forward declaration")

class CNtlSobDynamicObjectProxy(CNtlSobProxy):
    # public:  (we are all consenting adults here)

    def DECLEAR_MEMORY_POOL(self, arg1, arg2):

        def __init__(self): ...
    def __del__(self): ...

    def Create(self, uiCompType) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, msg) -> None: ...

    # public:  (we are all consenting adults here)
    def SetPosition(self, pPos) -> None: ...
    def SetDirection(self, pDir) -> None: ...
    def GetDirection(self) -> "RwV3d": ...
    def SetAngleY(self, fAngle) -> None: ...

    # public:  (we are all consenting adults here)
    def GetPLMainEntity(self) -> "CNtlPLEntity": ...
    def GetPLEntityWidth(self) -> "RwReal": ...
    def GetPLEntityHeight(self) -> "RwReal": ...
    def GetPLEntityDepth(self) -> "RwReal": ...

    # 이름
    def EnableNameVisible(self, bVisible) -> None: ...
    def SetNameColor(self, pwcName, color) -> None: ...


    # protected:  (we are all consenting adults here)
    def CreateDynamicObject(self, vLoc, uiDynamicObjectTblIdx) -> "CNtlPLObject": ...
    def DestroyDynamicObject(self) -> None: ...

    def CreatePLObjectName(self) -> None: ...
    def DestroyPLObjectName(self) -> None: ...

    def CreatePLTargetMark(self) -> None: ...
    def DestroyPLTargetMark(self) -> None: ...

    #/ 공유 타겟 마크
    def SobShareTargetSelectHandler(self, pMsg) -> None: ...  #/< 공유 타겟 마크 설정 이벤트 처리
    def SobShareTargetReleaseHandler(self, pMsg) -> None: ...  #/< 공유 타겟 마크 해제 이벤트 처리
    def CreateShareTargetMark(self, bySlot, type) -> None: ...
    def DeleteShareTargetMark(self) -> None: ...

    def UpdateState(self, byState) -> None: ...


    # protected:  (we are all consenting adults here)
    self.m_pPLDynamicObject: "CNtlPLObject" = None  #/< Dynamic object
    self.m_pPLDynamicObjectName: "CNtlPLPlayerName" = None  #/< Dynamic object name
    self.m_pTargetMark: "CNtlPLEntity" = None  #/< Dynamic object target mark
    self.m_pShareTargetMark: "CNtlShareTargetMark" = None  #/< 공유 타겟 마크

    self.m_fObjectWidth: "RwReal" = None  #/< Object Width
    self.m_fObjectHeight: "RwReal" = None  #/< Object Height
    self.m_fObjectDepth: "RwReal" = None  #/< Object depth

    self.m_byMainState: "RwUInt8" = None


def GetPLMainEntity(self) -> "CNtlPLEntity":
    return CNtlPLEntity( m_pPLDynamicObject )


# #endif

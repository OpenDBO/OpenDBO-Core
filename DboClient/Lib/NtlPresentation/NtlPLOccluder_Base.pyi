# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLOccluder_Base.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLOccluder_Base.h` (91 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPLEntity import *  # noqa: F403 (it is fine)

dPL_OCCLUDER_OFFSET_Y = 0.5

class EPLOccluderType(IntEnum):
    EPLOCCLUDER_BASE = 0
    EPLOCCLUDER_QUAD = auto()

class EPLOccluderPlaneType(IntEnum):
    EPLOCCLUDER_PLANE_ONESIDE = 0
    EPLOCCLUDER_PLANE_TWOSIDE = auto()
    EPLOCCLUDER_PLANE_BILLBOARD = auto()  # 실제 빌보드는 아니다. 카메라 포지션 방향(Y)로 회전한다.

class EPLOccluderFuncFlag(IntEnum):
    EPLOCCLUDER_FUNC_PVS = 0x00000001  # PVS 일 경우는 아래 플래그와는 상관 없이 동작한다.
    EPLOCCLUDER_FUNC_TERRAIN = 0x00000002
    EPLOCCLUDER_FUNC_OBJECT = 0x00000004
    EPLOCCLUDER_FUNC_CHARACTER = 0x00000008
    EPLOCCLUDER_FUNC_PORTAL = 0x00000010

class CNtlPLOccluder_Base(CNtlPLEntity):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    @abstractmethod
    def Create(self, pParam=None) -> "RwBool": ...
    @abstractmethod
    def Destroy(self) -> None: ...

    def Update(self, fElapsed) -> "RwBool": ...

    # 면의 성질에 따른 업데이트
    @abstractmethod
    def UpdateOneside(self, fElapsed) -> "RwBool": ...
    @abstractmethod
    def UpdateTwoside(self, fElapsed) -> "RwBool": ...
    @abstractmethod
    def UpdateBillboard(self, fElapsed) -> "RwBool": ...

    def Render(self) -> "RwBool": ...

    def SetProperty(self, pData) -> "RwBool": ...

    @abstractmethod
    def GetOccluderType(self) -> "RwUInt32": ...

    @abstractmethod
    def OccluderTestSphere(self, pSphere) -> "RwBool": ...
    @abstractmethod
    def OccluderTestBox(self, pBox) -> "RwBool": ...

    # VisibilityTest를 통과 한다면 Update에서 Manager에 등록하게 된다.
    @abstractmethod
    def VisibilityTest(self) -> "RwBool": ...

    @abstractmethod
    def Pick(self, pfDist, piIndex=None) -> "RwBool": ...

    @abstractmethod
    def PVSTest(self, pvStart, pvEnd) -> "RwBool": ...

    def IsRunable(self) -> "RwBool":
        return m_bRunable
    def IsOccluderFuncFlag(self, eFlag) -> "RwBool":
        return m_eOccluderFlag & eFlag
    def SetOccluderFuncFlag(self, eFlag) -> None: ...
    def SetOccluderFuncFlag(self, eFlag, bFlag) -> None: ...
    def GetOccluderFuncFlag(self) -> "RwUInt32":
        return m_eOccluderFlag

    def SetPosition(self, pPos) -> None:
        m_vPos = *pPos
    def GetPosition(self) -> "RwV3d":
        return m_vPos

    def SetOccluderPlaneType(self, eType) -> None:
        m_ePlaneType = eType
    def GetOccluderPlaneType(self) -> "RwUInt32":
        return m_ePlaneType

    # #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)
    def SetToolUI(self, bBool, iIndex=-1) -> None:
        m_bToolUI = bBool
        m_iIndexPicked = iIndex
    def SetOccluderPVS(self, bPVS) -> None: ...
    # #endif

    # protected:  (we are all consenting adults here)
    self.m_vPos: "RwV3d" = None
    self.m_bRunable: "RwBool" = None
    self.m_ePlaneType: "RwUInt32" = None

    self.m_eOccluderFlag: "RwUInt32" = None

    # #ifdef dNTL_WORLD_TOOL_MODE
    # public:  (we are all consenting adults here)
    self.m_bToolUI: "RwBool" = None
    self.m_iIndexPicked: "RwInt32" = None
    # #endif

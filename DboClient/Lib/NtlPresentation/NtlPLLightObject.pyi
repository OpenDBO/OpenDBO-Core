# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLLightObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLLightObject.h` (128 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from ceventhandler import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)

from NtlWorldRpLightManager import *  # noqa: F403 (it is fine)

from NtlPLAttach import *  # noqa: F403 (it is fine)
from NtlPLDecal import *  # noqa: F403 (it is fine)

@dataclass  # was a struct
class SPLLightObjectCreateParam(SPLEntityCreateParam):
    self.rpLightType: "RpLightType" = None
    self.rgbafColor: "RwRGBAReal" = None
    self.vRotate: "RwV3d" = None
    self.fRadius: "RwReal" = None
    self.fAngle: "RwReal" = None
    self.bRealLight: "RwBool" = None

    self.bDecal: "RwBool" = None  # Decal을 출력 할지
    self.bWorldLight: "RwBool" = None  # WorldLightColor 연산에 포함 시킬지

class CNtlPLLightObject(CNtlPLAttach, CNtlWorldRpLightProxy):
    self.s_fPLLightObjectIpTimeIn: "RwReal" = None
    self.s_fPLLightObjectIpTimeOut: "RwReal" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def SetProperty(self, pData) -> "RwBool": ...

    def Create(self, pParam=None) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> "RwBool": ...
    def Render(self) -> "RwBool": ...

    def GetPosition(self) -> "RwV3d":
        return m_vPosition
    def GetRotate(self) -> "RwV3d":
        return &m_vRotate

    def SetPosition(self, pPos) -> None: ...
    def SetRotate(self, fXAngle, fYAngle, fZAngle) -> None: ...

    def OnUpdate(self, pLight, fElapsed) -> None: ...
    def OnRender(self, pLight) -> None: ...
    def OnRequestRemoveRpLight(self, pRpLight) -> None: ...

    def OnAddRpLight(self, pRpLight) -> None: ...
    def OnRemoveRpLight(self, pRpLight) -> None: ...

    def SetMatrix(self, matWorld) -> None: ...
    def GetMatrix(self) -> "RwMatrix": ...

    # public:  (we are all consenting adults here)
    def GetColor(self) -> "RwRGBAReal":
        return m_rgbafColor
    def GetAngle(self) -> "RwReal":
        return m_fAngle
    def GetRadius(self) -> "RwReal":
        return m_fRadius[2]
    def GetLightType(self) -> "RpLightType":
        return m_rpLightType
    def IsRealLight(self) -> "RwBool":
        return m_bRealLight

    def SetRealLight(self, bBool) -> "VOID": ...
    def SetRadius(self, fRadius) -> "VOID": ...
    def SetAngle(self, fAngle) -> "VOID": ...
    def SetColor(self, rgbafColor) -> "VOID": ...

    def SetEnableWorldLight(self, bWorldLight) -> None:
        if (m_bRealLight) { m_bWorldLight = bWorldLight
        }

    def CreateDecal(self) -> None: ...
    def DeleteDecal(self) -> None: ...
    def UpdateDecal(self) -> None: ...
    def UpdateDecalPoint(self) -> None: ...
    def UpdateDecalSpot(self) -> None: ...
    def UpdateDecalSoftSpot(self) -> None: ...

    def IsEnabledDecal(self) -> "RwBool": ...
    def IsEnabledWorldLight(self) -> "RwBool": ...

    def GetWorldLightColorf(self, pvPos, pclrfOut, pUserData) -> "RwBool": ...

    # #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)
    self.s_pPLLightObjectSelected: "CNtlPLLightObject" = None
    self.s_bVisibleLine: "RwBool" = None
    self.s_bVisiblePlane: "RwBool" = None
    self.s_fDummyScale: "RwReal" = None

    def SetToolUI(self, pPLLightObject) -> None: ...
    def SetVisibleUI(self, bLine, bPlane) -> None: ...
    def GetVisibleUI(self, bLine, bPlane) -> None: ...
    def SetDummyScale(self, fScale) -> None: ...
    def GetDummyScale(self) -> "RwReal": ...
    def SaveSwapFile(self, x, y, z) -> None: ...
    def LoadSwapFile(self, x, y, z) -> None: ...
    def Pick(self, fDist) -> "RwBool": ...
    # #endif

    # protected:  (we are all consenting adults here)
    def SetTransform(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_rpLightType: "RpLightType" = None
    self.m_bRealLight: "RwBool" = None

    self.m_pLight: "RpLight" = None
    self.m_rgbafColor: "RwRGBAReal" = None
    self.m_vRotate: "RwV3d" = None
    self.m_vPosition: "RwV3d" = None
    self.m_fRadius = [None] * 3  # was RwReal[3]  # cur / start / original
    self.m_fAngle: "RwReal" = None
    self.m_fInterpolationTime: "RwReal" = None

    self.m_eFadeType: "RwInt32" = None

    self.m_matParant: "RwMatrix" = None

    # Decal
    self.m_pNtlPLDecal: "CNtlPLDecal" = None
    self.m_bWorldLight: "RwBool" = None

    # #ifdef dNTL_WORLD_TOOL_MODE
    self.m_pAtomicCtlPt: "RpAtomic" = None
    self.m_fRealLightColorTime: "RwReal" = None
    self.m_bRealLightColor: "RwBool" = None
    # #endif

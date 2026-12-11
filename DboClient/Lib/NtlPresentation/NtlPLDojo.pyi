# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLDojo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLDojo.h` (157 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPLEntity import *  # noqa: F403 (it is fine)

from NtlPLAttach import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)

from NtlPLEmblemMaker import *  # noqa: F403 (it is fine)


# 꼭 지켜야 하는 규칙.
# Update Return Value는 Controller 작업이 완료되면 FALSE, 작업 중이면 TRUE를 retrun 한다.
class CNtlPLObjectController:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Init(self, pNtlPLOjbect) -> None: ...
    def Update(self, fElapsed) -> "RwBool": ...
    def Free(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_pNtlPLObject: "CNtlPLObject" = None

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlPLObjectControllerFade(CNtlPLObjectController):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> "RwBool": ...
    def Free(self) -> None: ...

    def SetParam(self, fTime, fColorS, fColorE, bAutoDelete) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_bAutoDelete: "RwBool" = None

    self.m_fTime: "RwReal" = None
    self.m_fTimeCur: "RwReal" = None
    self.m_fColorS: "RwReal" = None
    self.m_fColorE: "RwReal" = None

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
dPL_DOJO_RES_NAME_LEN = (128)
dPL_DOJO_MAX_LEVEL = (8)

@dataclass  # was a struct
class SPLDojoCreateParam(SPLEntityCreateParam):
    self.iDojoID: "RwInt32" = None

    self.fFadeInTime: "RwReal" = None
    self.fFadeOutTime: "RwReal" = None

    RwChar acObjectName[dPL_DOJO_MAX_LEVEL][dPL_DOJO_RES_NAME_LEN]
    RwChar acEffectNameUp[dPL_DOJO_MAX_LEVEL][dPL_DOJO_RES_NAME_LEN]
    RwChar acEffectNameDown[dPL_DOJO_MAX_LEVEL][dPL_DOJO_RES_NAME_LEN]

class CNtlPLDojo(CNtlPLAttach):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pParam=None) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def SetProperty(self, pData) -> "RwBool": ...

    def Update(self, fElapsed) -> "RwBool": ...
    def Render(self) -> "RwBool": ...

    def SetPosition(self, pPos) -> None:
        m_vPos = *pPos
        UpdateTransform()
    def GetPosition(self) -> "RwV3d":
        return m_vPos

    def SetRotate(self, fXAngle, fYAngle, fZAngle) -> None:
        m_vRot.x = fXAngle
        m_vRot.y = fYAngle
        m_vRot.z = fZAngle
        UpdateTransform()
    def GetRotate(self) -> "RwV3d":
        return &m_vRot

    def SetScale(self, fScale) -> None:
        m_vScale.x = fScale
        m_vScale.y = fScale
        m_vScale.z = fScale
        UpdateTransform()
    def GetScale(self) -> "RwReal":
        return m_vScale.x


    def SetScaleVector(self, pScale) -> None:
        m_vScale = *pScale
        UpdateTransform()
    def GetScaleVector(self) -> "RwV3d":
        return &m_vScale

    def GetMatrix(self) -> "RwMatrix":
        return m_matTrasform

    # public:  (we are all consenting adults here)
    def UpdateTransform(self) -> None: ...

    def RefreshEmblem(self) -> "RwBool": ...

    def RefreshDojo(self) -> None: ...

    def RefreshResource(self, fFadeInTime=0.0, fFadeOutTime=0.0) -> None: ...

    def GetDojoObject(self) -> "CNtlPLObject": ...

    def SetLevel(self, iLevel) -> None: ...
    def GetLevel(self) -> "RwInt32":
        return m_iDojoLevel

    def SetDojoID(self, iDojoID) -> None:
        m_iDojoID = iDojoID
    def GetDojoID(self) -> "RwInt32":
        return m_iDojoID

    def SetFadeInTime(self, fFadeTime) -> None:
        m_fFadeInTime = fFadeTime
    def GetFadeInTime(self) -> "RwReal":
        return m_fFadeInTime

    def SetFadeOutTime(self, fFadeTime) -> None:
        m_fFadeOutTime = fFadeTime
    def GetFadeOutTime(self) -> "RwReal":
        return m_fFadeOutTime

    def GetResObjectName(self, iLevel) -> "RwChar":
        return m_acObjectName[iLevel]
    def GetResEffectNameUp(self, iLevel) -> "RwChar":
        return m_acEffectNameUp[iLevel]
    def GetResEffectNameDown(self, iLevel) -> "RwChar":
        return m_acEffectNameDown[iLevel]

    def SetResObjectName(self, iLevel, pName) -> None:
        sprintf_s(m_acObjectName[iLevel], dPL_DOJO_RES_NAME_LEN, pName)
    def SetResEffectNameUp(self, iLevel, pName) -> None:
        sprintf_s(m_acEffectNameUp[iLevel], dPL_DOJO_RES_NAME_LEN, pName)
    def SetResEffectNameDown(self, iLevel, pName) -> None:
        sprintf_s(m_acEffectNameDown[iLevel], dPL_DOJO_RES_NAME_LEN, pName)


    # protected:  (we are all consenting adults here)
    self.m_iDojoID: "RwInt32" = None
    self.m_iDojoLevel: "RwInt32" = None

    self.m_fFadeInTime: "RwReal" = None
    self.m_fFadeOutTime: "RwReal" = None

    RwChar m_acObjectName[dPL_DOJO_MAX_LEVEL][dPL_DOJO_RES_NAME_LEN]
    RwChar m_acEffectNameUp[dPL_DOJO_MAX_LEVEL][dPL_DOJO_RES_NAME_LEN]
    RwChar m_acEffectNameDown[dPL_DOJO_MAX_LEVEL][dPL_DOJO_RES_NAME_LEN]

    self.m_pDojoObject: "CNtlPLObject" = None

    self.m_FadeControllerUp: "CNtlPLObjectControllerFade" = None
    self.m_FadeControllerDown: "CNtlPLObjectControllerFade" = None

    self.m_matTrasform: "RwMatrix" = None

    self.m_vPos: "RwV3d" = None
    self.m_vScale: "RwV3d" = None
    self.m_vRot: "RwV3d" = None

    self.m_bEmblemNeedRefresh: "RwBool" = None

    self.m_sEmblem: "sEmblemFactor" = None
    self.m_sEmblemNew: "sEmblemFactor" = None

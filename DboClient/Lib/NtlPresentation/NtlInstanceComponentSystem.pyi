# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlInstanceComponentSystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlInstanceComponentSystem.h` (178 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlInstanceComponentSystem.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpprtstd import *  # noqa: F403 (it is fine)
from rpprtadv import *  # noqa: F403 (it is fine)

from NtlResourceEffect import *  # noqa: F403 (it is fine)

from NtlEffectSplinePath import *  # noqa: F403 (it is fine)

from NtlResourceComponentSystem import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)

CNtlPLAttach = object  # forward declaration (python: "what is a forward declaration")

class CNtlInstanceComponentSystem:
    # public:  (we are all consenting adults here)
    self.m_fLifeTime: "RwReal" = None  #/< Effect가 살아 있는 동안의 시간을 가지고 있는 임시 변수( += fElapsedTime)

    self.m_bReady: "RwBool" = None
    self.m_bStart: "RwBool" = None
    self.m_bUpdate: "RwBool" = None
    self.m_bFinish: "RwBool" = None  #/< Finish 작업을 처리할때 사용하는 Flag
    self.m_bVisible: "RwBool" = None
    self.m_bIsApplyFlagGround: "RwBool" = None  #/< 지형에 위치하는 플래그를 처리했는지 유무
    self.m_matWorld: "RwMatrix" = None
    self.m_matScale: "RwMatrix" = None
    self.m_matRotate: "RwMatrix" = None
    self.m_matRender: "RwMatrix" = None
    self.m_matAttach: "RwMatrix" = None
    self.m_pResourceComponentSystem: "CNtlResourceComponentSystem" = None
    self.m_pAttachParent: "CNtlPLAttach" = None
    self.m_fScale: "RwReal" = None

    self.m_bAttach: "RwBool" = None

    # Path
    self.m_pSplinePath: "CNtlEffectSplinePath" = None
    self.m_matPathWorld: "RwMatrix" = None
    self.m_matPathRender: "RwMatrix" = None
    self.m_matTempRender: "RwMatrix" = None

    # Texture
    self.m_pStandardTexture: "RwTexture" = None

    self.m_fMultiTextureDeltaTime: "RwReal" = None
    self.m_nMultiTextureCount: "RwInt32" = None
    self.m_ppMultiTexture: "RwTexture" = None

    self.m_pCurrentTexture: "RwTexture" = None
    self.m_nCurrentTexture: "RwInt32" = None

    # random
    self.m_nRandomSeed: "RwInt32" = None

    # fade out
    self.m_fFadeOutTime: "RwReal" = None
    self.m_pFadeOutSystem: "CNtlInstanceComponentSystem" = None

    # Finish 관련
    self.m_fFinishTime: "RwReal" = None  #/< Finish 시간 체크에 사용될 변수
    self.m_v3dFinishSize: "RwV3d" = None  #/< Finish시 크기 변경에 사용될 Size

    self.m_BoundingSphere: "RwSphere" = None  #/< The bounding sphere of the effect system
    self.m_uiMemoryUseSize: "RwUInt32" = None  #/< Memory usage

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Init(self) -> None: ...
    def CreateTexture(self, strTexture) -> "RwTexture": ...
    def CreateMultiTextures(self, pEmitterMultiTextures) -> "RwBool": ...

    def UpdateMultiTexture(self, fElapsedTime) -> "RwBool": ...

    def RebuildColor(self, destCol, seed, fDeltaTime, pEmitterPrtCol) -> None: ...
    def RebuildSize(self, destSize, seed, fDeltaTime, pEmitterPtrSize) -> None: ...
    def RebuildRotate(self, destRotate, seed, fDeltaTime, pEmitterPtrRotate) -> None: ...
    def RebuildMultiTexture(self, nCurrentIndex, seed, fElapsedTime, pEmitterMultiTexture) -> "RwTexture": ...

    def RebuildMultiColor(self, destCol, seed, fDeltaTime, pEmitterPrtCol, pEmitterPrtMultiCol) -> None: ...
    def RebuildMultiSize(self, destSize, seed, fDeltaTime, pEmitterPtrSize, pEmitterPrtMultiSize) -> None: ...
    def RebuildMultiRotate(self, destRotate, seed, fDeltaTime, pEmitterPtrRotate, pEmitterPrtMultiRotate) -> None: ...
    def GetSystemType(self) -> "RwInt32":
        return m_pResourceComponentSystem.GetSystemType()


    #/ 가상 함수들
    @abstractmethod
    def Reset(self) -> None: ...

    def Delete(self) -> None: ...
    def Create(self, pResourceEffect, pResourceComponentSystem, matWorld) -> "RwBool": ...

    def Finish(self) -> "RwBool": ...  #/< 이펙트의 삭제 작업을 처리한다.
    def Stop(self) -> None:  #/< Update를 중단을 한다.
        m_bUpdate = False

    def Update(self, fElapsedTime) -> "RwBool": ...
    @abstractmethod
    def Render(self) -> "RwBool": ...

    def SetWorldMatrix(self, matWorld) -> None: ...
    def SetAttachMatrix(self, matAttach) -> None: ...
    def SetAlpha(self, byValue) -> None:  #/< 이펙트의 Alpha값을 적용한다.
        pass
    def SetScale(self, fScale) -> None:  #/< 이펙트의 Scale을 설정한다.
        m_fScale = fScale
    def GetScale(self) -> "RwReal":
        return m_fScale
    def SetVisible(self, bVisible) -> None:
        m_bVisible = bVisible
    def GetBoundingSphere(self) -> "RwSphere": ...  #/< 이펙트의 바운딩 스피어를 반환한다.
    def GetMemoryUseSize(self) -> "RwUInt32":  #/< 메모리 사용량을 반환한다.
        return m_uiMemoryUseSize

    # protected:  (we are all consenting adults here)
    def UpdateFinish(self, fElapsedTime) -> "RwBool": ...  #/< Finish 처리를 한다.
    def UpdateFinishAlpha(self, uiOriginAlpha, fElapsedTime, fFinishTime) -> "RwUInt8": ...  #/< Finish시의 알파값을 계산한다
    def UpdateFinishSize(self, v3dOriginSize, fElapsedTime, fFinishTime) -> "RwV3d": ...  #/< Finish시의 사이즈값을 계산한다.

#------------------------------------------------------------------
#	FuncName	: SetWorldMatrix
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetAttachMatrix(self, matAttach) -> None:
    m_bAttach = True
    m_matAttach = matAttach
    SetWorldMatrix(m_matWorld)

#------------------------------------------------------------------
#	FuncName	: SetWorldMatrix
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetWorldMatrix(self, matWorld) -> None:
    m_matWorld = matWorld

    if m_bAttach:
        matTemp: "RwMatrix" = None
        RwMatrixMultiply(matTemp, m_matWorld, m_matAttach)
        RwMatrixMultiply(m_matRender, m_pResourceComponentSystem.m_matWorld, matTemp)
    else:
        RwMatrixMultiply(m_matRender, m_pResourceComponentSystem.m_matWorld, m_matWorld)

    # Ground Attach
    if m_pResourceComponentSystem.m_sGroundFlag.bGround and m_bIsApplyFlagGround:
        m_bIsApplyFlagGround = False

    # Scale 적용
    vPosition = *RwMatrixGetPos(m_matRender)
    RwMatrixGetPos(m_matRender).x = 0.0
    RwMatrixGetPos(m_matRender).y = 0.0
    RwMatrixGetPos(m_matRender).z = 0.0

    matOldRender = m_matRender
    RwMatrixMultiply(m_matRender, m_matScale, matOldRender)
    RwMatrixTranslate(m_matRender, vPosition, rwCOMBINEPOSTCONCAT)
    RwMatrixUpdate(m_matRender)

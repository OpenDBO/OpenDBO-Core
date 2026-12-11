# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlInstanceEffect.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlInstanceEffect.h` (155 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlInstanceEffect.h
#	Desc		:
#	Begin		:	2005. 7.28
#                  2006. 8.17
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#                  HoDong
#	Update		:
#***********************************************************************************
# #ifndef __NTL_INSTANCE_EFFECT__  (preprocessor? i barely know her)
__NTL_INSTANCE_EFFECT__ = True

from rwcore import *  # noqa: F403 (it is fine)
from NtlPLAttach import *  # noqa: F403 (it is fine)
from NtlEffectDefine import *  # noqa: F403 (it is fine)
from NtlResourceEffect import *  # noqa: F403 (it is fine)
from NtlInstanceComponentSystem import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlPLSound import *  # noqa: F403 (it is fine)

#
# \ingroup Effect
# Effect Entity Class(NtlInstanceComponentSystem들의 Container Class 이다.)
#
class CNtlInstanceEffect(CNtlPLAttach):
    # public:  (we are all consenting adults here)
    svdef_InstanceComponentSystem = list
    self.m_svSystem: "svdef_InstanceComponentSystem" = None

    self.m_pResourceEffect: "CNtlResourceEffect" = None

    self.m_matWorld: "RwMatrix" = None  #/< Effect World Matrix (m_vModelScale * m_vModelAngle * m_vWorldPosition)
    #/< SetMatrix()로 Matrix 값을 직접 입력시 m_vWorldPosition 값만 혼용해서 쓸수가 있다.
    #/< Rotation과 Scale은 Matrix에 입력된 값과 충돌이 생길 수도 있다.

    self.m_vModelScale: "RwV3d" = None  #/< Model Scale
    self.m_vModelAngle: "RwV3d" = None  #/< Model Angle (Degree - 360 - 360)
    self.m_vWorldPosition: "RwV3d" = None  #/< World Position

    self.m_fLifeTime: "RwReal" = None
    self.m_bReady: "RwBool" = None
    self.m_bShow: "RwBool" = None
    self.m_bAutoDelete: "RwBool" = None
    self.m_bApplyScale: "RwBool" = None

    # Sound 관련 인스턴스
    self.m_PLSound: "CNtlPLSound" = None  #/< Sound 객체

    # protected:  (we are all consenting adults here)
    self.m_fAnimSpeed: "RwReal" = None  #/< Anim Speed
    self.m_pVisibleBVClump: "CNtlPLResource" = None  #/< Bounding Volume Clump //Tool에서 Picking을 하기 위한 용도로만
    self.m_BoundingSphere: "RwSphere" = None  #/< Bounding Sphere
    self.m_bIsCulling: "RwBool" = None  #/< 바운딩 스피어에 의해서 컬링되었는지 유무 플래그
    self.m_fNotUpdateTime: "RwReal" = None  #/< 컬링되거나 Not Visible되어서 업데이트 안된 시간

    self.m_bLowSpec: "RwBool" = None  #/< 이펙트 로우 스펙 적용 유무 플래그
    self.m_fLowSpecRatio: "RwReal" = None  #/< 이펙트 로우 스펙용 비율
    self.m_bRenderMeshSystem: "RwBool" = None  #/< 메시 시스템 렌더링 On/Off 플래그
    self.m_bRenderDecalSystem: "RwBool" = None  #/< 데칼 시스템 렌더링 On/Off 플래그

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

    def Create(self, pParam) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Finish(self) -> None: ...  #/< 이펙트를 바로 종료하지 않고, 종료작업을 호출할때 사용하는 메소드
    def Update(self, fElapsedTime) -> "RwBool": ...
    def Render(self) -> "RwBool": ...
    def RenderToTexture(self) -> "RwBool": ...
    def SetProperty(self, pData) -> "RwBool": ...
    def SetAttachParent(self, pPLAttachEntity) -> None: ...

    def AddComponentSystem(self, pComponentSystem) -> None: ...

    def IsAutoDelete(self) -> "RwBool":  #/< 자동으로 삭제가 되는 Effect 인지 아닌지
        return m_bAutoDelete

    def SetMatrix(self, matWorld) -> None: ...  #/< Effect의 World Matrix를 설정한다.
    def GetMatrix(self) -> "RwMatrix": ...  #/< Effect의 World Matrix를 얻는다.

    def SetPosition(self, pPos) -> None: ...  #/< Effect를 World의 위치로 이동 시킨다.
    def GetPosition(self) -> "RwV3d": ...  #/< Effect의 World의 위치를 얻는다.

    def SetRotate(self, fXAngle, fYAngle, fZAngle) -> None: ...  #/< Effect의 Model 공간 회전값(degree)
    def GetRotate(self) -> "RwV3d": ...  #/< Effect의 Model 공간 회전값 얻기

    def SetScale(self, fScale) -> None: ...  #/< Effect의 Model 공간 Scale값
    def GetScale(self) -> "RwReal": ...  #/< Effect의 Model 공간 Scale값 얻어오기
    def SetApplyScale(self, bApply) -> None: ...  #/< 스케일 적용 유무를 설정한다.

    def GetBoundingSphere(self) -> "RwSphere": ...  #/< 이펙트의 바운딩 스피어를 반환한다. (바운딩 스피어가 없으면 NULL을 반환)
    def RenderBoundingSphere(self) -> None: ...  #/< Renders the shape of the bounding sphere. (Venus only)

    def SetAlpha(self, byValue) -> None: ...  #/< Effect의 Alpha값을 설정한다.
    def SetVisible(self, bVisible) -> None: ...  #/< Effect의 Visible 유무를 설정한다
    def IsVisible(self, uiFlags=0xFFFFFFFF) -> "RwBool": ...  #/< Effect의 Visible 유무를 반환한다.

    def SetPlayAnimSpeed(self, fAnimSpeed) -> "RwBool": ...  #/< Animaiton Speed (1.f: Default )
    def SetVisibleBoundingVolume(self, bVisible) -> None: ...  #/< World Editor용 Picking Bounding Volume
    def SetPostEffect_CenterFixEnable(self, bEnable) -> None: ...  #/< 포함된 Post Effect의 Center Fix기능을 설정한다.
    def SetCulling(self, bCulling) -> None:  #/< 강제로 컬링 유무를 설정한다.
        m_bIsCulling = bCulling
    def IsCulling(self) -> "RwBool":  #/< 컬링 유무 플래그를 반환한다.
        return m_bIsCulling
    def GetMemoryUseSize(self) -> "RwUInt32": ...  #/< 이펙트의 메모리 사용량을 반환한다.

    # #ifndef dNTL_WORLD_CULLING_NEW
    def CullingTest(self, pCamera) -> "RwBool": ...  #/< 컬링 유무를 검사한다.
    # #endif

    #-- Flag settings for Low Spec
    def SetLowSpecEnable(self, bEnable) -> None:  #/< Set whether low specification is applied or not.
        m_bLowSpec = bEnable
    def GetLowSpecEnable(self) -> "RwBool":
        return m_bLowSpec
    def SetLowSpecRatio(self, fRatio) -> None:  #/< Apply the low spec ratio.
        m_fLowSpecRatio = fRatio
    def GetLowSpecRatio(self) -> "RwReal":
        return m_fLowSpecRatio
    def SetRenderMeshSystem(self, bEnable) -> None:  #/< Mesh System Rendering On / Off
        m_bRenderMeshSystem = bEnable
    def GetRenderMeshSystem(self) -> "RwBool":
        return m_bRenderMeshSystem
    def SetRenderDecalSystem(self, bEnable) -> None:  #/< Decal System Rendering On / Off
        m_bRenderDecalSystem = bEnable
    def GetRenderDecalSystem(self) -> "RwBool":
        return m_bRenderDecalSystem

    # protected:  (we are all consenting adults here)
    def SetTransform(self) -> None: ...
    def CreateSystem(self, pResourceEffect, matRender) -> None: ...
    def CalcBoundingSphere(self) -> None: ...  #/< Calculate the bounding sphere.

    # #ifdef dNTL_WORLD_TOOL_MODE
    # public:  (we are all consenting adults here)
    def SaveSwapFile(self, x, y, z) -> None: ...
    def LoadSwapFile(self, x, y, z) -> None: ...
    # #endif

    # public:  (we are all consenting adults here)
    def LoadFromFile(self, pFile) -> "RwBool": ...
    def SaveIntoFile(self, pFile) -> "RwBool": ...
    def SkipToFile(self, pFile) -> "RwInt32": ...

    def SaveIntoFileFromFileMem(self, pFile, pFileMem) -> "BYTE": ...
    def SkipToFileMem(self, pFileMem) -> "BYTE": ...


def GetBoundingSphere(self) -> "RwSphere":
    if m_BoundingSphere.radius != 0.0:
        return &m_BoundingSphere

    return None

# #endif

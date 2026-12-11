# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/MTCharacter.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/MTCharacter.h` (159 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from MTDef import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from MTCharacterInfo import *  # noqa: F403 (it is fine)
from NtlInstanceTraceSystem import *  # noqa: F403 (it is fine)

CNtlPLEntityAlphaWeightBlend = object  # forward declaration (python: "what is a forward declaration")

BONENAME_MAP = dict


# !
# \brief
# Model Tool Character 관련 클래스
#
# CNtlPLCharacter를 상속받아서 필요한 부분을 오버라이딩하여 사용한다.
#
# \remarks
# Write remarks for CMTCharacter here.
#
# \see
# CNtlPLCharacter
class CMTCharacter(CNtlPLCharacter):
    # public:  (we are all consenting adults here)

    # CNtlPLCharacter 클래스의 메모리풀에 문제가 있어서. 강제로 오버라이딩 헀다.-_-a
    def __operator__6e_65_77__(self, size) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

    def __init__(self): ...
    def __del__(self): ...

    #--- 오버라이딩
    def Create(self, pParam=None) -> "RwBool": ...  #/< 초기화 작업을 해준다.
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> "RwBool": ...
    def Render(self) -> "RwBool": ...
    def CullingTest(self, pRwCamera, uiRenderFrame) -> "RwBool":
        return not IsVisible()
    def CullingTest(self, pRwCamera) -> "RwBool":
        return not IsVisible()
    #--------------------------------------------------------------------

    def LoadClump(self, filename) -> "RwBool": ...  #/< clump 파일을 로딩한다.
    def SaveClump(self, fileName) -> "RwBool": ...  #/< Clump 파일을 저장한다.
    def UpdateClumpInfo(self) -> None: ...  #/< Clump의 정보를 새로 갱신한다.

    def DisplayInfo(self, pCharSet) -> None: ...  #/< 화면에 정보를 표시한다.
    def GetClumpInfo(self) -> "CMTClump":  #/< CharInfo 객체를 반환한다.
        return &m_charInfo
    def GetAtomicList(self) -> "ENTITY_ATOMIC_VEC":  #/< Atomic List를 반환한다.      (Alpha Event에서 Atomic Index 순서를 맞추기 위해서 추가)
        return m_vecAtomicList

    # Clump 속성 관련
    def GetClumpName(self) -> "char":  #/< Clump의 Name을 반환한다. (전체 경로)
        return m_strClumpPathName
    def SetVisible(self, bVisible) -> None: ...  #/< 화면에 모델의 표시 유무를 설정한다.
    def SetAlpha(self, byValue) -> None: ...  #/< 알파를 설정한다.
    def SetWeightAlpha(self, fWeightValue) -> None: ...  #/< Weight Alpha

    # 바운딩 박스 관련
    def RenderAnimBBox(self) -> None: ...  #/< 캐릭터의 Animation BBox를 렌더링한다.
    def CreateDefaultAnimBBox(self) -> "RwBBox": ...  #/< 캐릭터의 기본 Animation BBox를 만든다.

    # WireFrame 렌더링 관련
    def RenderWireFrame(self) -> None: ...  #/< WireFrame을 렌더링 한다.

    # Hierarchy 렌더링 관련
    def RenderHierarchy(self) -> None: ...  #/< Hierarchy를 렌더링 한다.
    def AtomicRenderSkeleton(self, atomic, data) -> "RpAtomic": ...
    def HierarchyRender(self, frame, data) -> "RwFrame": ...
    def SkeletonRender(self, LTM, hier) -> None: ...

    # Bone 관련
    def GetBoneNum(self) -> "RwInt32":  #/< Bone의 개수를 반환한다.
        return m_nBoneCount
    def SetSelectBone(self, nBoneIndex) -> "RwBool": ...  #/< 렌더링할 Bone을 선택한다.
    def SetRenderBone(self, bRender) -> None:  #/< Bone의 렌더링 유무를 결정한다.
        m_bRenderBone = bRender

    # Animation 관련
    def SetAnim(self, uiKey) -> "RwBool": ...  #/< 애니메이션을 모델에 적용한다.
    def GetCurrentAnimKey(self) -> "RwUInt32":  #/< 현재 Play되고 있는 Anim Key를 반환한다,.
        return m_uiCurrentAnimKey

    # 스크립트 관련
    def ResetProperty(self) -> None: ...  #/< 캐릭터 프로퍼티의 모든 내용을 리셋한다.
    def GetProperty(self) -> "CNtlPLCharacterProperty":  #/< 캐릭터의 프로퍼티의 포인터를 반환한다.
        return m_pProperty

    # Item 관련
    def SetChangeEquipItemForTool(self, pItem) -> "CNtlPLItem": ...  #/< Item을 장착한다.
    def SetRemoveEquipItem(self, pItem) -> "RwBool": ...  #/< Item을 해제한다.

    # Link Effect 관련
    def GetLinkEffectFromName(self, szName) -> "CNtlInstanceEffect": ...  #/< Name에 해당하는 LinkEffect를 반환한다.

    # Hissidian 렌더링 관련
    def SetRenderHissidian(self, pEventHissidan) -> None:  #/< Hissidan을  렌더링하기 위한 이벤트를 설정한다.
        m_pEventHissidianDir = pEventHissidan

    # Color 설정
    def SetSkinColor(self, byRed, byGreen, byBlue) -> None: ...  #/< Skin Color
    def SetHeadColor(self, byRed, byGreen, byBlue) -> None: ...  #/< Head Color

    # 모델툴에서 임시적으로 환경맵을 보여주기 위한 method
    def SetEnvMap(self, _pName) -> None: ...

    # protected:  (we are all consenting adults here)
    #--- 오버라이딩
    def CreateMesh(self, szDffName) -> "RwBool": ...  #/< Mesh를 로딩한다
    def SetBaseAnimation(self, uiAnimKey, fStartTime=0., bLoop=True) -> "RwBool": ...
    #----------------------------------------------------------------------

    # Bone 관련
    def RenderSelectedBoneScale(self, pHierarchy, nCurrentBone) -> None: ...  #/< Bone을 렌더링 한다.

    def CallBackBaseAnim(self, pEventData) -> "int": ...

    # Event 처리 관련 오버라이딩
    def OnEventHit(self, pEventHit) -> None: ...
    def OnEventWeightTime(self, pEventTime) -> None: ...
    def OnEventAlphaFade(self, pEventAlpha) -> None: ...
    def OnEventPostEffect(self, pEventPostEffect) -> None: ...
    def OnEventColorChange(self, pEventColorChange) -> None: ...  #/< 색상 변경 이벤트 처리
    def OnEventStretch(self, pEventStretch) -> None: ...  #/< 팔 늘어나는 이벤트 처리

    def RenderHissidainDir(self) -> None: ...  #/< Hissidan 방향을 렌더링한다.
    def UpdateAtomicsColor(self) -> None: ...  #/< Color 관련
    def UpdateStretch(self, fElapsed) -> None: ...  #/< Stretch 이벤트 관련
    def UpdateCameraShake(self, fElapse) -> None: ...  #/< 카메라 셰이크 이벤트를 처리한다.

    # protected:  (we are all consenting adults here)
    self.m_charInfo: "CMTClump" = None  #/< 캐릭터 리소스 정보를 관리하는 객체

    self.m_bAnim: "bool" = None  #/< 애니메이션의 적용 유무
    self.m_pAnimation: "RtAnimAnimation" = None  #/< 캐릭터에 적용하는 애니메이션
    self.m_uiCurBaseAnimKey: "RwUInt32" = None

    self.m_bRemoveColorChange: "RwBool" = None  #/< 컬러변경 이벤트를 없앨지의 플래그

    # Bone 관련
    self.m_nCurrentSelectBoneIndex: "RwInt32" = None  #/< 현재 선택된 Bone의 Index;
    self.m_bRenderBone: "RwBool" = None  #/< Bone의 렌더링 유무
    self.m_strClumpPathName = [None] * 1024  # was char[1024]  #/< Clump의 전체 PathName
    self.m_uiCurrentAnimKey: "RwUInt32" = None  #/< 현재 Play 되고 있는 Anim Key

    self.m_pEventHissidianDir: "SEventAnimHit" = None  #/< Hissidian의 방향을 렌더링하기 위한 이벤트 포인터

    self.m_pAlphaBlend: "CNtlPLEntityAlphaWeightBlend" = None  #/< 카메라 거리체크 알파 적용을 위한 객체

    # Stretch Event 관련
    self.m_bStretchUpdate: "RwBool" = None  #/< Stretch 이벤트를 위한 플래그
    self.m_bStretchPulling: "RwBool" = None  #/< Stretch 이벤트를 위한 플래그
    self.m_pStretchEvent: "SEventStretch" = None  #/< Stretch 이벤트
    self.m_fStretchPullingSpeed: "RwReal" = None  #/< Stretch 이벤트
    self.m_bOrgBoneScale: "RwBool" = None  #/< 원래의 본 스케일 플래그
    self.m_fOrgBoneLength = [None] * 3  # was RwReal[3]  #/< 원래의 본 길이
    self.m_fOrgBoneWidth = [None] * 3  # was RwReal[3]  #/< 원래의 본 두께

    # 카메라 셰이크 관련
    self.m_fShakeFactor: "RwReal" = None  #/< 카메라 셰이크 팩터
    self.m_fShakeMaxHeight: "RwReal" = None  #/< 카메라 셰이크 최대값 팩터
    self.m_fShakeElapsedTime: "RwReal" = None  #/< 카메라 셰이크용 ElapsedTime

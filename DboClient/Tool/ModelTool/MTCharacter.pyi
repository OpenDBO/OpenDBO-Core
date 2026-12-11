# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/MTCharacter.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool/MTCharacter.h` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from MTDef import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from MTCharacterInfo import *  # noqa: F403 (it is fine)

DISPATCHSIZE = (1000)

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
    def Update(self, fElapsed) -> "RwBool": ...
    def Render(self) -> "RwBool": ...
    #--------------------------------------------------------------------

    def LoadClump(self, filename) -> "RwBool": ...  #/< clump 파일을 로딩한다.
    def SaveClump(self, fileName) -> "RwBool": ...  #/< Clump 파일을 저장한다.
    def RemoveAtomic(self, chAtomicName) -> "RwBool": ...  #/< Atomic을 Clump에서 제거한다.
    def UpdateClumpInfo(self) -> None: ...  #/< Clump의 정보를 새로 갱신한다.
    def DisplayMaterialAttribute(self, chMaterialName) -> None: ...  #/< Material의 현재 Attribute를 표시한다.
    def DisplayInfo(self, pCharSet) -> None: ...  #/< 화면에 정보를 표시한다.

    # Clump 속성 관련
    def Set2Side(self, chAtomicName, b2Side) -> None: ...  #/< 2 Side 플래그를 설정한다.
    def Set2SideEdge(self, chAtomicName, b2SideEdge) -> None: ...  #/< 2 Side Edge 플래그를 설정한다.
    def SetAlphaTest(self, chAtomicName, bAlpha) -> None: ...  #/< Alpha Test 플래그를 설정한다.
    def SetVisible(self, bVisible) -> None: ...  #/< 화면에 모델의 표시 유무를 설정한다.

    # Material 관련
    def SetMaterialColor(self, chMaterialName, r, g, b) -> None: ...  #/< Material에 Color를 적용한다.
    def SetMultiTexture(self, chMaterialName, chTextureName, chTexturePath) -> "RwBool": ...  #/< Material에 MultiTexture를 적용한다.

    # 바운딩 박스 관련
    def CreateBB(self, chAtomicName) -> None: ...  #/< 해당 Atomic의 BB를 생성한다.
    def ClearBB(self) -> None: ...  #/< 바운딩 박스 정보를 비운다.

    # WireFrame 렌더링 관련
    def RenderWireFrame(self) -> None: ...  #/< WireFrame을 렌더링 한다.
    def AtomicRenderWireMesh(self, atomic, data) -> "RpAtomic": ...

    # Hierarchy 렌더링 관련
    def RenderHierarchy(self) -> None: ...  #/< Hierarchy를 렌더링 한다.
    def AtomicRenderSkeleton(self, atomic, data) -> "RpAtomic": ...
    def HierarchyRender(self, frame, data) -> "RwFrame": ...
    def SkeletonRender(self, LTM, hier) -> None: ...

    # Bone 관련
    def GetBoneNum(self) -> "RwInt32":  #/< Bone의 개수를 반환한다.
        return m_nBoneCount
    def GetBoneName(self, nBoneIndex) -> "RwChar": ...  #/< Bone의 이름을 반환한다.
    def SetSelectBone(self, nBoneIndex) -> None:  #/< 렌더링할 Bone을 선택한다.
        m_nCurrentSelectBoneIndex = nBoneIndex
    def SetRenderBone(self, bRender) -> None:  #/< Bone의 렌더링 유무를 결정한다.
        m_bRenderBone = bRender



    # Animation 관련
    def SetAnim(self, uiKey) -> "RwBool": ...  #/< 애니메이션을 모델에 적용한다.

    # 스크립트 관련
    def ResetProperty(self) -> None: ...  #/< 캐릭터 프로퍼티의 모든 내용을 리셋한다.
    def GetProperty(self) -> "CNtlPLCharacterProperty":  #/< 캐릭터의 프로퍼티의 포인터를 반환한다.
        return m_pProperty

    # protected:  (we are all consenting adults here)
    #--- 오버라이딩
    def CreateCartoon(self) -> "RwBool": ...  #/< 카툰을 생성한다.
    def CreateMesh(self, szDffName) -> "RwBool": ...  #/< Mesh를 로딩한다
    #----------------------------------------------------------------------

    def RenderBB(self, pBBox) -> None: ...  #/< 바운딩 박스를 렌더링 한다.
    def DisplayClumpInfo(self) -> None: ...  #/< Clump의 정보를 표시한다.

    # Bone 관련
    def RenderSelectedBoneScale(self, pHierarchy, nCurrentBone) -> None: ...  #/< Bone을 렌더링 한다.



    # protected:  (we are all consenting adults here)
    self.m_charInfo: "MTCharacterInfo" = None  #/< 캐릭터 리소스 정보를 관리하는 객체
    self.m_vecBB: "list" = None  #/< 바운딩 박스 리스트
    list m_vMultiTexture  #/< MultiTexture 리스트 (나중에 해제를 위해 필요하다)
    self.m_bAnim: "bool" = None  #/< 애니메이션의 적용 유무
    self.m_pAnimation: "RtAnimAnimation" = None  #/< 캐릭터에 적용하는 애니메이션

    # Bone 관련
    self.m_nCurrentSelectBoneIndex: "RwInt32" = None  #/< 현재 선택된 Bone의 Index;
    self.m_bRenderBone: "RwBool" = None  #/< Bone의 렌더링 유무
    self.m_bVisible: "RwBool" = None  #/< 현재 화면에 표시되는지 유무
    self.m_nBoneCount: "int" = None

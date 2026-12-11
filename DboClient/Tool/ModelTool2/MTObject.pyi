# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/MTObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/MTObject.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPLObject import *  # noqa: F403 (it is fine)
from MTCharacterInfo import *  # noqa: F403 (it is fine)

OBJECT_MESH_PATH = ".\\Object\\Mesh\\"
OBJECT_TEXTURE_PATH = ".\\Texture\\Object\\;"

class CMTObject(CNtlPLObject):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

    def LoadClump(self, szFileName) -> "RwBool": ...
    def Create(self, pParam=None) -> "RwBool": ...
    def Update(self, fElapsed) -> "RwBool": ...
    def SetVisible(self, bVisible) -> None: ...
    def CallBackBaseAnim(self, pEventData) -> "int": ...  #/< Animation Event의 CallBack 함수
    def SetTriggerAnimation(self, uiAnimKey, fStartTime=0.0, bLoop=True) -> "RwBool": ...  #/< Trigger Animation을 재생한다.
    def SetWeightAlpha(self, fWeightValue) -> None: ...  #/< Weight Alpha


    def GetClumpInfo(self) -> "CMTClump":  #/< CMTClump 객체를 반환한다.
        return &m_MTClump
    def GetAtomicList(self) -> "ENTITY_ATOMIC_VEC":  #/< Atomic List를 반환한다.      (Alpha Event에서 Atomic Index 순서를 맞추기 위해서 추가)
        return m_vecAtomicList

    def GetBoundingBox(self) -> "RwBBox": ...
    def RenderBBox(self) -> None: ...  #/< 설정된 BBox를 렌더링한다.
    def RenderWireFrame(self) -> None: ...  #/< Object의 Wireframe을 렌더링 한다.

    # Link Effect 관련
    def GetLinkEffectFromName(self, szName) -> "CNtlInstanceEffect": ...  #/< Name에 해당하는 LinkEffect를 반환한다.
    def AddLoopSound(self, hSound) -> None:  #/< LoopSound List에 SoundHandle을 추가한다.
        m_listLoopSound.push_back(hSound)
    def ClearLoopSound(self) -> None: ...  #/< LoopSound List에 들어있는 LoopSound들을 소멸한다.

    # 모델툴에서는 컬링을 하지 않는다.
    def CullingTest(self, pRwCamera, uiRenderFrame) -> "RwBool":
        return False
    def CullingTest(self, pRwCamera) -> "RwBool":
        return False

    # protected:  (we are all consenting adults here)
    def CalcBBox(self) -> None: ...  #/< 기본 BBox를 계산해서, Property에 세팅한다.

    def OnEventAlphaFade(self, pEventAlpha) -> None: ...  #/< Model Tool에서 Alpha Fade는 자기 객체가 처리한다.

    # protected:  (we are all consenting adults here)
    self.m_MTClump: "CMTClump" = None  #/< Clump 관련 객체

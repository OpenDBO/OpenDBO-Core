# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlInstanceUpgradeEffectSystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlInstanceUpgradeEffectSystem.h` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlInstanceImVertexSystem import *  # noqa: F403 (it is fine)

CNtlPLItem = object  # forward declaration (python: "what is a forward declaration")

#/< Grade Effect가 붙는 Bone 쌍의 개수
class EGradeBoneIndex(IntEnum):
    GRADE_EFFECT_BONE1 = auto()  #/< 첫번째 쌍의 Bone에 붙인다. (칼등의 일반 무기)
    GRADE_EFFECT_BONE2 = auto()  #/< 두번째 쌍의 Bone에 붙인다. (글러브, 클로우.)

#
# \ingroup NtlPresentation
# \brief Item의 Upgrade Effect를 구현한 클래스 (NOTE: Resource 클래스 없이 단독으로 쓰인다.)
# Effect Tool에서 제작 되지 않는 Effect
# \date 2006-12-13
# \author agebreak
class CNtlInstanceUpgradeEffectSystem(CNtlInstanceImVertexSystem):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

    def Create(self, pItem, eBoneIndex=GRADE_EFFECT_BONE1) -> "RwBool": ...
    def Delete(self) -> None: ...

    def Update(self, fElapsedTime) -> "RwBool": ...
    def Render(self) -> "RwBool": ...

    def SetTexture(self, szTextureName) -> None: ...  #/< Texture를 설정한다.
    # protected:  (we are all consenting adults here)
    def Init(self) -> None: ...
    def Reset(self) -> None: ...

    def UpdateVertices(self, fElapsedTime) -> "RwBool": ...

    # private:  (we are all consenting adults here)
    # 이 Create 함수는 사용하지 않는다.
    def Create(self, pResourceEffect, pResourceComponentSystem, matWorld) -> "RwBool":
        return True

    # protected:  (we are all consenting adults here)
    self.m_pItem: "CNtlPLItem" = None  #/< Effect가 붙은 Item 객체의 포인터
    self.m_fEffetWidthRatio: "RwReal" = None
    self.m_bWidthSizeUp: "RwBool" = None
    self.m_eGradeBone: "EGradeBoneIndex" = None  #/< 어느 본에 붙을지의 설정값

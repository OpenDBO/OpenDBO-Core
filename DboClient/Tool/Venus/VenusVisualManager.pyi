# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusVisualManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/VenusVisualManager.h` (126 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	CVenusVisualManager.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

import d3d9  # surely this is on PyPI

import algorithm  # surely this is on PyPI

from NtlPLVisualManager import *  # noqa: F403 (it is fine)

from NtlEffectDefine import *  # noqa: F403 (it is fine)

from NtlResourceComponentSystem import *  # noqa: F403 (it is fine)

from NtlInstanceEffect import *  # noqa: F403 (it is fine)


#
# \ingroup Venus
# \brief Venus의 Visual Manager
# \date 2006-08-09
# \author agebreak
class CVenusVisualManager(CNtlPLVisualManager):
    # public:  (we are all consenting adults here)
    class EMITTER_VERTEX(IntEnum):
        EMITTER_VERTEX_COUNT = 8
        EMITTER_INDEX_COUNT = 48

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CVenusVisualManager": ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Clear(self) -> None: ...

    def Update(self, fElapsed) -> None: ...
    def Render(self) -> None: ...

    def RenderEffect(self, bRender) -> None: ...  #/< 이펙트 렌더링을 On/Off 한다.

    def GetRenderingEffectCount(self) -> "RwInt32": ...
    def GetRenderingPolygonCount(self) -> "RwInt32": ...
    def GetRenderingEffectUsedMemory(self) -> "RwUInt32": ...

    def ResetInstanceEffectFromSplinePath(self, strName) -> "RwBool": ...

    #/< EffectEntity의 Property Data가 변경이 되었을 경우 호출이 된다.
    def ResetInstanceEffect(self, strName) -> "RwBool": ...
    #/< EffectEntity를 삭제를 한다.
    def DeleteInstanceEffect(self, strName) -> "RwBool": ...

    def EditInstanceEffect(self, nAxisType, gap) -> None: ...
    def EditInstanceEffect(self, pEditMatrix) -> None: ...

    #/ Effect가 선택영역안에 포함됬는지 체크한다.
    def IntersectionEffect(self, point, bShiftButton, bCtrlButton) -> None: ...
    def IntersectionEffect(self, OldPoint, CurPoint, bShiftButton, bCtrlButton) -> None: ...
    def InsertSelectEffect(self, pInstanceEffect, bShiftButton, bCtrlButton) -> None: ...

    def AddSelectInstanceEffectPoint(self, pEditVector) -> None: ...
    def SetSelectInstanceEffectPoint(self, pEditVector) -> None: ...
    def SetSelectInstanceEffectPoint_X(self, x) -> None: ...
    def SetSelectInstanceEffectPoint_Y(self, y) -> None: ...
    def SetSelectInstanceEffectPoint_Z(self, z) -> None: ...

    def CreateEventEffect(self, pKey) -> "CNtlPLEntity": ...
    def DeleteEventEffect(self, pEntity) -> None: ...

    #/< 선택된 Effect System
    def SetSelectResourceData(self, pResourceEffect=None, pResourceComponentSystem=None, nSystemDataFlag=0) -> None: ...

    #/ 바운딩 스피어를 자동 생성한다.
    def OnGenerateBoundingBoxAll(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def AlarmAutoDelete(self, pEntity) -> None: ...  #/< 삭제되는 Effect들을 위한 가상 함수 (Repeat 기능을 위해서 오버라이딩 한다.)
    def CreateEffect(self, nIndex) -> "CNtlInstanceEffect": ...  #/< 바운딩 박스를 위해서 이펙트를 생성하는 함수

    # public:  (we are all consenting adults here)
    self.m_pResourceEffect: "CNtlResourceEffect" = None
    self.m_pResourceSystem: "CNtlResourceComponentSystem" = None
    self.m_nSystemDataFlag: "RwInt32" = None

    svdef_InstanceEffect = list
    self.m_svSelectInstanceEffect: "svdef_InstanceEffect" = None

    self.m_lpDevice: "LPDIRECT3DDEVICE9" = None

    self.m_fDeltaTime: "RwReal" = None


    self.m_EmitterVertex = [None] * EMITTER_VERTEX_COUNT  # was RwIm3DVertex[EMITTER_VERTEX_COUNT]
    self.m_EmitterIndex = [None] * EMITTER_INDEX_COUNT  # was RwImVertexIndex[EMITTER_INDEX_COUNT]

    # protected:  (we are all consenting adults here)
    # 바운딩 박스 계산을 위한 임시 변수들
    self.m_pBSCurrEffect: "CNtlInstanceEffect" = None
    self.m_nBSIndex: "RwUInt32" = None
    self.m_bGenerateBS: "RwBool" = None
    self.m_fEffectLifeTime: "RwReal" = None

    self.m_nEventEffectUsedMemory: "RwInt32" = None  #/< 이벤트에서 생성된 이펙트들이 사용하는 메모리

def SetSelectResourceData(self, pResourceEffect, pResourceComponentSystem, nSystemDataFlag) -> None:
    m_pResourceEffect = pResourceEffect
    m_pResourceSystem = pResourceComponentSystem
    m_nSystemDataFlag = nSystemDataFlag

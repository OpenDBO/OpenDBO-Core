# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlDTNode.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlDTNode.h` (120 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlDTNode.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 11. 02
# Abstract		: direct node
#
# Desc         :
#

# #ifndef __NTL_DTNODE_H__  (preprocessor? i barely know her)
__NTL_DTNODE_H__ = True

from NtlDTProp import *  # noqa: F403 (it is fine)

CNtlSob = object  # forward declaration (python: "what is a forward declaration")

class EDirectLookAtType(IntEnum):
    DIRECT_LOOKAT_NOT_USE = auto()

    # camera의 look at은 spline data에 의해 결정되고, 전혀 transform 시키지 않는다.
    DIRECT_LOOKAT_SELF = auto()

    # camera의 look at은 spline data에 의해 결정되고,
    # 연출이 시작할 때 외부에서 입력된 방향으로 spline data를 모든 축으로 rotate 한다.
    DIRECT_LOOKAT_SELF_ALLAXIS = auto()

    # camera의 look at은 spline data에 의해 결정되고,
    # 연출이 시작할 때 외부에서 입력된 방향으로 spline data를 Y 축으로만 rotate 한다.
    DIRECT_LOOKAT_SELF_YAXIS = auto()

    # camera의 look at은 camera의 현재 position과 look at position 에 의해 항상 변경이 된다.
    # 연출이 시작할 때 외부에서 입력된 target position으로 spline data를 scale 및 Y 축으로만 rotate 한다.
    DIRECT_LOOKAT_DYNAMIC = auto()

    # spline position을 ground height check를 하여, 높이에 적용한다.
    DIRECT_GROUND_MOVE = auto()

    # spline position을 ground height check를 하지 않는다.
    DIRECT_FLY_MOVE = auto()

    DIRECT_LOOKAT_END = DIRECT_FLY_MOVE

class CNtlDTNodeBase:
    # protected:  (we are all consenting adults here)

    self.m_bFinish: "RwBool" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self):
        pass

    def SetData(self, pProp, pSobObj) -> None:
        pass
    def Update(self, fElapsed) -> None:
        pass

    def IsFinish(self) -> "RwBool":
        return m_bFinish


#///////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlDTSplineNode(CNtlDTNodeBase):
    # private:  (we are all consenting adults here)

    self.m_pProp: "CNtlDTSpline" = None
    self.m_pSobObj: "CNtlSob" = None

    self.m_fCurrTime: "RwReal" = None
    /** 현재의 흐른 시간 */
    self.m_fPtTime: "RwReal" = None
    /** 현재 spline point의 time */
    self.m_iPtIdx: "RwInt32" = None
    /** 현재 curve data index */
    self.m_vPtPos: "RwV3d" = None

    self.m_eLookAtType: "EDirectLookAtType" = None

    self.m_matTrans: "RwMatrix" = None
    /** transform matrix */
    self.m_matTransRot: "RwMatrix" = None
    /** transform roate matrix */
    self.m_matRot: "RwMatrix" = None
    /** rotate temp matrix */
    self.m_vLookAtPos: "RwV3d" = None
    /** camera look at position */

    # private:  (we are all consenting adults here)

    def UniformTypeUpdate(self, fElapsed) -> None: ...
    def TimeSequencetypeUpdate(self, fElapsed) -> None: ...

    def GroundMoveUniformUpdate(self, fElapsed) -> None: ...
    def GroundMoveTimeSequencetypeUpdate(self, fElapsed) -> None: ...

    def SetLookAtSelf(self, vStartPos, vEndPos, vLookAtPos) -> None: ...
    def SetLookAtSelfAllAxis(self, vStartPos, vEndPos, vLookAtPos) -> None: ...
    def SetLookAtSelfYAxis(self, vStartPos, vEndPos, vLookAtPos) -> None: ...
    def SetLookAtSelfScaleAllAxis(self, vStartPos, vEndPos, vLookAtPos) -> None: ...
    def SetLookAtSelfScaleYAxis(self, vStartPos, vEndPos, vLookAtPos) -> None: ...
    def SetLookAtDynamic(self, vStartPos, vEndPos, vLookAtPos) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def SetData(self, pProp, pSobObj, vStartPos, vEndPos, vLookAtPos, eLookAtType) -> None: ...

    def SetData(self, pProp, pSobObj, vStartPos, vTransDir) -> None: ...

    def SetDataGroundMove(self, pProp, pSobObj, vStartPos) -> None: ...

    def SetDataFlyMove(self, pProp, pSobObj, vStartPos) -> None: ...

    def Update(self, fElapsed) -> None: ...

# #endif

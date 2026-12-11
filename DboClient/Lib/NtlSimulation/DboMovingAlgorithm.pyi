# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboMovingAlgorithm.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboMovingAlgorithm.h` (122 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DboMovingAlgorithm.h
# Author		: JeongHo, Rho
# Copyright		: (주) NTL
# Date			: 2009. 1. 21
# Abstract		: Moving algorithm
#
# Desc         :
#


# #ifndef __DBO_MOVING_ALGORITHM_H__  (preprocessor? i barely know her)
__DBO_MOVING_ALGORITHM_H__ = True


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CDboDeadReckonig:
    # public:  (we are all consenting adults here)
    vecdef_POS_List = list

    # protected:  (we are all consenting adults here)
    self.m_defPosList: "vecdef_POS_List" = None

    # public:  (we are all consenting adults here)
    def __init__(self):
        return
    def __del__(self):
        return

    # public:  (we are all consenting adults here)
    def Refresh(self, vClientDir, vClientPos, fClientSpeed, vServerDir, vServerPos, fServerSpeed, fAccelator, fLatencyTime) -> "RwBool": ...

    def Refresh(self, vPos0, vPos1, vPos2, vPos3) -> "RwBool": ...

    def GetMaxDistance(self) -> "RwReal": ...

    def GetDirAndPos(self, fTimeRatio, vDir, vPos) -> None: ...

    # protected:  (we are all consenting adults here)
    def GetDirX(self, fTimeRatio) -> "RwReal": ...
    def GetDirZ(self, fTimeRatio) -> "RwReal": ...

    def GetPosX(self, fTimeRatio) -> "RwReal": ...
    def GetPosZ(self, fTimeRatio) -> "RwReal": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CDboHermiteMoveSpline:
    # public:  (we are all consenting adults here)
    class AnonymousEnum1077(IntEnum):
        eBUILD_MIN_NODE_SIZE = 3

    @dataclass  # was a struct
    class sSPLINE_DATA:
        self.vPos: "D3DXVECTOR3" = None
        self.vVel: "D3DXVECTOR3" = None
        self.fDist: "RwReal" = None

    vecdef_SPLINE_DATA_LIST = list

    # protected:  (we are all consenting adults here)
    self.m_matHermite: "D3DXMATRIX" = None
    self.m_defNodeList: "vecdef_SPLINE_DATA_LIST" = None
    self.m_fMaxDist: "RwReal" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self):
        return

    # public:  (we are all consenting adults here)
    def Init(self) -> None: ...

    def AddNodePos(self, pvPos) -> None: ...

    def BuildSpline(self) -> "RwBool": ...

    # public:  (we are all consenting adults here)
    def GetMaxDistance(self) -> "RwReal": ...

    def GetMoveDistRatio(self, fTime, fMoveDistRatio) -> "RwBool": ...

    def GetPosAndDir(self, fTime, vDir, vPos) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    def GetStartVelocity(self, nIndex) -> "D3DXVECTOR3": ...

    def GetEndVelocity(self, nIndex) -> "D3DXVECTOR3": ...

    def GetDirectionOnCubic(self, vStartPos, vStartVel, vEndPos, vEndVel, fTime) -> "RwV3d": ...

    def GetPositionOnCubic(self, vStartPos, vStartVel, vEndPos, vEndVel, fTime) -> "RwV3d": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


# #endif

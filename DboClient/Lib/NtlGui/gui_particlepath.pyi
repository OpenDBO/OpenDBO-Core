# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_particlepath.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_particlepath.h` (98 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: gui_particlepath.h
# Author		: HaeSung, Cho
# Copyright		: (주)NTL
# Date			: 2008. 10. 6
# Abstract		:
#
# Desc          : DBO particle emitter의 path ( Catmullrom spline을 이용 )

# #ifndef _GUI_PARTICLE_PATH_H_  (preprocessor? i barely know her)
_GUI_PARTICLE_PATH_H_ = True

from gui_particle import *  # noqa: F403 (it is fine)

START_GUI

class ePATH_TYPE(IntEnum):
    PATH_LINE = auto()
    PATH_CATMULLROM = auto()

    PATH_NUMS = auto()
    INVALID_PATH = 0xFF

@dataclass  # was a struct
class SPathInfo:
    self.nType: "int" = None
    self.fTime: "float" = None
    self.nCtrlNum: "int" = None
    self.nCurveSubNum: "int" = None

    def __init__(self):
        nType = PATH_LINE
        fTime = 0.0
        nCtrlNum = 1
        nCurveSubNum = 1

@dataclass  # was a struct
class SCtrlPoint:
    self.vPos: "RwV2d" = None
    self.fTime: "float" = None

    def __init__(self):
        vPos.x = 0.0
        vPos.y = 0.0
        fTime = 0.0

@dataclass  # was a struct
class SCurvePoint:
    self.vPos: "RwV2d" = None
    self.fTime: "float" = None

    def __init__(self):
        vPos.x = 0.0
        vPos.y = 0.0
        fTime = 0.0

#
# \brief 파티클의 패스
class CParticlePath:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...

    def SetPath(self, sInfo, pCtrlPoint) -> None: ...

    def FrameMove(self, fTime, pV2dPos, bLoop) -> None: ...

    def BuildCurveCount(self) -> None: ...
    def BuildCurveTime(self) -> None: ...

    def BuildLinCount(self) -> None: ...
    def BuildLinePoint(self) -> None: ...
    def BuildCurvePoint(self) -> None: ...

    def GetCurveCount(self) -> "int": ...
    def GetCurvePoint(self) -> "SCurvePoint": ...

    # protected:  (we are all consenting adults here)
    self.m_sPathInfo: "SPathInfo" = None
    self.m_pCtrlPoint: "SCtrlPoint" = None
    self.m_pCurvePoint: "SCurvePoint" = None

    self.m_nCurveCount: "int" = None

END_GUI

# #endif//_GUI_PARTICLE_PATH_H_

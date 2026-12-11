# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlResourceParticleSystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlResourceParticleSystem.h` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlResourceParticleSystem.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from ..ntlresourcecomponentsystem import *  # noqa: F403 (it is fine)


class CNtlResourceParticleSystem(CNtlResourceComponentSystem):
    # public:  (we are all consenting adults here)
    self.m_nPointEmitterDataFlag: "RwUInt32" = None

    self.m_nParticleBatchMaxCount: "RwInt32" = None

    self.m_EmitterStandard: "RpPrtStdEmitterStandard" = None
    self.m_strTextureName: "str" = None

    self.m_EmitterPrtCol: "RpPrtStdEmitterPrtColor" = None
    self.m_EmitterPrtTexCoords: "RpPrtStdEmitterPrtTexCoords" = None
    self.m_EmitterPrtRotate: "RpPrtStdEmitterPrt2DRotate" = None
    self.m_EmitterPrtSize: "RpPrtStdEmitterPrtSize" = None
    self.m_EmitterPrtMatrix: "RpPrtStdEmitterPrtMatrix" = None

    self.m_EmitterPrtOrbitPoint: "SNtlPrtStdEmitterPrtOrbitPoint" = None
    self.m_EmitterPrtHurricane: "SNtlPrtStdEmitterPrtHurricane" = None

    self.m_PrtEmitterEmitter: "RpPrtAdvPrtEmitterEmitter" = None
    self.m_EmitterPrtMultiCol: "RpPrtAdvPrtMultiColorEmitter" = None
    self.m_EmitterPrtMultiTexCoords: "RpPrtAdvEmtPrtMultiTexCoords" = None
    self.m_EmitterPrtMultiSize: "RpPrtAdvPrtMultiSizeEmitter" = None

    self.m_EmitterPtList: "RpPrtAdvPointListEmitter" = None
    self.m_EmitterPtrSphere: "RpPrtAdvSphereEmitter" = None
    self.m_EmitterPtrCircle: "RpPrtAdvCircleEmitter" = None

    self.m_strSubSystem: "str" = None

    self.m_EmitterTrail: "SNtlPrtStdEmitterTrail" = None  #/< Trail Action 관련 프로퍼티
    self.m_fDepthBias: "RwReal" = None  #/< Depth Bias 값

    # public:  (we are all consenting adults here)
    def __init__(self, strName): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...

    def GetEmitterDataFlag(self) -> "RwInt32": ...
    def GetParticleDataFlag(self) -> "RwInt32": ...

    def CreateParticleClass(self, pEmitterClass, pParticleClass) -> "RwBool": ...
    def ResourceDataCopy(self, pEmitterClass, pEmitter) -> "RwBool": ...

    def Load(self, pFile) -> "RwBool": ...

    # public:  (we are all consenting adults here)
    def IsPointEmitterDataFlag(self, flag) -> "RwBool":
        return (m_nPointEmitterDataFlag == flag) ? True : False

    def SetFollowFlag(self, bFollow) -> None: ...  #/< 파티클이 생성위치를 따라다닐지 유무를 설정한다.

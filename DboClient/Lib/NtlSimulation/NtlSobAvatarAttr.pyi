# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobAvatarAttr.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobAvatarAttr.h` (86 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobAvatarAtt.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 11. 30
# Abstract		: Simulation object avatar attribute base class
#
# Desc         :
#


# #ifndef __NTL_SOBAVATAR_ATTR_H__  (preprocessor? i barely know her)
__NTL_SOBAVATAR_ATTR_H__ = True

from NtlSobPlayerAttr import *  # noqa: F403 (it is fine)

class CNtlSobAvatarAttr(CNtlSobPlayerAttr):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    self.m_uiExp: "RwUInt32" = None  # 현재 level에서의 current exp
    self.m_uiMaxExp: "RwUInt32" = None  # 현재 level에서의 max exp

    #////////////////////////////////////////////////////////////////////////

    self.m_wApRegen: "RwUInt16" = None
    self.m_wApSitdownRegen: "RwUInt16" = None
    self.m_wApBattleRegen: "RwUInt16" = None
    self.m_wApDegen: "RwUInt16" = None  # Just hang in air
    self.m_wApDegenFly: "RwUInt16" = None  # When flying
    self.m_wApDegenDash: "RwUInt16" = None  # When dash flying
    self.m_wApDegenAccel: "RwUInt16" = None  # When accel flying

    self.m_wRpRegen: "RwUInt16" = None  # RP 증가 속도.(/second)
    self.m_wRpDimimutionRate: "RwUInt16" = None  # RP 감소 속도.(/second)

    self.m_dwWeightLimit: "DWORD" = None
    self.m_fItemUpgradeBonusRate: "float" = None
    self.m_byExpBooster: "BYTE" = None
    self.m_byQuestDropRate: "BYTE" = None

    #////////////////////////////////////////////////////////////////////////

    self.m_uiZenny: "RwUInt32" = None

    self.m_uiSp: "RwUInt32" = None

    self.m_uiHonorPoint: "RwUInt32" = None  #/< 명예 포인트
    self.m_uiMudosaPoint: "RwUInt32" = None  #/< 무도사 포인트

    self.m_bCanChangeClass: "RwBool" = None  #/< 전직 가능 여부


    #////////////////////////////////////////////////////////////////////////
    # PC room related
    self.m_dwNetPy: "DWORD" = None  #/<
    self.m_dwHlsCash: "DWORD" = None  #/<
    self.m_dwWaguPoint: "DWORD" = None

    #////////////////////////////////////////////////////////////////////////

    self.m_bInvisibleTitleNameFlag: "bool" = None
    self.m_wszTitleName: "str" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self):
        pass

    def Create(self) -> "RwBool":
        SetClassID(SLCLASS_AVATAR)
        return True

    def Destroy(self) -> None:
        pass

    def HandleEvents(self, pMsg) -> None: ...

    def GetAP(self) -> "RwUInt32": ...


# #endif

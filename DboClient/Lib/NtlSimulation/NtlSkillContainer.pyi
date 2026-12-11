# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSkillContainer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSkillContainer.h` (192 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSkillContainer.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 4. 24
# Abstract		: Simulation skill container
#
# Desc         :
#

# #ifndef __NTL_SKILL_CONTAINER_H__  (preprocessor? i barely know her)
__NTL_SKILL_CONTAINER_H__ = True

# shared
from NtlSkill import *  # noqa: F403 (it is fine)

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSLServerDeclear import *  # noqa: F403 (it is fine)

NTL_MAX_PC_HAVE_ACTION_SKILL = 50

CNtlSobSkill = object  # forward declaration (python: "what is a forward declaration")
CNtlSobHTBSkill = object  # forward declaration (python: "what is a forward declaration")
CNtlSobActionSkill = object  # forward declaration (python: "what is a forward declaration")

class CNtlSkillContainer(RWS.CEventHandler):
    # protected:  (we are all consenting adults here)

    self.m_hSerial = [None] * NTL_MAX_PC_HAVE_SKILL  # was SERIAL_HANDLE[NTL_MAX_PC_HAVE_SKILL]
    /** skill 전체 slot */
    self.m_hHTBSerial = [None] * NTL_HTB_MAX_PC_HAVE_HTB_SKILL  # was SERIAL_HANDLE[NTL_HTB_MAX_PC_HAVE_HTB_SKILL]
    /** HTB Skill 분리*/
    self.m_hActionSerial = [None] * NTL_MAX_PC_HAVE_ACTION_SKILL  # was SERIAL_HANDLE[NTL_MAX_PC_HAVE_ACTION_SKILL]

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def HandleEvents(self, pMsg) -> None:
        pass

    def SetSkillSerial(self, iSoltIdx, hSerial) -> None: ...
    def SetHTBSkillSerial(self, iSlotIdx, hSerial) -> None: ...
    def SetActionSkillSerial(self, iSlotIdx, hSerial) -> None: ...

    def GetSkillCount(self) -> "RwInt32": ...
    def GetSkill(self, iSlotIdx) -> "CNtlSobSkill": ...
    def GetSkillFromTableId(self, uiTblId) -> "CNtlSobSkill": ...
    def GetSameKindSkillFromTableId(self, uiTblId) -> "CNtlSobSkill": ...
    def GetSkillFromTable(self, iSlotIdx) -> "sSKILL_TBLDAT": ...
    def GetSkillSlotIdx(self, hSerial) -> "RwInt32": ...
    def SkillExists(self, minIdx, maxIdx) -> "RwBool": ...  # Upgrade 체크용.
    def IsNeedSkillPre(self, curIdx) -> "RwBool": ...

    def GetHTBSkillCount(self) -> "RwInt32": ...
    def GetHTBSkill(self, iSlotIdx) -> "CNtlSobHTBSkill": ...
    def GetHTBSkillFromTableId(self, uiTblId) -> "CNtlSobHTBSkill": ...
    def GetHTBSkillFromTable(self, iSlotIdx) -> "sHTB_SET_TBLDAT": ...
    def GetHTBSkillSlotIDx(self, hSerial) -> "RwInt32": ...

    def GetActionSkillCount(self) -> "RwInt32": ...
    def GetActionSkill(self, iSlotIdx) -> "CNtlSobActionSkill": ...
    def GetActionSkillFromTableId(self, uiTblId) -> "CNtlSobActionSkill": ...
    def GetActionSkillFromTable(self, iSlotIdx) -> "sACTION_TBLDAT": ...
    def GetActionSkillSlotIDx(self, hSerial) -> "RwInt32": ...


#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


class CNtlAvatarSkillContainer(CNtlSkillContainer):
    # private:  (we are all consenting adults here)

    self.m_bDashPossible: "RwBool" = None
    self.m_dwDashReqLP: "DWORD" = None
    self.m_wDashReqEP: "RwUInt16" = None
    self.m_wDashReqRP: "RwUInt16" = None

    self.m_bChargingPossible: "RwBool" = None
    self.m_bBlockingPossible: "RwBool" = None
    self.m_bAirPossible: "bool" = None

    # private:  (we are all consenting adults here)

    def CreateEventHandler(self, pMsg) -> None: ...
    def AddEventHandler(self, pMsg) -> None: ...
    def UpgradeEventHandler(self, pMsg) -> None: ...
    def ResetOneEventHandler(self, pMsg) -> None: ...
    def SkillAction(self, pMsg) -> None: ...

    def AddHTBEventHandler(self, msg) -> None: ...
    def HTBSkillAction(self, msg) -> None: ...

    def SocialActionCooling(self, msg) -> None: ...

    def RPBonusSetupHandler(self, msg) -> None: ...

    def SkillInitHandler(self, msg) -> None: ...
    def PassiveSkillEffectHandler(self, msg) -> None: ...

    # passive skill 판단.
    def PassiveSkillDetecting(self, uiTblId) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def HandleEvents(self, pMsg) -> None: ...

    def CanDash(self, dwDashReqLP, wDashReqEP, wDashReqRP) -> "RwBool": ...

    def CanAir(self) -> "bool": ...

    def CanCharging(self) -> "RwBool": ...
    def CanBlocking(self) -> "RwBool": ...

def CanDash(self, dwDashReqLP, wDashReqEP, wDashReqRP) -> "RwBool":
    dwDashReqLP = m_dwDashReqLP
    wDashReqEP = m_wDashReqEP
    wDashReqRP = m_wDashReqRP

    return m_bDashPossible

def CanAir(self) -> "bool":
    return m_bAirPossible

def CanCharging(self) -> "RwBool":
    return m_bChargingPossible

def CanBlocking(self) -> "RwBool":
    return m_bBlockingPossible

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


class CNtlPetSkillContainer(RWS.CEventHandler):
    # protected:  (we are all consenting adults here)

    self.m_hSerial = [None] * NTL_MAX_NPC_HAVE_SKILL  # was SERIAL_HANDLE[NTL_MAX_NPC_HAVE_SKILL]
    /** skill 전체 slot */
    self.m_byUseBasis = [None] * NTL_MAX_NPC_HAVE_SKILL  # was RwUInt8[NTL_MAX_NPC_HAVE_SKILL]
    /** skill AI Basis */
    self.m_wUseLp = [None] * NTL_MAX_NPC_HAVE_SKILL  # was RwUInt16[NTL_MAX_NPC_HAVE_SKILL]
    /** skill AI Lp 조건 */
    self.m_wUseTime = [None] * NTL_MAX_NPC_HAVE_SKILL  # was RwUInt16[NTL_MAX_NPC_HAVE_SKILL]
    /** skill AI Time 조건 */

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def HandleEvents(self, pMsg) -> None: ...

    def SetSkillSerial(self, iSlotIdx, hSerial) -> None: ...
    def SetSkillUseBasis(self, iSlotIdx, byUseBasis) -> None: ...
    def SetSkillUseLp(self, iSlotIdx, wUseLp) -> None: ...
    def SetSkillUseTime(self, iSlotIdx, wUseTime) -> None: ...

    def GetSkillCount(self) -> "RwInt32": ...
    def GetSkill(self, iSlotIdx) -> "CNtlSobSkill": ...
    def GetSkillFromTableId(self, uiTblId) -> "CNtlSobSkill": ...
    def GetSkillFromTable(self, iSlotIdx) -> "sSKILL_TBLDAT": ...
    def GetSkillSlotIdx(self, hSerial) -> "RwInt32": ...
    def GetSkillUseBasis(self, iSlotIdx) -> "RwUInt8": ...
    def GetSkillUseLp(self, iSlotIdx) -> "RwUInt16": ...
    def GetSkillUseTime(self, iSlotIdx) -> "RwUInt16": ...

# #endif

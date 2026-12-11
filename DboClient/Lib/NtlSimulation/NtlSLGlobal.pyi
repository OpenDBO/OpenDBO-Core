# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLGlobal.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLGlobal.h` (479 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File         : NtlSobGlobal.h
# Author       : HyungSuk, Jang
# Copyright    : (c) NTL
# Date         : 2005. 8. 23
# Abstract     : Simulation global type
#
# Desc         :
#

# #ifndef __NTL_SLGLOBAL_H__  (preprocessor? i barely know her)
__NTL_SLGLOBAL_H__ = True


CNtlSobAvatar = object  # forward declaration (python: "what is a forward declaration")
CNtlSLPacketGenerator = object  # forward declaration (python: "what is a forward declaration")
CNtlNetSender = object  # forward declaration (python: "what is a forward declaration")
CNtlTriggerSyncManager = object  # forward declaration (python: "what is a forward declaration")

from NtlCharacter import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)
from NtlMail import *  # noqa: F403 (it is fine)
from NtlSkill import *  # noqa: F403 (it is fine)
from NtlSobSkill import *  # noqa: F403 (it is fine)
from NtlWorld import *  # noqa: F403 (it is fine)
from NtlPacketLockManager import *  # noqa: F403 (it is fine)
from NtlQuest import *  # noqa: F403 (it is fine)
from NtlRankBattle import *  # noqa: F403 (it is fine)
from NtlSLTBudokai import *  # noqa: F403 (it is fine)
from NtlTeleport import *  # noqa: F403 (it is fine)
from NtlDojo import *  # noqa: F403 (it is fine)
from NtlMascot import *  # noqa: F403 (it is fine)
from NtlDWC import *  # noqa: F403 (it is fine)

#
# \brief Avatar Info
@dataclass  # was a struct
class _SAvatarInfo:
    self.uiSerialId: "RwUInt32" = None  # avatar serial id
    self.sCharPf: "sPC_PROFILE" = None  # avatar profile
    self.sCharState: "sCHARSTATE" = None  # avatar state
    self.wItemCount: "RwUInt16" = None  # Valid item count
    self.sItemPf = [None] * NTL_MAX_COUNT_USER_HAVE_INVEN_ITEM  # was sITEM_PROFILE[NTL_MAX_COUNT_USER_HAVE_INVEN_ITEM]  # item profile
    self.bySkillCount: "RwUInt8" = None  # Valid skill count
    self.sSkillPf = [None] * NTL_MAX_PC_HAVE_SKILL  # was sSKILL_INFO[NTL_MAX_PC_HAVE_SKILL]  # skill profile
    self.byHTBCount: "RwUInt8" = None  # Valid HTB count
    self.sHTBPf = [None] * NTL_HTB_MAX_PC_HAVE_HTB_SKILL  # was sHTB_SKILL_INFO[NTL_HTB_MAX_PC_HAVE_HTB_SKILL]  # HTB profile
    self.byBuffCount: "RwUInt8" = None
    self.sBuffPf = [None] * DBO_MAX_BUFF_CHARACTER_HAS  # was sBUFF_INFO[DBO_MAX_BUFF_CHARACTER_HAS]
    self.sOldWorldInfo: "sWORLD_INFO" = None
    self.sWorldInfo: "sWORLD_INFO" = None
    self.sQuestCompleteInfo: "sQUEST_COMPLETE_INFO" = None  # Quest completion information
    self.byQuestProgressInfoCount: "RwUInt8" = None  # Number of ongoing quest info
    self.sQuestProgressInfo = [None] * eMAX_CAN_PROGRESS_QUEST_NUM  # was sQUEST_PROGRESS_INFO[eMAX_CAN_PROGRESS_QUEST_NUM]  # Ongoing quest info
    self.sQuestInventoryInfo: "sQUEST_INVENTORY_FULLDATA" = None  # Quest inventory info
    self.bySetQuickSlotInfo: "RwUInt8" = None  # TRUE if quick slot info is loaded
    self.byQuickSlotInfoCount: "RwUInt8" = None  # Number of quick slot info
    self.sQuickSlotInfo = [None] * NTL_CHAR_QUICK_SLOT_MAX_COUNT  # was sQUICK_SLOT_PROFILE[NTL_CHAR_QUICK_SLOT_MAX_COUNT]  # Quick slot info
    self.byMaxRpStock: "RwUInt8" = None  #/< Maximum RP Stock count

    self.byMailCount: "RwUInt8" = None  # Mail count
    self.byUnreadMailCountNormal: "RwUInt8" = None  # Unread mail: Normal mail
    self.byUnreadMailCountManager: "RwUInt8" = None  # Unread mail: Manager mail

    self.acWarFogFlag = [None] * NTL_MAX_SIZE_WAR_FOG  # was char[NTL_MAX_SIZE_WAR_FOG]  # War fog info

    self.abyTitleIndexFlag = [None] * NTL_MAX_CHAR_TITLE_COUNT_IN_FLAG  # was char[NTL_MAX_CHAR_TITLE_COUNT_IN_FLAG]

    self.sRankBattleScoreInfo: "sRANKBATTLE_SCORE_INFO" = None  # Rank battle achievement info

    self.wWaguCoin: "RwUInt16" = None  # HLS slot machine wagu coin balance
    self.wEventCoin: "RwUInt16" = None  # HLS slot machine event coin balance

    self.byDojoBriefCount: "RwUInt8" = None
    self.sDojoBrief = [None] * DBO_MAX_COUNT_DOJO_IN_WORLD  # was sDBO_DOJO_BRIEF[DBO_MAX_COUNT_DOJO_IN_WORLD]

    self.aPortalID = [None] * NTL_PORTAL_MAX_COUNT  # was PORTALID[NTL_PORTAL_MAX_COUNT]  # Registered portals

    self.bCombatMode: "bool" = None


#
# \brief Summon pet info
@dataclass  # was a struct
class _SSummonPetInfo:
    self.uiSerialId: "RwUInt32" = None  # avatar summon pet serial id
    self.sCharPf: "sSUMMON_PET_PROFILE" = None  # avatar summon pet profile
    self.sCharState: "sCHARSTATE" = None  # avatar summon pet character state

#
# \brief Summon pet skill info
@dataclass  # was a struct
class _SSummonPetSkillInfo:
    self.bySkillCount: "RwUInt8" = None  # avatar summon pet skill count
    self.aSkillInfo = [None] * NTL_MAX_NPC_HAVE_SKILL  # was sSKILL_INFO_PET[NTL_MAX_NPC_HAVE_SKILL]  # avatar summon pet skill info

#
# \brief Tenkaichi Budokai tournament status info
@dataclass  # was a struct
class _STenkaichiBudokaiInfo:
    self.sStateInfo: "sBUDOKAI_UPDATE_STATE_INFO" = None  #/< Tenkaichi Budokai main state
    self.sMatchStateInfo = [None] * MAX_BUDOKAI_STATE  # was sBUDOKAI_UPDATE_MATCH_STATE_INFO[MAX_BUDOKAI_STATE]  #/< Match status
    self.sJoinInfo: "sBUDOKAI_JOIN_INFO" = None  #/< Player participation status

# Mascot
@dataclass  # was a struct
class _SMascotInfo:
    self.wCount: "RwUInt16" = None
    self.asMascotData = [None] * GMT_MAX_PC_HAVE_MASCOT  # was sMASCOT_DATA_EX[GMT_MAX_PC_HAVE_MASCOT]
    self.bySummonIndex: "RwUInt8" = None  #/< byIndex of the summoned mascot, INVALID_BYTE when none
    RwUInt32 adwSkillCoolEnd[GMT_MAX_PC_HAVE_MASCOT][DBO_MASCOT_MAX_SKILL_COUNT]  #/< GetTickCount() at which each skill is ready, by mascot byIndex

    def Reset(self) -> None:
        wCount = 0
        bySummonIndex = INVALID_BYTE
        memset(asMascotData, 0xFF, len(asMascotData))
        memset(adwSkillCoolEnd, 0, len(adwSkillCoolEnd))

    def Find(self, byIndex) -> "sMASCOT_DATA_EX":
        for i in range(0, wCount):
            if asMascotData[i].byIndex == byIndex:
                return &asMascotData[i]

        return None

    def GetSummoned(self) -> "sMASCOT_DATA_EX":
        if bySummonIndex == INVALID_BYTE:
            return None

        return Find(bySummonIndex)

    def StartSkillCoolTime(self, byIndex, bySlot, dwCoolTime) -> None:
        if byIndex < GMT_MAX_PC_HAVE_MASCOT and bySlot < DBO_MASCOT_MAX_SKILL_COUNT:
            adwSkillCoolEnd[byIndex][bySlot] = GetTickCount() + dwCoolTime

    def GetSkillCoolTimeLeft(self, byIndex, bySlot) -> "RwUInt32":
        if byIndex >= GMT_MAX_PC_HAVE_MASCOT or bySlot >= DBO_MASCOT_MAX_SKILL_COUNT:
            return 0

        dwNow = GetTickCount()
        return adwSkillCoolEnd[byIndex][bySlot] > dwNow ? adwSkillCoolEnd[byIndex][bySlot] - dwNow : 0

    def Add(self, sData) -> None:
        if wCount >= GMT_MAX_PC_HAVE_MASCOT:
            return

        asMascotData[wCount += 1] = sData

    def Remove(self, byIndex) -> None:
        for i in range(0, wCount):
            if asMascotData[i].byIndex != byIndex:
                continue

            while True:  # was: for(RwUInt16 j = i; j + 1 < wCount; ++j)  TODO(snake): figure out what this loop does
                asMascotData[j] = asMascotData[j + 1]

            wCount -= 1
            memset(asMascotData[wCount], 0xFF, len(sMASCOT_DATA_EX))

            if bySummonIndex == byIndex:
                bySummonIndex = INVALID_BYTE

            if byIndex < GMT_MAX_PC_HAVE_MASCOT:
                memset(adwSkillCoolEnd[byIndex], 0, len(adwSkillCoolEnd[byIndex]))

            return

# Dragon World Challenge
@dataclass  # was a struct
class _SDwcInfo:
    self.byRemainCount: "RwUInt8" = None  #/< dwc entries left today, from the last world count info or proposal
    self.byScenarioCount: "RwUInt8" = None
    self.asScenario = [None] * MAX_DWC_COUNT  # was sDWC_SCENARIO_INFO[MAX_DWC_COUNT]  #/< card grade and clear count of the played dwcs
    self.abyAchievementComplete = [None] * DWC_ACHIEVEMENT_INFO_BYTE_COUNT  # was RwUInt8[DWC_ACHIEVEMENT_INFO_BYTE_COUNT]  #/< completed achievements, the admission conditions of the dwcs

    def Reset(self) -> None:
        byRemainCount = 0
        byScenarioCount = 0
        memset(asScenario, 0xFF, len(asScenario))
        memset(abyAchievementComplete, 0, len(abyAchievementComplete))

    def FindScenario(self, dwcTblidx) -> "sDWC_SCENARIO_INFO":
        for i in range(0, byScenarioCount):
            if asScenario[i].dwcTblidx == dwcTblidx:
                return &asScenario[i]

        return None

    def AddScenario(self, dwcTblidx) -> "sDWC_SCENARIO_INFO":
        if sDWC_SCENARIO_INFO* pScenario = FindScenario(dwcTblidx):
            return pScenario

        if byScenarioCount >= MAX_DWC_COUNT:
            return None

        pScenario = &asScenario[byScenarioCount += 1]
        pScenario.dwcTblidx = dwcTblidx

        for i in range(0, MAX_DWC_MISSION_COUNT_PER_SCENARIO):
            pScenario.asMission[i].byRewardGrade = INVALID_DWC_REWARD_GRADE
            pScenario.asMission[i].wClearCount = 0

        return pScenario

    def IsAchievementComplete(self, uiIdx) -> "bool":
        if uiIdx >= DWC_ACHIEVEMENT_INFO_BIT_COUNT:
            return False

        return (abyAchievementComplete[uiIdx / 8] & (0x01 << (uiIdx % 8))) != 0

    def SetAchievementComplete(self, uiIdx) -> None:
        if uiIdx < DWC_ACHIEVEMENT_INFO_BIT_COUNT:
            abyAchievementComplete[uiIdx / 8] |= 0x01 << (uiIdx % 8)

# objectives a server script shows to the avatar (GU_SERVERSCRIPT_EVENTSTATUS_*)
@dataclass  # was a struct
class SServerScriptEventStatus:
    self.byGroup: "RwUInt8" = None
    self.byIndex: "RwUInt8" = None
    self.textTblidx: "RwUInt32" = None  #/< cs text table
    self.byType: "RwUInt8" = None  #/< eSERVERSCRIPT_EVENTSTATUS_TYPE
    self.wCount: "RwUInt16" = None
    self.wMaxCount: "RwUInt16" = None
    self.bSelected: "RwBool" = None  #/< done

LIST_SERVERSCRIPT_EVENTSTATUS = list

#
# \brief    !! AdjustMoney !!
# Saving type to manage adjustments in money between server and client. (Party, Mail, etc.)
@dataclass  # was a struct
class SAdjustZennyInfo:
    class ZENNYADJUSTTYPE(IntEnum):
        USER_TRADE = auto()
        PARTY_CHARM = auto()
        MAIL_BOX = auto()
        PARTY_INVEN = auto()
        NUM_TYPE = auto()

    self.m_aiAdjustZenny = [None] * NUM_TYPE  # was RwInt32[NUM_TYPE]

    def Init(self) -> None: ...
    def SetAdjustZenny(self, eType, nValue) -> None: ...
    def GetAdjustZenny(self, eType) -> "RwInt32": ...

@dataclass  # was a struct
class SAvatarRecipeInfo:
    self.wCount: "RwUInt16" = None
    self.asRecipeData = [None] * NTL_ITEM_RECIPE_MAX_COUNT  # was sRECIPE_DATA[NTL_ITEM_RECIPE_MAX_COUNT]

#
# \brief    !! PassiveSkillEffect !!
# Stores skill changes related to passive skills.
@dataclass  # was a struct
class SPassiveSkillEffect:
    self.SkillTblidx: "RwUInt32" = None
    self.bySlotidx: "RwUInt8" = None
    self.sUpdatedSkillData: "sDBO_UPDATED_SKILL_DATA" = None

LIST_PASSIVE_SKILL_EFFECT = list
LIST_PASSIVE_SKILL_EFFECT_ITER = list.iterator

#
# \brief GameManiaTime
# Stores GMT information
@dataclass  # was a struct
class SGameManiaTimeInfo:
    self.byGMTResetCount: "RwUInt8" = None
    self.sCurrent: "sGAME_MANIA_TIME_DATA" = None
    self.sNext: "sGAME_MANIA_TIME_DATA" = None

#
# \ingroup Simulation
# \brief Public singleton class for global access in the Simulation layer.
class CNtlSLGlobal:
    # private:  (we are all consenting adults here)

    self.m_pInstance: "CNtlSLGlobal" = None

    self.m_sAvatarInfo: "SAvatarInfo" = None  #/< Singleton holding avatar info during gameplay
    self.m_sTenkaichiBudokaiInfo: "STenkaichiBudokaiInfo" = None  #/< Singleton holding Tenkaichi Budokai tournament info
    self.m_sSummonPetInfo: "SSummonPetInfo" = None  #/< Info provided when avatar summons a pet
    self.m_sSummonPetSkillInfo: "SSummonPetSkillInfo" = None  #/< Info provided when avatar summons a pet (skill)
    self.m_sAdjustZennyInfo: "SAdjustZennyInfo" = None  #/< Manages type of money adjustment between server and client.
    self.m_sAvatarRecipeInfo: "SAvatarRecipeInfo" = None  #/< Singleton holding recipe data of the avatar
    self.m_sGameManiaTimeInfo: "SGameManiaTimeInfo" = None
    self.m_listPassveSkillEffectInfo: "LIST_PASSIVE_SKILL_EFFECT" = None  #/< Info related to applied passive skill effects during gameplay.

    self.m_pSobAvatar: "CNtlSobAvatar" = None  #/< Instance pointer of avatar object
    self.m_bWorldUpdateAvaterPos: "RwBool" = None
    self.m_ServerTimeOffset: "DBOTIME" = None  #/< (Server time - Client), used relative to client time.

    self.m_hNpcFacingHandle: "HOBJECT" = None

    # Mascot
    self.m_sMascotInfo: "SMascotInfo" = None

    # Dragon World Challenge
    self.m_sDwcInfo: "SDwcInfo" = None
    self.m_listServerScriptEventStatus: "LIST_SERVERSCRIPT_EVENTSTATUS" = None

    # public:  (we are all consenting adults here)

    self.m_bSelectSkillMode: "bool" = None
    self.m_hSelectSkillModeHandle: "SERIAL_HANDLE" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CNtlSLGlobal": ...

    def Create(self, bVirtualNet) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Reset(self) -> None: ...
    def ResetTenkaichiBudokaiInfo(self) -> None: ...

    def GetAvatarInfo(self) -> "SAvatarInfo": ...

    def GetAvatarSummonPetInfo(self) -> "SSummonPetInfo": ...
    def GetAvatarSummonPetSkillInfo(self) -> "SSummonPetSkillInfo": ...
    def GetTBudokaiStateInfo(self) -> "STenkaichiBudokaiInfo": ...
    def GetAdjustZennyInfo(self) -> "SAdjustZennyInfo": ...
    def GetAvatarRecipeInfo(self) -> "SAvatarRecipeInfo": ...
    def GetGameManiaTimeInfo(self) -> "SGameManiaTimeInfo": ...
    def GetPassiveSkillEffectInfo(self) -> "LIST_PASSIVE_SKILL_EFFECT": ...

    def SetSobAvatar(self, pSobAvatar) -> None: ...
    def GetSobAvatar(self) -> "CNtlSobAvatar": ...

    def IsSkillSelectMode(self) -> "bool": ...
    def GetSkillSelectModeHandle(self) -> "SERIAL_HANDLE": ...

    def SetWorldUpdateAvatarPosition(self, bAvatarPos) -> None: ...
    def IsWorldUpdateAvaterPosition(self) -> "RwBool": ...

    def SetServerTime(self, serverTime) -> None: ...
    def GetServerTime(self) -> "DBOTIME": ...

    def SetNpcFacingHandle(self, hHandle) -> None:
        m_hNpcFacingHandle = hHandle
    def GetNpcFacingHandle(self) -> "HOBJECT":
        return m_hNpcFacingHandle

    # Mascot
    def GetAvatarMascotInfo(self) -> "SMascotInfo": ...

    # Dragon World Challenge
    def GetDwcInfo(self) -> "SDwcInfo":
        return &m_sDwcInfo
    def GetServerScriptEventStatus(self) -> "LIST_SERVERSCRIPT_EVENTSTATUS":
        return &m_listServerScriptEventStatus

def GetNtlSLGlobal() -> "CNtlSLGlobal":
    return CNtlSLGlobal.GetInstance()

# Inline ----------
def GetAvatarInfo(self) -> "SAvatarInfo":
    return &m_sAvatarInfo

def GetAvatarSummonPetInfo(self) -> "SSummonPetInfo":
    return &m_sSummonPetInfo

def GetAvatarSummonPetSkillInfo(self) -> "SSummonPetSkillInfo":
    return &m_sSummonPetSkillInfo

def GetAvatarRecipeInfo(self) -> "SAvatarRecipeInfo":
    return &m_sAvatarRecipeInfo

def SetSobAvatar(self, pSobAvatar) -> None:
    m_pSobAvatar = pSobAvatar

def SetWorldUpdateAvatarPosition(self, bAvatarPos) -> None:
    m_bWorldUpdateAvaterPos = bAvatarPos

def IsWorldUpdateAvaterPosition(self) -> "RwBool":
    return m_bWorldUpdateAvaterPos

def GetTBudokaiStateInfo(self) -> "STenkaichiBudokaiInfo":
    return &m_sTenkaichiBudokaiInfo

def GetAdjustZennyInfo(self) -> "SAdjustZennyInfo":
    return &m_sAdjustZennyInfo

def GetPassiveSkillEffectInfo(self) -> "LIST_PASSIVE_SKILL_EFFECT":
    return &m_listPassveSkillEffectInfo

def GetGameManiaTimeInfo(self) -> "SGameManiaTimeInfo":
    return &m_sGameManiaTimeInfo

def SetServerTime(self, serverTime) -> None:
    m_ServerTimeOffset = serverTime - time(None)

def GetServerTime(self) -> "DBOTIME":
    return time(None) + m_ServerTimeOffset

# Mascot
def GetAvatarMascotInfo(self) -> "SMascotInfo":
    return &m_sMascotInfo

# #endif

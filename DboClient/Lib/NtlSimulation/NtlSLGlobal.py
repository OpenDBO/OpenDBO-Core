# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLGlobal.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLGlobal.cpp` (146 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlNetSender import *  # noqa: F403 (it is fine)
from NtlTriggerDirectSync import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)

CNtlSLGlobal* CNtlSLGlobal.m_pInstance = 0
bool CNtlSLGlobal.m_bSelectSkillMode = False
SERIAL_HANDLE CNtlSLGlobal.m_hSelectSkillModeHandle = INVALID_SERIAL_ID

#
# \brief Construction
def __init__(self):
    NTL_PRE(m_pInstance == 0)
    m_pInstance = self

    Reset()
    memset(m_sSummonPetSkillInfo, 0, len(SSummonPetSkillInfo))

    m_pSobAvatar = None
    m_bWorldUpdateAvaterPos = True

    m_hNpcFacingHandle = INVALID_HOBJECT

#
# \brief Destruction
def __del__(self):
    m_pInstance = None

#
# \brief Get Instance
def GetInstance(self) -> "CNtlSLGlobal":
    return m_pInstance

#
# \brief Create
# \param bVirtualNet		(RwBool) Whether virtual network can be used or not
# \return Success or failure
def Create(self, bVirtualNet) -> "RwBool":
    NTL_FUNCTION("CNtlSLGlobal::Create")


    NTL_RETURN(True)

def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this

def Reset(self) -> None:
    memset(m_sAvatarInfo, 0, len(SAvatarInfo))

    m_pSobAvatar = None

    m_sAdjustZennyInfo.Init()
    m_listPassveSkillEffectInfo.clear()
    memset( m_sAvatarRecipeInfo, 0xFF, len( sRECIPE_DATA ) * NTL_ITEM_RECIPE_MAX_COUNT )
    m_sAvatarRecipeInfo.wCount = 0

    m_sMascotInfo.Reset()

    m_sDwcInfo.Reset()
    m_listServerScriptEventStatus.clear()

    # Gmt Reset
    memset( m_sGameManiaTimeInfo, 0xFF, len( SGameManiaTimeInfo ) )

    ResetTenkaichiBudokaiInfo()

    m_ServerTimeOffset = 0

    m_sAvatarInfo.bCombatMode = False

def GetSobAvatar(self) -> "CNtlSobAvatar":
    if m_pSobAvatar == None:
        m_pSobAvatar = CNtlSobAvatar(GetNtlSobManager().GetSobObject(m_sAvatarInfo.uiSerialId))

    return m_pSobAvatar

def IsSkillSelectMode(self) -> "bool":
    return m_bSelectSkillMode

def GetSkillSelectModeHandle(self) -> "SERIAL_HANDLE":
    return m_hSelectSkillModeHandle

def ResetTenkaichiBudokaiInfo(self) -> None:
    # Tenkaichi Budokai info reset
    memset(m_sTenkaichiBudokaiInfo, 0, len(STenkaichiBudokaiInfo))
    m_sTenkaichiBudokaiInfo.sMatchStateInfo[BUDOKAI_MATCH_TYPE_INDIVIDIAUL].byState = INVALID_BUDOKAI_MATCH_TYPE
    m_sTenkaichiBudokaiInfo.sMatchStateInfo[BUDOKAI_MATCH_TYPE_TEAM].byState = INVALID_BUDOKAI_MATCH_TYPE
    m_sTenkaichiBudokaiInfo.sJoinInfo.byMatchType = INVALID_BUDOKAI_MATCH_TYPE
    m_sTenkaichiBudokaiInfo.sJoinInfo.byJoinState = INVALID_BUDOKAI_JOIN_STATE
    m_sTenkaichiBudokaiInfo.sJoinInfo.byJoinResult = INVALID_BUDOKAI_JOIN_RESULT

#
# \brief SAdjustZenny

def Init(self) -> None:
    memset( m_aiAdjustZenny, 0, len( m_aiAdjustZenny ) )

def SetAdjustZenny(self, eType, nValue) -> None:
    NTL_ASSERT( eType >= 0 and eType < NUM_TYPE, "SAdjustZenny::SetAdjustZenny : Invalid Adjust Type" )
    m_aiAdjustZenny[eType] = nValue

    if GetNtlSLGlobal().GetSobAvatar():
        CNtlSLEventGenerator.SobUpdate( GetNtlSLGlobal().GetSobAvatar().GetSerialID(), EVENT_AIUT_ZENNY, 0 )

def GetAdjustZenny(self, eType) -> "RwInt32":
    NTL_ASSERT( eType >= 0 and eType < NUM_TYPE, "SAdjustZenny::GetAdjustZenny : Invalid Adjust Type" )
    return m_aiAdjustZenny[eType]

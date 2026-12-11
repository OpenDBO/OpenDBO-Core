# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/PetitionManager.py

Python module, lovingly hand-ported from `DboClient/Client/Main/PetitionManager.cpp` (191 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from PetitionManager import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# share
from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlPetition import *  # noqa: F403 (it is fine)

# framework
from NtlStage import *  # noqa: F403 (it is fine)

# cleint
from StageManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)


CPetitionManager* CPetitionManager.m_pInstance = None

def __init__(self):
    m_Petition.petitionID = INVALID_PETITIONID
    m_Petition.iCategory = PETITION_CATEGORY_1_INVALID
    m_Petition.iCategory2 = PETITION_CATEGORY_2_INVALID

    m_GMChat.GMID = INVALID_ACCOUNTID
    m_GMChat.bNeedSatsifaction = False
    m_GMChat.bGMChatting = False

def __del__(self):
    pass  # TODO(snake): port the rest of this


def CreateInstance(self) -> "RwBool":
    NTL_ASSERT(not m_pInstance, "CPetitionManager::CreateInstance, Already exist petition manager")

    m_pInstance = NTL_NEW CPetitionManager
    if not m_pInstance.Create():
        CPetitionManager.DestroyInstance()
        return False

    return True

def DestroyInstance(self) -> None:
    if not m_pInstance:
        return

    m_pInstance.Destroy()
    NTL_DELETE(m_pInstance)

def Create(self) -> "RwBool":
    return True

def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this


def FinishPetition(self) -> None:
    m_Petition.petitionID = INVALID_PETITIONID
    m_Petition.iCategory = PETITION_CATEGORY_1_INVALID
    m_Petition.iCategory2 = PETITION_CATEGORY_2_INVALID
    m_Petition.wstrPetitionContent.clear()

def StartGMChatting(self, petitionID, GMID, pwcName, bNeedSatsifaction) -> None:
    pStage = CStageManager.GetInstance().GetActiveStage()
    if not pStage:
        # 유저가 아직 월드에 들어가지 않았다
        GetDboGlobal().GetChatPacketGenerator().SendPetitionChatStartRes(PETITION_NOT_YET_ENTER_WORLD, GMID)
        return

    strStageName = pStage.GetName()
    if strStageName != GAME_STAGE_NAME:
        # 유저가 아직 월드에 들어가지 않았다
        GetDboGlobal().GetChatPacketGenerator().SendPetitionChatStartRes(PETITION_NOT_YET_ENTER_WORLD, GMID)
        return

    if IsGMChatting():
        # 유저가 이미 GM 채팅중이다
        GetDboGlobal().GetChatPacketGenerator().SendPetitionChatStartRes(PETITION_AREADY_GM_CHATTING, GMID)
        return


    if False == GetDboGlobal().GetChatPacketGenerator().SendPetitionChatStartRes(CHAT_SUCCESS, GMID):
        return

    # 유저가 진정을 넣지 않아도 GM이 진정을 생성하여 유저와 능동적으로 채팅을 할 수 있다
    m_Petition.petitionID = petitionID

    m_GMChat.bGMChatting = True
    m_GMChat.bNeedSatsifaction = bNeedSatsifaction
    m_GMChat.GMID = GMID

    if pwcName:
        m_GMChat.wstrGMName = pwcName
    else:
        m_GMChat.wstrGMName = L"GM"

def EndGMChatting(self) -> None:
    FinishPetition()

    m_GMChat.bGMChatting = False
    m_GMChat.bNeedSatsifaction = False
    m_GMChat.GMID = INVALID_ACCOUNTID
    m_GMChat.wstrGMName.clear()

def SetPetitionID(self, petitionID) -> None:
    NTL_ASSERT(m_Petition.petitionID == INVALID_PETITIONID, "CPetitionManager::SetPetitionID, Already exist petition ID")

    m_Petition.petitionID = petitionID

def SetPetitionContent(self, iCategory, iCategory2, pwcText) -> None:
    m_Petition.iCategory = iCategory
    m_Petition.iCategory2 = iCategory2
    m_Petition.wstrPetitionContent = pwcText

def GetPetitionID(self) -> "PETITIONID":
    return m_Petition.petitionID

def GetCategory(self) -> "RwInt32":
    return m_Petition.iCategory

def GetCategory2(self) -> "RwInt32":
    return m_Petition.iCategory2

def GetPetitionContent(self) -> "WCHAR":
    return m_Petition.wstrPetitionContent.c_str()

def GetChattingGMID(self) -> "ACCOUNTID":
    return m_GMChat.GMID

def GetChattingGMName(self) -> "WCHAR":
    return m_GMChat.wstrGMName.c_str()

def HavePetition(self) -> "RwBool":
    if m_Petition.petitionID == INVALID_PETITIONID:
        return False

    return True

def IsGMChatting(self) -> "RwBool":
    return m_GMChat.bGMChatting

def IsNeedSatisfation(self) -> "RwBool":
    return m_GMChat.bNeedSatsifaction

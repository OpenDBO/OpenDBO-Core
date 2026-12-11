# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobPlayer.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobPlayer.cpp` (424 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobPlayer import *  # noqa: F403 (it is fine)

# shared
from PcTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from CharTitleTable import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLPlayerName import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)

# simulation
from TableContainer import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlFSMDef import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobPetAttr import *  # noqa: F403 (it is fine)
from NtlSobPet import *  # noqa: F403 (it is fine)
from NtlSobPlayerAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobAttrFactory import *  # noqa: F403 (it is fine)
from NtlFSMCharActLayer import *  # noqa: F403 (it is fine)
from NtlBehaviorData import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobCharProxyDecoration import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSobMascot import *  # noqa: F403 (it is fine)



def __init__(self):
    for i in range(0, NTL_MAX_HAVE_PET):
        m_hPet[i] = INVALID_SERIAL_ID

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    return True

def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this

def SetSerialId(self, byIdx, hSerialId) -> None:
    if byIdx >= NTL_MAX_HAVE_PET:
        return

    m_hPet[byIdx] = hSerialId

def GetSerialId(self, byIdx) -> "SERIAL_HANDLE":
    if byIdx >= NTL_MAX_HAVE_PET:
        return INVALID_SERIAL_ID

    return m_hPet[byIdx]


def AddPet(self, hSerialId) -> None:
    for i in range(0, NTL_MAX_HAVE_PET):
        if m_hPet[i] == INVALID_SERIAL_ID:
            m_hPet[i] = hSerialId

def RemovePet(self, hSerialId) -> None:
    for i in range(0, NTL_MAX_HAVE_PET):
        if m_hPet[i] == hSerialId:
            m_hPet[i] = INVALID_SERIAL_ID

def FindPetFromSkillTable(self, uiTblIdx) -> "SERIAL_HANDLE":
    for i in range(0, NTL_MAX_HAVE_PET):
        if m_hPet[i] != INVALID_SERIAL_ID:
            pSobPet = CNtlSobPet( GetNtlSobManager().GetSobObject(m_hPet[i]) )
            if pSobPet == None:
                continue

            pSobPetAttr = CNtlSobPetAttr( pSobPet.GetSobAttr() )
            if pSobPetAttr.m_bySummonSourceType != DBO_OBJECT_SOURCE_SKILL:
                continue

            if pSobPetAttr.m_uiSourceTblId == uiTblIdx:
                return m_hPet[i]

    return INVALID_SERIAL_ID

#////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////


def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_charID = INVALID_SERIAL_ID
        m_pEquipInventory = None
        ZeroMemory(m_sAspsectState, len(m_sAspsectState))

        SetFlags(SLFLAG_ADD_UPDATE | SLFLAG_CAN_SKILLUSE | SLFLAG_CAN_REVIVAL | SLFLAG_OBJECT_COLLISION | SLFLAG_LUA_INTERLOCKING | SLFLAG_LUA_TRANSFORM_ENABLE | SLFLAG_TARGET_SELECT_GUI_UPDATE | SLFLAG_CAN_SWIMMING | SLFLAG_HURT_NOT_HEADING_CHANGE | SLFLAG_FALLING_ENABLE | SLFLAG_CAN_AUTO_FOLLOW_TARGET)
        SetActorFlags(SLFLAG_ACTOR_HAVE_LIFE | SLFLAG_ACTOR_HAVE_MOVEABLE | SLFLAG_ACTOR_HAVE_BATTLE | SLFLAG_ACTOR_HAVE_SOCIAL)

        m_sDogiData.guildId = INVALID_GUILDID
        m_sDogiData.byGuildColor = INVALID_BYTE
        m_sDogiData.byDojoColor = INVALID_BYTE

        m_mascotTblidx = INVALID_TBLIDX
        m_hMascot = INVALID_SERIAL_ID
        m_bMascotAppear = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def ServerChangeOut(self) -> None:
    if m_pEquipInventory:
        NTL_DELETE(m_pEquipInventory)
        m_pEquipInventory = None

    CNtlSobFeelingActor.ServerChangeOut()

def ServerChangeIn(self) -> None:
    m_pEquipInventory = NTL_NEW CNtlInventoryBase

    CNtlSobFeelingActor.ServerChangeIn()

def Create(self) -> "RwBool":
    NTL_FUNCTION("CNtlSobPlayer::Create")

    m_pEquipInventory = NTL_NEW CNtlInventoryBase

    # proxy 설정
    m_pSobProxy = NTL_NEW CNtlSobCharProxy
    m_pSobProxy.Create(NTL_SLPROXY_COMP_EQUIP_ITEM)
    m_pSobProxy.SetSobObj(self)

    # behavior data
    m_pBeData = NTL_NEW CNtlBeCharData

    if not CNtlSobFeelingActor.Create():
        NTL_RETURN(False)

    # class name 설정.
    SetClassName(SLCLASS_NAME_PLAYER)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlSobPlayer::Destroy")

    if m_pEquipInventory:
        NTL_DELETE(m_pEquipInventory)
        m_pEquipInventory = None

    # behavior data
    NTL_DELETE( m_pBeData )

    # actor destroy
    CNtlSobFeelingActor.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> None:
    CNtlSobFeelingActor.Update(fElapsed)

    UpdateMascot()

def SetGuildName(self, pwcGuildName) -> None:
    memset(m_awszGuildName, 0, len(m_awszGuildName))

    if pwcGuildName:
        memcpy(m_awszGuildName, pwcGuildName, len(WCHAR)*NTL_MAX_SIZE_GUILD_NAME)

def CreateFSM(self) -> "CNtlFSMLayer":
    pFSMLayer = NTL_NEW CNtlFSMCharActLayer
    pFSMLayer.SetActor(self)
    pFSMLayer.Create(SLCONTROLLER_PLAYER_SYNC)
    return pFSMLayer

def HandleEvents(self, pMsg) -> None:
    NTL_FUNCTION("CNtlSobPlayer::HandleEvents")

    if pMsg.Id == g_EventSobCreate:
        pSobPlayerCreate = pMsg.pData

        # character ID
        m_charID = pSobPlayerCreate.pPcBrief.charId

        # Guild name
        SetGuildName(pSobPlayerCreate.pPcBrief.wszGuildName)

        # Guild dogi
        m_sDogiData = pSobPlayerCreate.pPcBrief.sDogi

        # equip inventory setting
        m_pEquipInventory.HandleEvents(pMsg)

        # game attribute data setting.
        GetSobAttr().HandleEvents(pMsg)

        # proxy setting
        GetSobProxy().HandleEvents(pMsg)

        # 좌표와 방향 세팅.
        RwV3d vLoc, vDir
        RwV3dAssignMacro(vLoc, pSobPlayerCreate.vLoc)
        RwV3dAssignMacro(vDir, pSobPlayerCreate.vDir)

        SetPosition(vLoc)
        SetDirection(vDir)

        # character title
        SetCharTitle(pSobPlayerCreate.pPcBrief.bInvisibleTitle, pSobPlayerCreate.pPcBrief.charTitle)

        # mascot that was summoned before we saw this player
        SetMascotTblidx(pSobPlayerCreate.pPcBrief.mascotTblidx, False)
    elif pMsg.Id == g_EventSobConvertClass or pMsg.Id == g_EventSobChangeAdult:
        GetSobAttr().HandleEvents(pMsg)
        GetSobProxy().HandleEvents(pMsg)
        NTL_RETURNVOID()
    elif pMsg.Id == g_EventSobEquipChange:
        GetSobAttr().HandleEvents(pMsg)
    elif pMsg.Id == g_EventChangeGuildName:
        pEvent = SNtlEventChangleGuildName( pMsg.pData )

        if m_hSerialID == pEvent.hSerialId:
            SetGuildName(pEvent.pwcGuildName)
            Logic_SetHeadNameColor(self)
    elif pMsg.Id == g_EventChangeCharName:
        pEvent = SNtlEventChangeCharName(pMsg.pData)
        if pEvent.charid == GetCharID():
            GetSobAttr().HandleEvents(pMsg)

            # update name
            Logic_SetHeadNameColor(self)
    elif pMsg.Id == g_EventCharTitleSelectNfy:
        pEvent = SDboEventCharTitleSelectNfy(pMsg.pData)

        if m_hSerialID != pEvent.hSerialId:
            return

        pSobPlayerAttr = CNtlSobPlayerAttr(GetSobAttr())

        SetCharTitle(pSobPlayerAttr.GetInvisibleTitleNameFlag(), pEvent.uiTitle)

        # update name
        Logic_SetHeadNameColor(self)

        return

    #feeling actor로 Event도 보내준다.
    CNtlSobFeelingActor.HandleEvents(pMsg)

    NTL_RETURNVOID()


def SetCharTitle(self, bInvisibleTitle, titleIdx) -> None:
    pSobPlayerAttr = CNtlSobPlayerAttr(GetSobAttr())

    pSobPlayerAttr.SetTitleName(None)
    pSobPlayerAttr.SetInvisibleTitleNameFlag(bInvisibleTitle)

    if titleIdx > 0 and titleIdx != INVALID_INDEX:
        pCharTitleTbldat = API_GetTableContainer().GetCharTitleTable().FindData(titleIdx)
        if pCharTitleTbldat:
            pTextTable = API_GetTableContainer().GetTextAllTable().GetCharTitleTbl()
            pTextTblData = sTEXT_TBLDAT(pTextTable.FindData(pCharTitleTbldat.tblNameIndex))

            if pTextTblData and pTextTblData.wstrText.size() > 0:
                pSobPlayerAttr.SetTitleName(pTextTblData.wstrText.c_str())

            if wcslen(pCharTitleTbldat.wszEffectName) == 0 or wcslen(pCharTitleTbldat.wszBoneName) == 0:
                CNtlSLEventGenerator.SobEventTitleEffect(GetSerialID(), False, None, None)  # delete old title (if there is one)
                return

            if bInvisibleTitle == False:  # check if not invisible
                # create title effect
                pchBone = Ntl_WC2MB(pCharTitleTbldat.wszBoneName)
                pchEffect = Ntl_WC2MB(pCharTitleTbldat.wszEffectName)

                CNtlSLEventGenerator.SobEventTitleEffect(GetSerialID(), True, pchBone, pchEffect)

                # free memory
                Ntl_CleanUpHeapString(pchBone)
                Ntl_CleanUpHeapString(pchEffect)
        else:
            DBO_WARNING_MESSAGE("chartitle: " << titleIdx << " could not be found")
    else:
        CNtlSLEventGenerator.SobEventTitleEffect(GetSerialID(), False, None, None)  # delete title

def SetMascotTblidx(self, mascotTblidx, bAppear) -> None:
    if m_mascotTblidx == mascotTblidx:
        return

    m_mascotTblidx = mascotTblidx
    m_bMascotAppear = bAppear

    # the current mascot no longer matches our handle and removes itself
    m_hMascot = INVALID_SERIAL_ID

def PlayMascotAction(self, uiAnimKey) -> None:
    pMascot = CNtlSobMascot(GetNtlSobManager().GetSobObject(m_hMascot))
    if pMascot:
        pMascot.PlayAction(uiAnimKey)

def UpdateMascot(self) -> None:
    if m_mascotTblidx == INVALID_TBLIDX:
        return

    # also recreates the mascot after the sob manager dropped every object (world change)
    if m_hMascot != INVALID_SERIAL_ID and GetNtlSobManager().GetSobObject(m_hMascot):
        return

    pMascot = CNtlSobMascot(GetNtlSobManager().CreateObject(SLCLASS_MASCOT))
    m_hMascot = pMascot.GetSerialID()
    pMascot.SetOwner(GetSerialID())

    if not pMascot.Create() or not pMascot.SetMascotTblidx(m_mascotTblidx):
        # unknown mascot, do not retry every frame
        pMascot.Finish()
        m_mascotTblidx = INVALID_TBLIDX
        m_hMascot = INVALID_SERIAL_ID
        return

    pMascot.Spawn(m_bMascotAppear)
    m_bMascotAppear = False

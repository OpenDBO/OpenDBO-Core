# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboVirtualServer.py

Python module, lovingly hand-ported from `DboClient/Client/Main/DboVirtualServer.cpp` (1761 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DboVirtualServer import *  # noqa: F403 (it is fine)

# shared
from NtlClientNet import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)
from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlPacketUA import *  # noqa: F403 (it is fine)
from NtlPacketUC import *  # noqa: F403 (it is fine)
from NtlPacketUG import *  # noqa: F403 (it is fine)
from NtlPacketUT import *  # noqa: F403 (it is fine)
from NtlPacketAU import *  # noqa: F403 (it is fine)
from NtlPacketCU import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from PCTable import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from NtlBattle import *  # noqa: F403 (it is fine)
from HTBSetTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)


# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)


# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlEventQueue import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobPet import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlInventory import *  # noqa: F403 (it is fine)
from NtlSobSkill import *  # noqa: F403 (it is fine)
from NtlSobSkillAttr import *  # noqa: F403 (it is fine)
from NtlSLLuaGlue import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlBehaviorProj import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)


# dbo
from DboEvent import *  # noqa: F403 (it is fine)

# #ifndef NET_SERVER_SYNC  (preprocessor? i barely know her)

VIRTUAL_MAX_LP = 1000
VIRTUAL_MAX_EP = 1000
VIRTUAL_MAX_RP = 1000

VIRTUAL_CURR_LP = 1000
VIRTUAL_CURR_EP = 1000
VIRTUAL_CURR_RP = 1000

VIRTUAL_DAMAGE = 20

VIRTUAL_PHISHIC_DEFENCE = 10
VIRTUAL_PHISHIC_OFFENCE = 10

VIRTUAL_ENERGY_DEFENCE = 10
VIRTUAL_ENERGY_OFFENCE = 10

VIRTUAL_ATTACK_RATE = 50
VIRTUAL_DODGE_RATE = 50
VIRTUAL_BLOCK_RATE = 50
VIRTUAL_CRITIAL_RATE = 50

# #define VIRTUAL_AVATAR_POSX			4863.0f  // thread load test
# #define VIRTUAL_AVATAR_POSZ			4339.0f  // thread load test

VIRTUAL_AVATAR_POSX = 4583.0
VIRTUAL_AVATAR_POSZ = 4070.0

# #define VIRTUAL_AVATAR_POSX			5473.0f  // 물
# #define VIRTUAL_AVATAR_POSZ			4902.0f

# #define VIRTUAL_AVATAR_POSX			5999.0f  // 카린탑 마을
# #define VIRTUAL_AVATAR_POSZ			253.0f


VIRTUAL_AVATAR_LEVEL = 1
VIRTUAL_AVATAR_SPEED = 8.0
VIRTUAL_AVATAR_LEVEL = 1
VIRTUAL_AVATAR_CURR_EXP = 50

VIRTUAL_SKILL_TYPE_NONE = 0
VIRTUAL_SKILL_TYPE_CASTING = 1
VIRTUAL_SKILL_TYPE_ACTION = 2



def __init__(self):
    m_uiSerialId = 1

    m_uiAvatarSerialId = INVALID_SERIAL_ID
    m_byLevel = 1
    m_bySelCharId = 0

    #	m_uiMobSerial[VIRTUAL_MONSTER_SPAWN_NUM];
    #	m_uiMobMoveCurrTime;

    m_bSitDown = False
    m_uiCurrTime = 0
    m_uiAttackerSerialId = INVALID_SERIAL_ID
    m_uiDefenderSerialId = INVALID_SERIAL_ID
    m_iCurrentHp = VIRTUAL_MAX_LP
    m_uiTargetSerialId = INVALID_SERIAL_ID

    m_bySkillActiveType = VIRTUAL_SKILL_TYPE_NONE
    m_uiSkillTblId = 0

def __del__(self):
    it: "ListPacket.iterator" = None
    for it in range(m_listPacket.begin(), m_listPacket.end()):
        pData = (*it)
        NTL_ARRAY_DELETE(pData)
    m_listPacket.clear()

    the: "ListPcData.iterator" = None
    for the in range(m_listPcData.begin(), m_listPcData.end()):
        pPcData = (*the)
        NTL_DELETE(pPcData)
    m_listPcData.clear()

def AcquireSerialId(self) -> "RwUInt32":
    if m_uiSerialId += 1:
        if m_uiSerialId == INVALID_SERIAL_ID:
            m_uiSerialId = 0

    return m_uiSerialId


def AddPcData(self, byCharId, pName, byRace, byClass, byGender, byFace, byHair, byHairColor, bySkinColor, byBlood) -> None:
    pPcData = NTL_NEW SVirtualPcData
    memset(pPcData, 0, len(SVirtualPcData))

    pPcData.byCharId = byCharId
    wcscpy_s(pPcData.wchName, NTL_MAX_SIZE_CHAR_NAME, pName)
    pPcData.byRace = byRace
    pPcData.byClass = byClass
    pPcData.byGender = byGender
    pPcData.byFace = byFace
    pPcData.byHair = byHair
    pPcData.byHairColor = byHairColor
    pPcData.bySkinColor = bySkinColor
    pPcData.byBlood = byBlood

    m_listPcData.push_back(pPcData)

def RemovePcData(self, byCharId) -> None:
    it: "ListPcData.iterator" = None
    for it in range(m_listPcData.begin(), m_listPcData.end()):
        pPcData = (*it)
        if pPcData.byCharId == byCharId:
            NTL_DELETE(pPcData)
            m_listPcData.erase(it)
            return

def FindPcData(self, byCharId) -> "SVirtualPcData":
    it: "ListPcData.iterator" = None
    for it in range(m_listPcData.begin(), m_listPcData.end()):
        pPcData = (*it)
        if pPcData.byCharId == byCharId:
            return pPcData

    return None

def AddAttackBegin(self, uiSerialId) -> None:
    pBattleData = NTL_NEW SVirtualBattleData

    pBattleData.uiSerialId = uiSerialId
    pBattleData.uiTargetSerialId = INVALID_SERIAL_ID
    pBattleData.bAttackMode = True
    pBattleData.dwCurrTime = timeGetTime()

    m_listAttackBegin.push_back(pBattleData)

def RemoveAttackBegin(self, uiSerialId) -> None:
    pBattleData: "SVirtualBattleData" = None
    it: "ListAttackBegin.iterator" = None

    for it in range(m_listAttackBegin.begin(), m_listAttackBegin.end()):
        pBattleData = (*it)
        if pBattleData.uiSerialId == uiSerialId:
            NTL_DELETE(pBattleData)
            m_listAttackBegin.erase(it)
            return


def RecvCharTargetSelect(self, pPacket) -> None:
    pCharTargetSelect = pPacket
    m_uiTargetSerialId = pCharTargetSelect.hTarget


def RecvCharAttackBegin(self, pPacket) -> None:
    pAttackBegin = pPacket
    if pAttackBegin.byType == 0:
        hSerialId = GetNtlSLGlobal().GetSobAvatar().GetSerialID()
        AddAttackBegin(hSerialId)
    elif pAttackBegin.byType == 1:
        pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
        pPetBuffer = pSobAvatar.GetPetBuffer()
        AddAttackBegin(pPetBuffer.GetSerialId(0))

def RecvCharAttackEnd(self, pPacket) -> None:
    pAttackEnd = pPacket
    if pAttackEnd.byType == 0:
        hSerialId = GetNtlSLGlobal().GetSobAvatar().GetSerialID()
        RemoveAttackBegin(hSerialId)
    elif pAttackEnd.byType == 1:
        pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
        pPetBuffer = pSobAvatar.GetPetBuffer()
        RemoveAttackBegin(pPetBuffer.GetSerialId(0))

def RecvServerCommand(self, pPacket) -> None:
    pServerCmd = pPacket

    chBuffer = [None] * 1024  # was char[1024]
    .WideCharToMultiByte(GetACP(), 0, pServerCmd.awchCommand, -1, chBuffer, 1024, None, None)

    CNtlTokenizer lexer(chBuffer)

    if not lexer.IsSuccess():
        return

    class ECmdParseState(IntEnum):
        SERVER_CMD_NONE = auto()
        SERVER_CMD_KEY = auto()
        SERVER_CMD_END = auto()

    eState = SERVER_CMD_KEY
    iOldLine = 0
    iLine: "RwInt32" = None

    while 1:
        strToken = lexer.PeekNextToken(None, iLine)

        if strToken == "":
            break

        match eState:
            case SERVER_CMD_KEY:
                if strToken == "@setspeed":
                    lexer.PopToPeek()
                    strToken = lexer.PeekNextToken(None, iLine)
                    fSpeed = atof(strToken.c_str())
                    SendUpdateCharSpeed(fSpeed)
                    return
            elif strToken == "@addmob":
                lexer.PopToPeek()
                strToken = lexer.PeekNextToken(None, iLine)
                uiMobId = atoi(strToken.c_str())
                lexer.PopToPeek()
                strToken = lexer.PeekNextToken(None, iLine)
                fDist = atof(strToken.c_str())
                lexer.PopToPeek()

                SendMonsterCreate(uiMobId, fDist)

                return
            elif strToken == "@addmobg":
                lexer.PopToPeek()
                strToken = lexer.PeekNextToken(None, iLine)
                iNum = atoi(strToken.c_str())

                SendMonsterGroupCreate(iNum)

                return
            elif strToken == "@createitem":
                lexer.PopToPeek()
                strToken = lexer.PeekNextToken(None, iLine)
                uiTblId = atof(strToken.c_str())
                SendAddItem(uiTblId)
                return
            elif strToken == "@learnskill":
                lexer.PopToPeek()
                strToken = lexer.PeekNextToken(None, iLine)
                uiTblId = atof(strToken.c_str())
                SendCharLearnSkillRes(uiTblId)
                return
            elif strToken == "@learnhtb":
                lexer.PopToPeek()
                strToken = lexer.PeekNextToken(None, iLine)
                uiTblId = atof(strToken.c_str())
                SendCharLearnHTBRes(uiTblId)
                return
            elif strToken == "@refreshlp":
                m_iCurrentHp = VIRTUAL_MAX_LP
                return
            elif strToken == "@setscale":
                lexer.PopToPeek()
                strToken = lexer.PeekNextToken(None, iLine)
                fScale = atof(strToken.c_str())
                pSobObj = GetNtlSobManager().GetSobObject(m_uiTargetSerialId)
                if pSobObj:
                    pSobProxy = pSobObj.GetSobProxy()
                    pSobProxy.SetScale(fScale)

                return
            elif strToken == "@is":
                lexer.PopToPeek()
                strToken = lexer.PeekNextToken(None, iLine)
                CNtlBehaviorProjSteal.m_ffIncSpeed = atof(strToken.c_str())
            elif strToken == "@iw":
                lexer.PopToPeek()
                strToken = lexer.PeekNextToken(None, iLine)
                CNtlBehaviorProjSteal.m_fWaitCheckTime = atof(strToken.c_str())
            elif strToken == "@compilelua":
                SLLua_Setup()
                return

            break

        lexer.PopToPeek()

def SendLoginCreateUserRes(self, pPacket) -> None:
    pRecv = pPacket

    sPacket: "sAU_LOGIN_CREATEUSER_RES" = None
    memset(sPacket, 0, len(sAU_LOGIN_CREATEUSER_RES))

    sPacket.wOpCode = AU_LOGIN_CREATEUSER_RES
    sPacket.wResultCode = AUTH_SUCCESS
    memcpy(sPacket.awchUserId, pRecv.awchUserId, NTL_MAX_SIZE_USERID)

    SendEvent(len(sPacket), sPacket)

def SendLoginRes(self, pPacket) -> None:
    pRecv = pPacket

    sPacket: "sAU_LOGIN_RES" = None
    memset(sPacket, 0, len(sAU_LOGIN_RES))

    sPacket.wOpCode = AU_LOGIN_RES
    sPacket.wResultCode = AUTH_SUCCESS
    memcpy(sPacket.awchUserId, pRecv.awchUserId, NTL_MAX_SIZE_USERID)
    strcpy_s(sPacket.abyAuthKey, NTL_MAX_SIZE_AUTH_KEY, "Dbo")
    sPacket.accountId = 1
    sPacket.byServerInfoCount = 1

    strcpy_s(sPacket.aServerInfo[0].szCharacterServerIP, NTL_MAX_LENGTH_OF_IP, "10.0.0.132")
    sPacket.aServerInfo[0].wCharacterServerPortForClient = 0
    sPacket.aServerInfo[0].dwLoad = 0

    sPacket.lastServerFarmId = 0

    SendEvent(len(sPacket), sPacket)

def SendCharLoginRes(self, pPacket) -> None:
    pRecv = pPacket

    sPacket: "sCU_LOGIN_RES" = None
    memset(sPacket, 0, len(sCU_LOGIN_RES))

    sPacket.wOpCode = CU_LOGIN_RES
    sPacket.wResultCode = CHARACTER_SUCCESS

    SendEvent(len(sPacket), sPacket)

def SendServerListRes(self, pPacket) -> None:
    # farm info
    sPackeFarmInfo: "sCU_SERVER_FARM_INFO" = None
    sPackeFarmInfo.wOpCode = CU_SERVER_FARM_INFO
    sPackeFarmInfo.serverFarmInfo.serverFarmId = 0
    wcscpy_s(sPackeFarmInfo.serverFarmInfo.wszGameServerFarmName, NTL_MAX_SIZE_SERVER_FARM_NAME_UNICODE, L"바보서버")

    SendEvent(len(sPackeFarmInfo), sPackeFarmInfo)

    # server list res
    sPackeListRes: "sCU_CHARACTER_SERVERLIST_RES" = None
    sPackeListRes.wOpCode = CU_CHARACTER_SERVERLIST_RES
    sPackeListRes.wResultCode = CHARACTER_SUCCESS

    SendEvent(len(sPackeListRes), sPackeListRes)

def SendOneServerRes(self, pPacket) -> None:
    # farm info
    sPackeFarmInfo: "sCU_SERVER_FARM_INFO" = None
    sPackeFarmInfo.wOpCode = CU_SERVER_FARM_INFO
    sPackeFarmInfo.serverFarmInfo.serverFarmId = 0
    wcscpy_s(sPackeFarmInfo.serverFarmInfo.wszGameServerFarmName, NTL_MAX_SIZE_SERVER_FARM_NAME_UNICODE, L"바보서버")

    SendEvent(len(sPackeFarmInfo), sPackeFarmInfo)

    # server list res
    sPackeOneRes: "sCU_CHARACTER_SERVERLIST_ONE_RES" = None
    sPackeOneRes.wOpCode = CU_CHARACTER_SERVERLIST_ONE_RES
    sPackeOneRes.wResultCode = CHARACTER_SUCCESS

    SendEvent(len(sPackeOneRes), sPackeOneRes)

    # channel 정보.
    sPacketChannel: "sCU_SERVER_CHANNEL_INFO" = None
    sPackeOneRes.wOpCode = CU_SERVER_CHANNEL_INFO
    sPacketChannel.byCount = 1
    sPacketChannel.serverChannelInfo[0].serverFarmId = 0
    sPacketChannel.serverChannelInfo[0].byServerChannelIndex = 0

    SendEvent(len(sPacketChannel), sPacketChannel)

def SendCharLoadRes(self, pPacket) -> None:
    pRecv = pPacket

    # character info
    sPacketCharInfo: "sCU_CHARACTER_INFO" = None
    memset(sPacketCharInfo, 0, len(sCU_CHARACTER_INFO))

    sPacketCharInfo.wOpCode = CU_CHARACTER_INFO
    sPacketCharInfo.byCount = 0

    SendEvent(len(sPacketCharInfo), sPacketCharInfo)

    # character info
    sPacketLoadRes: "sCU_CHARACTER_LOAD_RES" = None
    memset(sPacketLoadRes, 0, len(sCU_CHARACTER_LOAD_RES))
    sPacketLoadRes.wOpCode = CU_CHARACTER_LOAD_RES

    SendEvent(len(sPacketLoadRes), sPacketLoadRes)

    #

def SendCharAddRes(self, pPacket) -> None:
    uiCharId = 0
    uiCharId += 1

    pRecv = pPacket

    AddPcData(uiCharId, pRecv.awchCharName, pRecv.byRace, pRecv.byClass, pRecv.byGender, pRecv.byFace, pRecv.byHair, pRecv.byHairColor, pRecv.bySkinColor, pRecv.byBlood)

    sPacket: "sCU_CHARACTER_ADD_RES" = None
    memset(sPacket, 0, len(sCU_CHARACTER_ADD_RES))

    sPacket.wOpCode = CU_CHARACTER_ADD_RES
    sPacket.wResultCode = CHARACTER_SUCCESS
    sPacket.sPcDataSummary.charId = uiCharId
    memcpy(sPacket.sPcDataSummary.awchName, pRecv.awchCharName, len(wchar_t)* NTL_MAX_SIZE_CHAR_NAME)
    sPacket.sPcDataSummary.byRace = pRecv.byRace
    sPacket.sPcDataSummary.byClass = pRecv.byClass
    sPacket.sPcDataSummary.byGender = pRecv.byGender
    sPacket.sPcDataSummary.byFace = pRecv.byFace
    sPacket.sPcDataSummary.byHair = pRecv.byHair
    sPacket.sPcDataSummary.byHairColor = pRecv.byHairColor
    sPacket.sPcDataSummary.bySkinColor = pRecv.bySkinColor
    sPacket.sPcDataSummary.byLevel = 1
    sPacket.sPcDataSummary.worldId = 1
    sPacket.sPcDataSummary.fPositionX = 0.0
    sPacket.sPcDataSummary.fPositionY = 0.0
    sPacket.sPcDataSummary.fPositionZ = 0.0
    sPacket.sPcDataSummary.dwMoney = 100
    sPacket.sPcDataSummary.dwMoneyBank = 100

    for i in range(0, EQUIP_SLOT_TYPE_COUNT):
        sPacket.sPcDataSummary.sItem[i].tblidx = INVALID_TBLIDX


    SendEvent(len(sPacket), sPacket)

def SendCharDelRes(self, pPacket) -> None:
    pRecv = pPacket

    RemovePcData(pRecv.charId)

    sPacket: "sCU_CHARACTER_DEL_RES" = None
    memset(sPacket, 0, len(sCU_CHARACTER_DEL_RES))

    sPacket.wOpCode = CU_CHARACTER_DEL_RES
    sPacket.wResultCode = CHARACTER_SUCCESS
    sPacket.charId = pRecv.charId

    SendEvent(len(sPacket), sPacket)

def SendCharSelectRes(self, pPacket) -> None:
    pRecv = pPacket

    m_bySelCharId = pRecv.charId

    sPacket: "sCU_CHARACTER_SELECT_RES" = None
    memset(sPacket, 0, len(sCU_CHARACTER_SELECT_RES))

    sPacket.wOpCode = CU_CHARACTER_SELECT_RES
    sPacket.wResultCode = CHARACTER_SUCCESS
    sPacket.charId = pRecv.charId
    strcpy_s(sPacket.abyAuthKey, NTL_MAX_SIZE_AUTH_KEY, "Dbo")
    strcpy_s(sPacket.szGameServerIP, len(sPacket.szGameServerIP), "10.0.0.132")
    sPacket.wGameServerPortForClient = 10000

    SendEvent(len(sPacket), sPacket)

def SendGameEnterRes(self, pPacket) -> None:
    pRecv = pPacket

    sPacket: "sGU_GAME_ENTER_RES" = None
    memset(sPacket, 0, len(sGU_GAME_ENTER_RES))

    sPacket.wOpCode = GU_GAME_ENTER_RES
    sPacket.wResultCode = GAME_SUCCESS

    SendEvent(len(sPacket), sPacket)

def SendAvatarCharInfo(self) -> None:
    m_uiAvatarSerialId = AcquireSerialId()

    sPacket: "sGU_AVATAR_CHAR_INFO" = None
    memset(sPacket, 0, len(sGU_AVATAR_CHAR_INFO))

    pPcData = FindPcData(m_bySelCharId)
    pPcTable = API_GetTableContainer().GetPcTable()
    pTblData = pPcTable.GetPcTbldat(pPcData.byRace, pPcData.byClass, pPcData.byGender)

    sPacket.wOpCode = GU_AVATAR_CHAR_INFO
    sPacket.handle = m_uiAvatarSerialId
    sPacket.sPcProfile.tblidx = pTblData.tblidx
    memcpy(sPacket.sPcProfile.awchName, pPcData.wchName, len(WCHAR)*NTL_MAX_SIZE_CHAR_NAME)
    sPacket.sPcProfile.sPcShape.byFace = pPcData.byFace
    sPacket.sPcProfile.sPcShape.byHair = pPcData.byHair
    sPacket.sPcProfile.sPcShape.byHairColor = pPcData.byHairColor
    sPacket.sPcProfile.sPcShape.bySkinColor = pPcData.bySkinColor

    sPacket.sPcProfile.avatarAttribute.byBaseStr = 1
    sPacket.sPcProfile.avatarAttribute.byLastStr = 1
    sPacket.sPcProfile.avatarAttribute.byBaseCon = 1
    sPacket.sPcProfile.avatarAttribute.byLastCon = 1
    sPacket.sPcProfile.avatarAttribute.byBaseFoc = 1
    sPacket.sPcProfile.avatarAttribute.byLastFoc = 1
    sPacket.sPcProfile.avatarAttribute.byBaseDex = 1
    sPacket.sPcProfile.avatarAttribute.byLastDex = 1
    sPacket.sPcProfile.avatarAttribute.byBaseSol = 1
    sPacket.sPcProfile.avatarAttribute.byLastSol = 1
    sPacket.sPcProfile.avatarAttribute.byBaseEng = 1
    sPacket.sPcProfile.avatarAttribute.byLastEng = 1

    sPacket.sPcProfile.wCurLP = VIRTUAL_CURR_LP
    sPacket.sPcProfile.avatarAttribute.wBaseMaxLP = VIRTUAL_MAX_LP
    sPacket.sPcProfile.avatarAttribute.wLastMaxLP = VIRTUAL_MAX_LP
    sPacket.sPcProfile.wCurEP = VIRTUAL_CURR_EP
    sPacket.sPcProfile.avatarAttribute.wBaseMaxEP = VIRTUAL_MAX_EP
    sPacket.sPcProfile.avatarAttribute.wLastMaxEP = VIRTUAL_MAX_EP
    sPacket.sPcProfile.wCurRP = VIRTUAL_CURR_RP
    sPacket.sPcProfile.avatarAttribute.wBaseMaxRP = VIRTUAL_MAX_RP
    sPacket.sPcProfile.avatarAttribute.wLastMaxRP = VIRTUAL_MAX_RP

    sPacket.sPcProfile.avatarAttribute.wBasePhysicalOffence = VIRTUAL_PHISHIC_OFFENCE
    sPacket.sPcProfile.avatarAttribute.wLastPhysicalOffence = VIRTUAL_PHISHIC_OFFENCE
    sPacket.sPcProfile.avatarAttribute.wBasePhysicalDefence = VIRTUAL_PHISHIC_DEFENCE
    sPacket.sPcProfile.avatarAttribute.wLastPhysicalDefence = VIRTUAL_PHISHIC_DEFENCE
    sPacket.sPcProfile.avatarAttribute.wBaseEnergyOffence = VIRTUAL_ENERGY_OFFENCE
    sPacket.sPcProfile.avatarAttribute.wLastEnergyOffence = VIRTUAL_ENERGY_OFFENCE
    sPacket.sPcProfile.avatarAttribute.wBaseEnergyDefence = VIRTUAL_ENERGY_DEFENCE
    sPacket.sPcProfile.avatarAttribute.wLastEnergyDefence = VIRTUAL_ENERGY_DEFENCE

    sPacket.sPcProfile.avatarAttribute.wBaseAttackRate = VIRTUAL_ATTACK_RATE
    sPacket.sPcProfile.avatarAttribute.wLastAttackRate = VIRTUAL_ATTACK_RATE
    sPacket.sPcProfile.avatarAttribute.wBaseDodgeRate = VIRTUAL_DODGE_RATE
    sPacket.sPcProfile.avatarAttribute.wLastDodgeRate = VIRTUAL_DODGE_RATE
    sPacket.sPcProfile.avatarAttribute.wBaseBlockRate = VIRTUAL_BLOCK_RATE
    sPacket.sPcProfile.avatarAttribute.wLastBlockRate = VIRTUAL_BLOCK_RATE
    sPacket.sPcProfile.avatarAttribute.wLastPhysicalCriticalRate = VIRTUAL_CRITIAL_RATE
    sPacket.sPcProfile.avatarAttribute.wLastEnergyCriticalRate = VIRTUAL_CRITIAL_RATE

    sPacket.sPcProfile.avatarAttribute.fLastRunSpeed = VIRTUAL_AVATAR_SPEED
    sPacket.sPcProfile.byLevel = VIRTUAL_AVATAR_LEVEL
    sPacket.sPcProfile.dwCurExp = VIRTUAL_AVATAR_CURR_EXP

    sPacket.sCharState.sCharStateBase.vCurLoc.x = VIRTUAL_AVATAR_POSX
    sPacket.sCharState.sCharStateBase.vCurLoc.y = 0.0
    sPacket.sCharState.sCharStateBase.vCurLoc.z = VIRTUAL_AVATAR_POSZ

    sPacket.sCharState.sCharStateBase.vCurDir.x = 0.0
    sPacket.sCharState.sCharStateBase.vCurDir.y = 0.0
    sPacket.sCharState.sCharStateBase.vCurDir.z = 1.0

    sPacket.wCharStateSize = len(sCHARSTATE_BASE)

    SendEvent(len(sPacket), sPacket)

def SendAvatarItemInfo(self) -> None:
    sPacket: "sGU_AVATAR_ITEM_INFO" = None
    memset(sPacket, 0, len(sGU_AVATAR_ITEM_INFO))

    sPacket.wOpCode = GU_AVATAR_ITEM_INFO
    sPacket.byItemCount = 0

    sPacket.aItemProfile[0].handle = AcquireSerialId()
    sPacket.aItemProfile[0].tblidx = 9901
    sPacket.aItemProfile[0].byPlace = CONTAINER_TYPE_BAGSLOT
    sPacket.aItemProfile[0].byPos = 0
    sPacket.aItemProfile[0].byStackcount = 0
    sPacket.aItemProfile[0].byRank = 1
    sPacket.aItemProfile[0].byCurDur = 10

    sPacket.aItemProfile[1].handle = AcquireSerialId()
    sPacket.aItemProfile[1].tblidx = 3001
    sPacket.aItemProfile[1].byPlace = CONTAINER_TYPE_BAG1
    sPacket.aItemProfile[1].byPos = 0
    sPacket.aItemProfile[1].byStackcount = 0
    sPacket.aItemProfile[1].byRank = 1
    sPacket.aItemProfile[1].byCurDur = 10

    sPacket.aItemProfile[2].handle = AcquireSerialId()
    sPacket.aItemProfile[2].tblidx = 8001
    sPacket.aItemProfile[2].byPlace = CONTAINER_TYPE_BAG1
    sPacket.aItemProfile[2].byPos = 1
    sPacket.aItemProfile[2].byStackcount = 20
    sPacket.aItemProfile[2].byRank = 1
    sPacket.aItemProfile[2].byCurDur = 10

    sPacket.aItemProfile[3].handle = AcquireSerialId()
    sPacket.aItemProfile[3].tblidx = 9901
    sPacket.aItemProfile[3].byPlace = CONTAINER_TYPE_BAG1
    sPacket.aItemProfile[3].byPos = 2
    sPacket.aItemProfile[3].byStackcount = 0
    sPacket.aItemProfile[3].byRank = 1
    sPacket.aItemProfile[3].byCurDur = 10

    iDataLen = len(sNTLPACKETHEADER)
    iDataLen += len(BYTE)
    iDataLen += len(sITEM_PROFILE)*sPacket.byItemCount

    SendEvent(iDataLen, sPacket)

def SendAvatarSkillInfo(self) -> None:
    sPacket: "sGU_AVATAR_SKILL_INFO" = None
    memset(sPacket, 0, len(sGU_AVATAR_SKILL_INFO))


    sPacket.wOpCode = GU_AVATAR_SKILL_INFO
    sPacket.bySkillCount = 3

    sPacket.aSkillInfo[0].tblidx = 1
    sPacket.aSkillInfo[0].bySlotId = 0
    sPacket.aSkillInfo[0].nExp = 0
    sPacket.aSkillInfo[0].dwTimeRemaining = 0

    sPacket.aSkillInfo[1].tblidx = 2
    sPacket.aSkillInfo[1].bySlotId = 1
    sPacket.aSkillInfo[1].nExp = 0
    sPacket.aSkillInfo[1].dwTimeRemaining = 0

    sPacket.aSkillInfo[2].tblidx = 3
    sPacket.aSkillInfo[2].bySlotId = 2
    sPacket.aSkillInfo[2].nExp = 0
    sPacket.aSkillInfo[2].dwTimeRemaining = 0

    sPacket.aSkillInfo[3].tblidx = 10
    sPacket.aSkillInfo[3].bySlotId = 3
    sPacket.aSkillInfo[3].nExp = 0
    sPacket.aSkillInfo[3].dwTimeRemaining = 0

    sPacket.aSkillInfo[4].tblidx = 20
    sPacket.aSkillInfo[4].bySlotId = 4
    sPacket.aSkillInfo[4].nExp = 0
    sPacket.aSkillInfo[4].dwTimeRemaining = 0

    sPacket.aSkillInfo[5].tblidx = 30
    sPacket.aSkillInfo[5].bySlotId = 5
    sPacket.aSkillInfo[5].nExp = 0
    sPacket.aSkillInfo[5].dwTimeRemaining = 0

    iDataLen = len(sNTLPACKETHEADER)
    iDataLen += len(BYTE)
    iDataLen += len(sITEM_PROFILE)*sPacket.bySkillCount

    SendEvent(iDataLen, sPacket)

def SendAvatarInfoEnd(self) -> None:
    sPacket: "sGU_AVATAR_INFO_END" = None
    memset(sPacket, 0, len(sGU_AVATAR_INFO_END))

    sPacket.wOpCode = GU_AVATAR_INFO_END

    SendEvent(len(sPacket), sPacket)

def SendAvatarWorldInfo(self) -> None:
    sPacket: "sGU_AVATAR_WORLD_INFO" = None
    memset(sPacket, 0, len(sGU_AVATAR_WORLD_INFO))

    sPacket.wOpCode = GU_AVATAR_WORLD_INFO
    sPacket.worldInfo.tblidx = 1
    sPacket.worldInfo.worldID = 1
    sPacket.worldInfo.hTriggerObjectOffset = 100000

    sPacket.worldInfo.sRuleInfo.byRuleType = GAMERULE_NORMAL

    sPacket.vCurLoc.x = VIRTUAL_AVATAR_POSX + (rand()%5)
    sPacket.vCurLoc.y = 0.0
    sPacket.vCurLoc.z = VIRTUAL_AVATAR_POSZ + (rand()%5)

    sPacket.vCurDir.x = 0.0
    sPacket.vCurDir.y = 0.0
    sPacket.vCurDir.z = 1.0

    SendEvent(len(sPacket), sPacket)

def SendPlayerCreate(self) -> None:
    sPacket: "sGU_OBJECT_CREATE" = None

    memset(sPacket, 0, len(sGU_OBJECT_CREATE))

    sPacket.wOpCode = GU_OBJECT_CREATE
    sPacket.handle = AcquireSerialId()
    sPacket.sObjectInfo.objType = OBJTYPE_PC
    sPacket.sObjectInfo.pcBrief.byLevel = 1
    sPacket.sObjectInfo.pcBrief.tblidx = 1
    wcscpy_s(sPacket.sObjectInfo.pcBrief.awchName, NTL_MAX_SIZE_CHAR_NAME, L"하하하")
    sPacket.sObjectInfo.pcBrief.wCurLP = 100
    sPacket.sObjectInfo.pcBrief.wMaxLP = 100
    sPacket.sObjectInfo.pcBrief.fSpeed = 7.0
    sPacket.sObjectInfo.pcBrief.sPcShape.byFace = 1
    sPacket.sObjectInfo.pcBrief.sPcShape.byHair = 1
    sPacket.sObjectInfo.pcBrief.sPcShape.byHairColor = 1
    sPacket.sObjectInfo.pcBrief.sPcShape.bySkinColor = 1

    sPacket.sObjectInfo.pcState.sCharStateBase.vCurLoc.x = 4387.0 + (rand()%50)
    sPacket.sObjectInfo.pcState.sCharStateBase.vCurLoc.y = 0.0
    sPacket.sObjectInfo.pcState.sCharStateBase.vCurLoc.z = 4613.0 + (rand()%50)

    sPacket.sObjectInfo.pcState.sCharStateBase.vCurDir.x = 0.0
    sPacket.sObjectInfo.pcState.sCharStateBase.vCurDir.y = 0.0
    sPacket.sObjectInfo.pcState.sCharStateBase.vCurDir.z = 1.0

    SendEvent(len(sPacket), sPacket)

def SendMonsterCreate(self) -> None:
    sPacket: "sGU_OBJECT_CREATE" = None

    memset(sPacket, 0, len(sGU_OBJECT_CREATE))

    sPacket.wOpCode = GU_OBJECT_CREATE
    sPacket.handle = AcquireSerialId()
    sPacket.sObjectInfo.objType = OBJTYPE_MOB
    sPacket.sObjectInfo.mobBrief.tblidx = 4311111
    sPacket.sObjectInfo.mobBrief.wCurLP = VIRTUAL_MAX_LP
    sPacket.sObjectInfo.mobBrief.wMaxLP = VIRTUAL_MAX_LP
    sPacket.sObjectInfo.mobBrief.fLastWalkingSpeed = 3.0
    sPacket.sObjectInfo.mobBrief.fLastRunningSpeed = 7.0

    sPacket.sObjectInfo.mobState.sCharStateBase.byStateID = CHARSTATE_SPAWNING
    sPacket.sObjectInfo.mobState.sCharStateBase.bFightMode = False

    sPacket.sObjectInfo.mobState.sCharStateBase.vCurLoc.x = VIRTUAL_AVATAR_POSX + (rand()%5)
    sPacket.sObjectInfo.mobState.sCharStateBase.vCurLoc.y = 0.0
    sPacket.sObjectInfo.mobState.sCharStateBase.vCurLoc.z = VIRTUAL_AVATAR_POSZ + (rand()%5)

    sPacket.sObjectInfo.mobState.sCharStateBase.vCurDir.x = 0.0
    sPacket.sObjectInfo.mobState.sCharStateBase.vCurDir.y = 0.0
    sPacket.sObjectInfo.mobState.sCharStateBase.vCurDir.z = 1.0

    sPacket.sObjectInfo.mobState.sCharStateDetail.sCharStateDestMove.vDestLoc.x = sPacket.sObjectInfo.mobState.sCharStateBase.vCurLoc.x + 100
    sPacket.sObjectInfo.mobState.sCharStateDetail.sCharStateDestMove.vDestLoc.y = sPacket.sObjectInfo.mobState.sCharStateBase.vCurLoc.y
    sPacket.sObjectInfo.mobState.sCharStateDetail.sCharStateDestMove.vDestLoc.z = sPacket.sObjectInfo.mobState.sCharStateBase.vCurLoc.z

    SendEvent(len(sPacket), sPacket)

def SendMonsterGroupCreate(self, iNum) -> None:
    uiCurrTime = GetTickCount()

    RwV3d vLoc, vDir

    if iNum <= 0:
        return

    arrTblId = [1411101, 1511101, 2612110, 1711101, 1811101, 2131106, 2131115, 2611105, 3611115, 4031108]

    for i in range(0, iNum):
        sPacket: "sGU_OBJECT_CREATE" = None

        memset(sPacket, 0, len(sGU_OBJECT_CREATE))

        sPacket.wOpCode = GU_OBJECT_CREATE
        sPacket.handle = AcquireSerialId()
        sPacket.sObjectInfo.objType = OBJTYPE_MOB
        sPacket.sObjectInfo.mobBrief.tblidx = arrTblId[i%10]
        sPacket.sObjectInfo.mobBrief.wCurLP = VIRTUAL_MAX_LP
        sPacket.sObjectInfo.mobBrief.wMaxLP = VIRTUAL_MAX_LP
        sPacket.sObjectInfo.mobBrief.fLastWalkingSpeed = 3.0
        sPacket.sObjectInfo.mobBrief.fLastRunningSpeed = 7.0

        sPacket.sObjectInfo.mobState.sCharStateBase.byStateID = CHARSTATE_SPAWNING
        sPacket.sObjectInfo.mobState.sCharStateBase.bFightMode = False

        sPacket.sObjectInfo.mobState.sCharStateBase.vCurLoc.x = VIRTUAL_AVATAR_POSX + (rand()%5)
        sPacket.sObjectInfo.mobState.sCharStateBase.vCurLoc.y = 0.0
        sPacket.sObjectInfo.mobState.sCharStateBase.vCurLoc.z = VIRTUAL_AVATAR_POSZ + (rand()%5)

        sPacket.sObjectInfo.mobState.sCharStateBase.vCurDir.x = 0.0
        sPacket.sObjectInfo.mobState.sCharStateBase.vCurDir.y = 0.0
        sPacket.sObjectInfo.mobState.sCharStateBase.vCurDir.z = 1.0

        sPacket.sObjectInfo.mobState.sCharStateDetail.sCharStateDestMove.vDestLoc.x = sPacket.sObjectInfo.mobState.sCharStateBase.vCurLoc.x + 100
        sPacket.sObjectInfo.mobState.sCharStateDetail.sCharStateDestMove.vDestLoc.y = sPacket.sObjectInfo.mobState.sCharStateBase.vCurLoc.y
        sPacket.sObjectInfo.mobState.sCharStateDetail.sCharStateDestMove.vDestLoc.z = sPacket.sObjectInfo.mobState.sCharStateBase.vCurLoc.z

        # SendEvent(sizeof(sPacket), &sPacket);


        CNtlMath.MathRwV3dAssign(vLoc, sPacket.sObjectInfo.mobState.sCharStateBase.vCurLoc.x, sPacket.sObjectInfo.mobState.sCharStateBase.vCurLoc.y, sPacket.sObjectInfo.mobState.sCharStateBase.vCurLoc.z)
        CNtlMath.MathRwV3dAssign(vDir, sPacket.sObjectInfo.mobState.sCharStateBase.vCurDir.x, sPacket.sObjectInfo.mobState.sCharStateBase.vCurDir.y, sPacket.sObjectInfo.mobState.sCharStateBase.vCurDir.z)

        pMobBrief = &(sPacket.sObjectInfo.mobBrief)
        pCharState = &(sPacket.sObjectInfo.mobState)

        CNtlSLEventGenerator.SobMonsterCreate(SLCLASS_MONSTER, sPacket.handle, vLoc, vDir, pMobBrief, pCharState)

    uiDeltaTime = GetTickCount() - uiCurrTime
    NtlLogFilePrintArgs("character create time (%u) \n", uiDeltaTime)

def SendMonsterCreate(self, uiTblId, fDist) -> None:
    sPacket: "sGU_OBJECT_CREATE" = None

    memset(sPacket, 0, len(sGU_OBJECT_CREATE))

    sPacket.wOpCode = GU_OBJECT_CREATE
    sPacket.handle = AcquireSerialId()
    sPacket.sObjectInfo.objType = OBJTYPE_MOB
    sPacket.sObjectInfo.mobBrief.tblidx = uiTblId
    sPacket.sObjectInfo.mobBrief.wCurLP = VIRTUAL_MAX_LP
    sPacket.sObjectInfo.mobBrief.wMaxLP = VIRTUAL_MAX_LP
    sPacket.sObjectInfo.mobBrief.fLastWalkingSpeed = 3.0
    sPacket.sObjectInfo.mobBrief.fLastRunningSpeed = 7.0

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    vLoc = pSobAvatar.GetPosition()
    vDir = pSobAvatar.GetDirection()

    sPacket.sObjectInfo.mobState.sCharStateBase.byStateID = CHARSTATE_SPAWNING
    sPacket.sObjectInfo.mobState.sCharStateBase.bFightMode = False

    sPacket.sObjectInfo.mobState.sCharStateBase.vCurLoc.x = vLoc.x + vDir.x*fDist
    sPacket.sObjectInfo.mobState.sCharStateBase.vCurLoc.y = vLoc.y + vDir.y*fDist
    sPacket.sObjectInfo.mobState.sCharStateBase.vCurLoc.z = vLoc.z + vDir.z*fDist

    sPacket.sObjectInfo.mobState.sCharStateBase.vCurDir.x = 0.0
    sPacket.sObjectInfo.mobState.sCharStateBase.vCurDir.y = 0.0
    sPacket.sObjectInfo.mobState.sCharStateBase.vCurDir.z = 1.0

    if sPacket.sObjectInfo.mobState.sCharStateBase.byStateID == CHARSTATE_DESTMOVE:
        sPacket.sObjectInfo.mobState.sCharStateDetail.sCharStateDestMove.vDestLoc.x = sPacket.sObjectInfo.mobState.sCharStateBase.vCurLoc.x + 100
        sPacket.sObjectInfo.mobState.sCharStateDetail.sCharStateDestMove.vDestLoc.y = sPacket.sObjectInfo.mobState.sCharStateBase.vCurLoc.y
        sPacket.sObjectInfo.mobState.sCharStateDetail.sCharStateDestMove.vDestLoc.z = sPacket.sObjectInfo.mobState.sCharStateBase.vCurLoc.z

    SendEvent(len(sPacket), sPacket)

def SendEnterWorldComplete(self) -> None:
    sPacket: "sGU_ENTER_WORLD_COMPLETE" = None
    memset(sPacket, 0, len(sGU_ENTER_WORLD_COMPLETE))

    sPacket.wOpCode = GU_ENTER_WORLD_COMPLETE

    SendEvent(len(sPacket), sPacket)

def SendItemMoveRes(self, pPacket) -> None:
    pRecv = pPacket

    sPacket: "sGU_ITEM_MOVE_RES" = None
    memset(sPacket, 0, len(sGU_ITEM_MOVE_RES))

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    pInventory = pSobAvatar.GetInventory()

    hSrcItem = INVALID_SERIAL_ID
    hDestItem = INVALID_SERIAL_ID

    if pRecv.bySrcPlace == CONTAINER_TYPE_BAGSLOT:
        hSrcItem = pInventory.GetBagItem(pRecv.bySrcPos)
    elif pRecv.bySrcPlace == CONTAINER_TYPE_BAG1:
        hSerial = pInventory.GetBagItem(0)
        pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(hSerial) )
        hSrcItem = pSobItem.GetChildSerial(pRecv.bySrcPos)
    elif pRecv.bySrcPlace == CONTAINER_TYPE_BAG2:
        hSerial = pInventory.GetBagItem(1)
        pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(hSerial) )
        hSrcItem = pSobItem.GetChildSerial(pRecv.bySrcPos)
    elif pRecv.bySrcPlace == CONTAINER_TYPE_BAG3:
        hSerial = pInventory.GetBagItem(2)
        pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(hSerial) )
        hSrcItem = pSobItem.GetChildSerial(pRecv.bySrcPos)
    elif pRecv.bySrcPlace == CONTAINER_TYPE_BAG4:
        hSerial = pInventory.GetBagItem(3)
        pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(hSerial) )
        hSrcItem = pSobItem.GetChildSerial(pRecv.bySrcPos)
    elif pRecv.bySrcPlace == CONTAINER_TYPE_BAG5:
        hSerial = pInventory.GetBagItem(4)
        pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(hSerial) )
        hSrcItem = pSobItem.GetChildSerial(pRecv.bySrcPos)
    elif pRecv.bySrcPlace == CONTAINER_TYPE_EQUIP:
        hSrcItem = pInventory.GetEquipItem(pRecv.bySrcPos)
    elif pRecv.bySrcPlace == CONTAINER_TYPE_SCOUT:
        pass  # TODO(snake): port the rest of this

    if pRecv.byDestPlace == CONTAINER_TYPE_BAGSLOT:
        hDestItem = pInventory.GetBagItem(pRecv.byDestPos)
    elif pRecv.byDestPlace == CONTAINER_TYPE_BAG1:
        hSerial = pInventory.GetBagItem(0)
        pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(hSerial) )
        hDestItem = pSobItem.GetChildSerial(pRecv.byDestPos)
    elif pRecv.byDestPlace == CONTAINER_TYPE_BAG2:
        hSerial = pInventory.GetBagItem(1)
        pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(hSerial) )
        hDestItem = pSobItem.GetChildSerial(pRecv.byDestPos)
    elif pRecv.byDestPlace == CONTAINER_TYPE_BAG3:
        hSerial = pInventory.GetBagItem(2)
        pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(hSerial) )
        hDestItem = pSobItem.GetChildSerial(pRecv.byDestPos)
    elif pRecv.byDestPlace == CONTAINER_TYPE_BAG4:
        hSerial = pInventory.GetBagItem(3)
        pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(hSerial) )
        hDestItem = pSobItem.GetChildSerial(pRecv.byDestPos)
    elif pRecv.byDestPlace == CONTAINER_TYPE_BAG5:
        hSerial = pInventory.GetBagItem(4)
        pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(hSerial) )
        hDestItem = pSobItem.GetChildSerial(pRecv.byDestPos)
    elif pRecv.byDestPlace == CONTAINER_TYPE_EQUIP:
        hDestItem = pInventory.GetEquipItem(pRecv.byDestPos)
    elif pRecv.byDestPlace == CONTAINER_TYPE_SCOUT:
        pass  # TODO(snake): port the rest of this

    sPacket.wOpCode = GU_ITEM_MOVE_RES
    sPacket.wResultCode = GAME_SUCCESS
    sPacket.hSrcItem = hSrcItem
    sPacket.bySrcPlace = pRecv.bySrcPlace
    sPacket.bySrcPos = pRecv.bySrcPos
    sPacket.hDestItem = hDestItem
    sPacket.byDestPlace = pRecv.byDestPlace
    sPacket.byDestPos = pRecv.byDestPos

    SendEvent(len(sPacket), sPacket)


def SendCharUpdateFaintingState(self) -> None:
    pSobObj = GetNtlSobManager().GetSobObject(m_uiTargetSerialId)
    vLoc = pSobObj.GetPosition()
    vDir = pSobObj.GetDirection()

    sPacket: "sGU_UPDATE_CHAR_STATE" = None
    memset(sPacket, 0, len(sGU_UPDATE_CHAR_STATE))

    sPacket.wOpCode = GU_UPDATE_CHAR_STATE
    sPacket.handle = m_uiTargetSerialId
    sPacket.sCharState.sCharStateBase.byStateID = CHARSTATE_FAINTING
    sPacket.sCharState.sCharStateBase.vCurLoc.x = vLoc.x
    sPacket.sCharState.sCharStateBase.vCurLoc.y = vLoc.y
    sPacket.sCharState.sCharStateBase.vCurLoc.z = vLoc.z
    sPacket.sCharState.sCharStateBase.vCurDir.x = vDir.x
    sPacket.sCharState.sCharStateBase.vCurDir.y = vDir.y
    sPacket.sCharState.sCharStateBase.vCurDir.z = vDir.z

    SendEvent(len(sPacket), sPacket)


def SendCharUpdateHTBState(self) -> None:
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    vLoc = pSobAvatar.GetPosition()
    vDir = pSobAvatar.GetDirection()

    sPacket: "sGU_UPDATE_CHAR_STATE" = None
    memset(sPacket, 0, len(sGU_UPDATE_CHAR_STATE))

    sPacket.wOpCode = GU_UPDATE_CHAR_STATE
    sPacket.handle = pSobAvatar.GetSerialID()
    sPacket.sCharState.sCharStateBase.byStateID = CHARSTATE_HTB
    sPacket.sCharState.sCharStateBase.vCurLoc.x = vLoc.x
    sPacket.sCharState.sCharStateBase.vCurLoc.y = vLoc.y
    sPacket.sCharState.sCharStateBase.vCurLoc.z = vLoc.z
    sPacket.sCharState.sCharStateBase.vCurDir.x = vDir.x
    sPacket.sCharState.sCharStateBase.vCurDir.y = vDir.y
    sPacket.sCharState.sCharStateBase.vCurDir.z = vDir.z

    pHTBSetTbl = API_GetTableContainer().GetHTBSetTable()
    pHTBSetTblData = sHTB_SET_TBLDAT( pHTBSetTbl.FindData(m_uiSkillTblId) )

    sPacket.sCharState.sCharStateDetail.sCharStateHTB.hTarget = m_uiTargetSerialId
    sPacket.sCharState.sCharStateDetail.sCharStateHTB.byStepCount = pHTBSetTblData.bySetCount
    sPacket.sCharState.sCharStateDetail.sCharStateHTB.byCurStep = 0
    sPacket.sCharState.sCharStateDetail.sCharStateHTB.byResultCount = 0
    sPacket.sCharState.sCharStateDetail.sCharStateHTB.HTBId = pHTBSetTblData.tblidx

    byResultCount = 0
    for i in range(0, pHTBSetTblData.bySetCount):
        if pHTBSetTblData.aHTBAction[i].skillTblidx != INVALID_TBLIDX:
            sPacket.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[byResultCount].byStep = i
            sPacket.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[byResultCount].sSkillResult.byAttackResult = BATTLE_ATTACK_RESULT_HIT
            sPacket.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[byResultCount].sSkillResult.effectResult1.fResultValue = 100
            sPacket.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[byResultCount].sSkillResult.effectResult2.fResultValue = 100
            sPacket.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[byResultCount].sSkillResult.vShift.x = 0.0
            sPacket.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[byResultCount].sSkillResult.vShift.y = 0.0
            sPacket.sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[byResultCount].sSkillResult.vShift.z = 0.0

            sPacket.sCharState.sCharStateDetail.sCharStateHTB.byResultCount += 1
            byResultCount += 1

    SendEvent(len(sPacket), sPacket)

def SendCharUpdateHTBSendbagState(self) -> None:
    pSobObj = GetNtlSobManager().GetSobObject(m_uiTargetSerialId)
    vLoc = pSobObj.GetPosition()
    vDir = pSobObj.GetDirection()

    sPacket: "sGU_UPDATE_CHAR_STATE" = None
    memset(sPacket, 0, len(sGU_UPDATE_CHAR_STATE))

    sPacket.wOpCode = GU_UPDATE_CHAR_STATE
    sPacket.handle = pSobObj.GetSerialID()
    sPacket.sCharState.sCharStateBase.byStateID = CHARSTATE_SANDBAG
    sPacket.sCharState.sCharStateBase.vCurLoc.x = vLoc.x
    sPacket.sCharState.sCharStateBase.vCurLoc.y = vLoc.y
    sPacket.sCharState.sCharStateBase.vCurLoc.z = vLoc.z
    sPacket.sCharState.sCharStateBase.vCurDir.x = vDir.x
    sPacket.sCharState.sCharStateBase.vCurDir.y = vDir.y
    sPacket.sCharState.sCharStateBase.vCurDir.z = vDir.z

    SendEvent(len(sPacket), sPacket)


def SendCharToggleFighting(self, pPacket) -> None:
    pass  # TODO(snake): port the rest of this
    #sUG_CHAR_TOGG_FIGHTING *pFightingMode = (sUG_CHAR_TOGG_FIGHTING*)pPacket;

    #SVirtualBattleData *pBattleData;
    #ListAttackBegin::iterator it;
    #for(it = m_listAttackBegin.begin(); it != m_listAttackBegin.end(); it++)
    #{
    #	pBattleData = (*it);
    #	if(pBattleData->uiSerialId == pFightingMode->handle)
    #	{
    #		if(pFightingMode->bFightMode)
    #			pBattleData->bAttackMode = TRUE;
    #		else
    #			pBattleData->bAttackMode = FALSE;
    #	}
    #}

    #sGU_CHAR_FIGHTMODE sPacket;
    #memset(&sPacket, 0, sizeof(sGU_CHAR_FIGHTMODE));

    #sPacket.wOpCode = GU_CHAR_FIGHTMODE;
    #sPacket.handle = pFightingMode->handle;
    #if(pFightingMode->bFightMode)
    #	sPacket.bFightMode = true;
    #else
    #	sPacket.bFightMode = false;

    #SendEvent(sizeof(sPacket), &sPacket);

def SendCharActionAttack(self, uiSerialId) -> None:
    byChainAttack = 0
    bDamageApply = True

    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(uiSerialId) )
    pBeData = CNtlBeCharData( pActor.GetBehaviorData() )
    pCtrlStuff = pBeData.GetCtrlStuff()
    pTarSobObj = GetNtlSobManager().GetSobObject(pCtrlStuff.hTargetSerialId)
    if not pTarSobObj:
        return

    uiLp = Logic_GetLp(pTarSobObj)
    if uiLp <= 0:
        return

    if not pTarSobObj.CanHurted():
        return

    vAttLoc = pActor.GetPosition()
    vTarLoc = pTarSobObj.GetPosition()
    vAttDir: "RwV3d" = None
    RwV3dSubMacro(vAttDir, vTarLoc, vAttLoc)
    RwV3dNormalize(vAttDir, vAttDir)

    sPacket: "sGU_CHAR_ACTION_ATTACK" = None
    memset(sPacket, 0, len(sGU_CHAR_ACTION_ATTACK))

    sPacket.wOpCode = GU_CHAR_ACTION_ATTACK
    sPacket.hSubject = pActor.GetSerialID()
    sPacket.hTarget = pCtrlStuff.hTargetSerialId
    sPacket.bChainAttack = True

    if not (pActor.GetClassID() == SLCLASS_PLAYER or pActor.GetClassID() == SLCLASS_AVATAR):
        sPacket.bChainAttack = False

    if sPacket.bChainAttack:
        sPacket.byAttackSequence = byChainAttack%6+ NTL_BATTLE_CHAIN_ATTACK_START_PLAYER
    else:
        sPacket.byAttackSequence = rand()%2

    sPacket.wAttackResultValue = VIRTUAL_DAMAGE

    sPacket.vShift.x = vAttDir.x
    sPacket.vShift.y = vAttDir.y
    sPacket.vShift.z = vAttDir.z

    if sPacket.byAttackSequence == 6:
        if rand()%2:
            sPacket.byAttackResult = BATTLE_ATTACK_RESULT_KNOCKDOWN
        else:
            sPacket.byAttackResult = BATTLE_ATTACK_RESULT_SLIDING
    else:
        iRandValue = rand()%5
        if iRandValue <= 2:
            sPacket.byAttackResult = BATTLE_ATTACK_RESULT_HIT
        elif iRandValue == 3:
            bDamageApply = False
            sPacket.byAttackResult = BATTLE_ATTACK_RESULT_DODGE
        else:
            bDamageApply = False
            sPacket.byAttackResult = BATTLE_ATTACK_RESULT_BLOCK

    SendEvent(len(sPacket), sPacket)

    byChainAttack += 1

    # update LP
    if bDamageApply:
        m_iCurrentHp -= VIRTUAL_DAMAGE
        if m_iCurrentHp <= 0:
            m_iCurrentHp = 0

        SendCharUpdateLp(m_iCurrentHp)

    # fainting 검사.
    if m_iCurrentHp <= 0:
        SendCharUpdateFaintingState()


def SendCharSitDown(self) -> None:
    sPacket: "sGU_CHAR_SITDOWN" = None
    memset(sPacket, 0, len(sGU_CHAR_SITDOWN))

    sPacket.wOpCode = GU_CHAR_SITDOWN
    sPacket.handle = GetNtlSLGlobal().GetSobAvatar().GetSerialID()

    SendEvent(len(sPacket), sPacket)

def SendCharStandUp(self) -> None:
    sPacket: "sGU_CHAR_STANDUP" = None
    memset(sPacket, 0, len(sGU_CHAR_STANDUP))

    sPacket.wOpCode = GU_CHAR_STANDUP
    sPacket.handle = GetNtlSLGlobal().GetSobAvatar().GetSerialID()

    SendEvent(len(sPacket), sPacket)

def SendAddItem(self, uiTblId) -> None:
    sPacket: "sGU_ITEM_CREATE" = None
    memset(sPacket, 0, len(sGU_ITEM_CREATE))

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    pInventory = pSobAvatar.GetInventory()
    hItemSerial = pInventory.GetBagItem(0)
    pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(hItemSerial) )
    bySlotIdx = 0

    for i in range(0, pSobItem.GetChildNum()):
        if not pSobItem.IsValidChild(i):
            bySlotIdx = i
            break

    sPacket.wOpCode = GU_ITEM_CREATE
    sPacket.handle = AcquireSerialId()
    sPacket.sItemData.itemNo = uiTblId
    sPacket.sItemData.byPlace = CONTAINER_TYPE_BAG1
    sPacket.sItemData.byPosition = bySlotIdx
    sPacket.sItemData.byRank = 1
    sPacket.sItemData.byStackcount = 0
    sPacket.sItemData.byCurrentDurability = 100

    SendEvent(len(sPacket), sPacket)


def IsSkillCastingExist(self) -> "RwBool":
    pSkillTbl = API_GetTableContainer().GetSkillTable()
    pSkillTblData = sSKILL_TBLDAT( pSkillTbl.FindData(m_uiSkillTblId) )
    if pSkillTblData.byCasting_Time == 0:
        return False

    return True

def SendCharSkillRes(self, pPacket) -> None:
    # rect data 처리.
    pCharSkillReq = pPacket

    m_bySkillActiveType = VIRTUAL_SKILL_TYPE_CASTING
    m_uiTargetSerialId = pCharSkillReq.hTarget
    m_uiSkillTime = timeGetTime()

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()

    pSkillContainer = pSobAvatar.GetSkillContainer()
    pSkillTblData = pSkillContainer.GetSkillFromTable(pCharSkillReq.bySlotIndex)
    m_uiSkillTblId = pSkillTblData.tblidx
    m_uiSkillReqSerialId = pSobAvatar.GetSerialID()

    #
    # CNtlSobPet *pSobPet = reinterpret_cast<CNtlSobPet*>(pSobAvatar->m_pSobPet);
    # CNtlPetSkillContainer *pPetSkillContainer = pSobPet->GetSkillContainer();
    # sSKILL_TBLDAT *pSkillTblData = pPetSkillContainer->GetSkillFromTable(pCharSkillReq->bySlotIndex);
    # m_uiSkillReqSerialId = pSobPet->GetSerialID();
    # m_uiSkillTblId = pSkillTblData->tblidx;

    # send
    sPacket: "sGU_CHAR_SKILL_RES" = None
    memset(sPacket, 0, len(sGU_CHAR_SKILL_RES))

    sPacket.wOpCode = GU_CHAR_SKILL_RES
    sPacket.wResultCode = GAME_SUCCESS

    SendEvent(len(sPacket), sPacket)

def SendCharHTBSkillRes(self, pPacket) -> None:
    # rect data 처리.
    pCharHTBSkillReq = pPacket

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    pSkillContainer = pSobAvatar.GetSkillContainer()
    pHTBSetTblData = pSkillContainer.GetHTBSkillFromTable(pCharHTBSkillReq.bySkillSlot)

    m_uiTargetSerialId = pCharHTBSkillReq.hTarget
    m_uiSkillTblId = pHTBSetTblData.tblidx

    # send
    sPacket: "sGU_HTB_START_RES" = None
    memset(sPacket, 0, len(sGU_HTB_START_RES))

    sPacket.wOpCode = GU_HTB_START_RES
    sPacket.wResultCode = GAME_SUCCESS
    sPacket.bySkillSlot = pCharHTBSkillReq.bySkillSlot

    SendEvent(len(sPacket), sPacket)

def SendCharSkillCasting(self) -> None:
    sPacket: "sGU_CHAR_SKILL_USE" = None
    memset(sPacket, 0, len(sGU_CHAR_SKILL_USE))

    sPacket.wOpCode = GU_CHAR_SKILL_USE
    sPacket.handle = m_uiSkillReqSerialId
    sPacket.hTarget = m_uiTargetSerialId
    sPacket.skillId = m_uiSkillTblId

    SendEvent(len(sPacket), sPacket)

def SendCharSkillAction(self) -> None:
    sPacket: "sGU_CHAR_ACTION_SKILL" = None
    memset(sPacket, 0, len(sGU_CHAR_ACTION_SKILL))

    pSobObj = GetNtlSobManager().GetSobObject(m_uiSkillReqSerialId)
    pTarSobObj = GetNtlSobManager().GetSobObject(m_uiTargetSerialId)
    vAttLoc = pSobObj.GetPosition()
    vTarLoc = pTarSobObj.GetPosition()
    vAttDir: "RwV3d" = None
    RwV3dSubMacro(vAttDir, vTarLoc, vAttLoc)
    RwV3dNormalize(vAttDir, vAttDir)

    sPacket.wOpCode = GU_CHAR_ACTION_SKILL
    sPacket.handle = pSobObj.GetSerialID()
    sPacket.wResultCode = GAME_SUCCESS
    sPacket.hAppointedTarget = m_uiTargetSerialId
    sPacket.skillId = m_uiSkillTblId
    sPacket.bySkillResultCount = 1

    sPacket.aSkillResult[0].hTarget = m_uiTargetSerialId
    sPacket.aSkillResult[0].byAttackResult = BATTLE_ATTACK_RESULT_HIT
    sPacket.aSkillResult[0].effectResult1.fResultValue = 100
    sPacket.aSkillResult[0].effectResult2.fResultValue = 100
    sPacket.aSkillResult[0].vShift.x = vAttDir.x
    sPacket.aSkillResult[0].vShift.y = vAttDir.y
    sPacket.aSkillResult[0].vShift.z = vAttDir.z

    sPacket.aSkillResult[1].hTarget = m_uiTargetSerialId+1
    sPacket.aSkillResult[1].byAttackResult = BATTLE_ATTACK_RESULT_HIT
    sPacket.aSkillResult[1].effectResult1.fResultValue = 100
    sPacket.aSkillResult[1].effectResult2.fResultValue = 100
    sPacket.aSkillResult[1].vShift.x = vAttDir.x
    sPacket.aSkillResult[1].vShift.y = vAttDir.y
    sPacket.aSkillResult[1].vShift.z = vAttDir.z

    SendEvent(len(sPacket), sPacket)

def SendCharLearnSkillRes(self, uiTblId) -> None:
    sPacket: "sGU_SKILL_LEARN_RES" = None
    memset(sPacket, 0, len(sGU_SKILL_LEARN_RES))

    sPacket.wOpCode = GU_SKILL_LEARN_RES
    sPacket.wResultCode = GAME_SUCCESS

    pSobAvater = GetNtlSLGlobal().GetSobAvatar()
    pSkillContainer = pSobAvater.GetSkillContainer()
    iSkillCount = pSkillContainer.GetSkillCount()
    for i in range(0, iSkillCount):
        if not pSkillContainer.GetSkill(i):
            sPacket.bySlot = i
            break

    sPacket.skillId = uiTblId

    SendEvent(len(sPacket), sPacket)

def SendCharLearnHTBRes(self, uiTblId) -> None:
    sPacket: "sGU_HTB_LEARN_RES" = None
    memset(sPacket, 0, len(sGU_HTB_LEARN_RES))

    sPacket.wOpCode = GU_HTB_LEARN_RES
    sPacket.wResultCode = GAME_SUCCESS
    sPacket.skillId = uiTblId

    SendEvent(len(sPacket), sPacket)

def SendCharUpdateLp(self, wLp) -> None:
    sPacket: "sGU_UPDATE_CHAR_LP" = None
    memset(sPacket, 0, len(sGU_UPDATE_CHAR_LP))

    sPacket.wOpCode = GU_UPDATE_CHAR_LP
    sPacket.handle = m_uiTargetSerialId
    sPacket.wCurLP = wLp
    sPacket.wMaxLP = VIRTUAL_MAX_LP

    SendEvent(len(sPacket), sPacket)

def SendUpdateCharSpeed(self, fSpeed) -> None:
    sPacket: "sGU_UPDATE_CHAR_SPEED" = None
    memset(sPacket, 0, len(sGU_UPDATE_CHAR_SPEED))

    sPacket.wOpCode = GU_UPDATE_CHAR_SPEED
    sPacket.handle = m_uiAvatarSerialId
    sPacket.fLastWalkingSpeed = fSpeed
    sPacket.fLastRunningSpeed = fSpeed

    SendEvent(len(sPacket), sPacket)

def SendCharTestBuffRegistered(self) -> None:
    sPacket: "sGU_BUFF_REGISTERED" = None

    memset(sPacket, 0, len(sGU_BUFF_REGISTERED))

    sPacket.wOpCode = GU_BUFF_REGISTERED
    sPacket.hHandle = m_uiAvatarSerialId
    sPacket.tblidx = 1
    sPacket.dwTimeRemaining = 100

    SendEvent(len(sPacket), sPacket)

def SendEvent(self, iDataLen, pData) -> None:
    NTL_ASSERT(iDataLen < MAX_VIRTUAL_SERVER_PACKET_SIZE, "Virtual server packet buffer not enough")

    msg: "RWS.CMsg" = None
    msg.Id = g_EventVirtualServerPacket

    data: "SDboEventVirtualServerPacket" = None
    data.iDataLen = iDataLen
    memcpy(data.chPacket, pData, iDataLen)

    PostMsg(msg, void(data), len(SDboEventVirtualServerPacket))

def GetInstance(self) -> "CDboVirtualServer":
    virtualserver: "CDboVirtualServer" = None
    return &virtualserver


def Update(self, fElapsed) -> None:
    # packet을 pop한다.
    PopPacket()

    # 공격 처리
    pBattleData: "SVirtualBattleData" = None
    it: "ListAttackBegin.iterator" = None
    for it in range(m_listAttackBegin.begin(), m_listAttackBegin.end()):
        pBattleData = (*it)
        if timeGetTime() - pBattleData.dwCurrTime >= VIRTUAL_MONSTER_ATTACK_UPDATE_TICK:
            SendCharActionAttack(pBattleData.uiSerialId)
            pBattleData.dwCurrTime = timeGetTime()

    # 이동 처리
    if timeGetTime() - m_uiMobMoveCurrTime >= VIRTUAL_MONSTER_MOVE_UPDATE_TICK:
        #		SendMobMove();
        m_uiMobMoveCurrTime = timeGetTime()

    # skill 처리.
    if m_bySkillActiveType == VIRTUAL_SKILL_TYPE_CASTING:
        pSkillTbl = API_GetTableContainer().GetSkillTable()
        pSkillTblData = sSKILL_TBLDAT( pSkillTbl.FindData(m_uiSkillTblId) )

        if timeGetTime() - m_uiSkillTime >= (pSkillTblData.byCasting_Time*1000):
            SendCharSkillAction()
            m_bySkillActiveType = VIRTUAL_SKILL_TYPE_NONE

def PacketProc(self, pPacket) -> None:
    pHeader = pPacket
    wOpCode = pHeader.wOpCode

    match wOpCode:
        case UA_LOGIN_CREATEUSER_REQ:
            SendLoginCreateUserRes(pPacket)
        break
        case UA_LOGIN_REQ:
            SendLoginRes(pPacket)
        break
        case UC_LOGIN_REQ:
            SendCharLoginRes(pPacket)
        break
        case UC_CHARACTER_SERVERLIST_REQ:
            SendServerListRes(pPacket)
        break
        case UC_CHARACTER_SERVERLIST_ONE_REQ:
            SendOneServerRes(pPacket)
        break
        case UC_CHARACTER_LOAD_REQ:
            SendCharLoadRes(pPacket)
        break
        case UC_CHARACTER_ADD_REQ:
            SendCharAddRes(pPacket)
        break
        case UC_CHARACTER_DEL_REQ:
            SendCharDelRes(pPacket)
        break
        case UC_CHARACTER_SELECT_REQ:
            SendCharSelectRes(pPacket)
        break
        case UG_GAME_ENTER_REQ:
            SendGameEnterRes(pPacket)
        SendAvatarCharInfo()
        SendAvatarItemInfo()
        #		SendAvatarSkillInfo();
        SendAvatarInfoEnd()
        break
        case UG_ENTER_WORLD:
            SendAvatarWorldInfo()

            i: "RwInt32" = None

            for i in range(0, VIRTUAL_PLAYER_SPAWN_NUM):
                SendPlayerCreate()

            #			for(i = 0; i < VIRTUAL_MONSTER_SPAWN_NUM; i++)
            #				SendMonsterCreate();

            SendEnterWorldComplete()

            #			SendCharTestBuffRegistered();
        break
        case UG_CHAR_MOVE:
            case UG_CHAR_DEST_MOVE:
                pass  # TODO(snake): port the rest of this
        break
        case UG_ITEM_MOVE_REQ:
            SendItemMoveRes(pPacket)
        break
        case UG_CHAR_TOGG_FIGHTING:
            SendCharToggleFighting(pPacket)
        break
        case UG_CHAR_ATTACK_BEGIN:
            RecvCharAttackBegin(pPacket)
        break
        case UG_CHAR_ATTACK_END:
            RecvCharAttackEnd(pPacket)
        break
        case UG_CHAR_TOGG_SITDOWN:
            m_bSitDown = not m_bSitDown
        if m_bSitDown:
            SendCharSitDown()
        else:
            SendCharStandUp()
        break
        case UG_CHAR_TARGET_SELECT:
            RecvCharTargetSelect(pPacket)
        break
        case UG_CHAR_SKILL_REQ:
            SendCharSkillRes(pPacket)
        if not IsSkillCastingExist():
            SendCharSkillAction()
            m_bySkillActiveType = VIRTUAL_SKILL_TYPE_NONE
        else:
            SendCharSkillCasting()
        break
        case UG_HTB_START_REQ:
            SendCharHTBSkillRes(pPacket)
        SendCharUpdateHTBState()
        SendCharUpdateHTBSendbagState()
        break
        case UG_SERVER_COMMAND:
            RecvServerCommand(pPacket)
        break

def PopPacket(self) -> None:
    it: "ListPacket.iterator" = None
    for it in range(m_listPacket.begin(), m_listPacket.end()):
        pData = (*it)
        PacketProc(pData)
        NTL_ARRAY_DELETE(pData)

    m_listPacket.clear()

def SendPacket(self, iDataLen, pData) -> "bool":
    pPacket = NTL_NEW char [iDataLen]
    memcpy(pPacket, pData, iDataLen)
    m_listPacket.push_back(pPacket)

    return True

def DboVirtualNetSenderFunc(iDataLen, pData) -> "bool":
    return CDboVirtualServer.GetInstance().SendPacket(iDataLen, pData)


# #endif

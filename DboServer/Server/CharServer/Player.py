# -*- coding: utf-8 -*-
"""
DboServer/Server/CharServer/Player.py

Python module, lovingly hand-ported from `DboServer/Server/CharServer/Player.cpp` (413 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from Player import *  # noqa: F403 (it is fine)
from CharServer import *  # noqa: F403 (it is fine)
from ClientSession import *  # noqa: F403 (it is fine)
from NtlPacketCU import *  # noqa: F403 (it is fine)
from NtlPacketCQ import *  # noqa: F403 (it is fine)
from Utils import *  # noqa: F403 (it is fine)
from NtlAdmin import *  # noqa: F403 (it is fine)

def __init__(self, accountId, pSession):
    m_accountId = accountId
    m_pSession = pSession
    m_hSession = pSession.GetHandle()

    m_bIsQueue = False
    m_bIsServerChanged = False
    m_serverFarmID = 0
    m_serverChannelID = 0
    m_characterSelectId = 0
    SetGM(False)

    m_byPremiumSlotCount = 0

    m_byCharCount = 0
    memset(m_asDelData, INVALID_TBLIDX, len(m_asDelData))
    memset(m_sPcData, None, len(m_sPcData))

    m_bIsStartCharLoading = True
    m_bIsCharLoaded = False

    m_dwDeleteTime = 60000 * 10  #delete after 10 minutes


def __del__(self):
    pass  # TODO(snake): port the rest of this
    #printf("del acc %u \n", GetAccountID());



def LoadCharactersFromDB(self) -> None:
    #load characters async
    q = AsyncQuery(SQLClassCallbackP1<CPlayer, ACCOUNTID>(self, CPlayer.LoadFromDBProc, GetAccountID()))
    q.AddQuery("SELECT id,char_name,level,race,class,gender,face,adult,hair,hair_color,skin_color,cur_loc_x,cur_loc_y,cur_loc_z,world_id,world_table,map_info_index,money,money_bank,tutorial_flag,name_change,guild_id,del_char_time,title,invisible_costume,superior_effect_type FROM characters WHERE account_id=%u AND srv_farm_id=%u LIMIT 8", GetAccountID(), GetServerFarmID())
    GetCharDB.QueueAsyncQuery(q)

def LoadFromDBProc(self, results, accountID) -> None:
    app = g_pApp

    if results.size() > 0:
        if g_PlrMgr.GetPlayer(accountID) == None or GetSession() == None:
            return

        result = results[0].result
        if result:
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                f = result.Fetch()

                charId = f[0].GetUInt32()

                dwDelTime = f[22].GetUInt64()
                dwCurTime = time(0)

                if dwDelTime > 0 and dwDelTime > dwCurTime:
                    m_asDelData[m_byCharCount].charId = charId
                    m_asDelData[m_byCharCount].dwRemainTick = DWORD(dwDelTime - dwCurTime) * 1000

                if dwDelTime > 0 and dwDelTime <= dwCurTime:  #delete time period over ! delete character.
                    #del character data async
                    CNtlPacket pQry(len(sCQ_CHARACTER_DEL_REQ))
                    qRes = pQry.GetPacketData()
                    qRes.wOpCode = CQ_CHARACTER_DEL_REQ
                    qRes.accountID = accountID
                    qRes.charID = charId
                    pQry.SetPacketLen(len(sCQ_CHARACTER_DEL_REQ))
                    app.SendTo(app.GetQueryServerSession(), pQry)

                    ERR_LOG(LOG_USER, "Account %u deleted character %u(%s)", accountID, charId, f[1].GetString())

                    continue

                m_sPcData[m_byCharCount].charId = charId

                wcscpy_s(m_sPcData[m_byCharCount].awchName, NTL_MAX_SIZE_CHAR_NAME + 1, s2ws(f[1].GetString()).c_str())

                m_sPcData[m_byCharCount].byLevel = f[2].GetBYTE()
                m_sPcData[m_byCharCount].byRace = f[3].GetBYTE()
                m_sPcData[m_byCharCount].byClass = f[4].GetBYTE()
                m_sPcData[m_byCharCount].byGender = f[5].GetBYTE()
                m_sPcData[m_byCharCount].byFace = f[6].GetBYTE()
                m_sPcData[m_byCharCount].bIsAdult = f[7].GetBool()
                m_sPcData[m_byCharCount].byHair = f[8].GetBYTE()
                m_sPcData[m_byCharCount].byHairColor = f[9].GetBYTE()
                m_sPcData[m_byCharCount].bySkinColor = f[10].GetBYTE()
                m_sPcData[m_byCharCount].fPositionX = f[11].GetFloat()
                m_sPcData[m_byCharCount].fPositionY = f[12].GetFloat()
                m_sPcData[m_byCharCount].fPositionZ = f[13].GetFloat()
                m_sPcData[m_byCharCount].worldId = f[14].GetUInt32()
                m_sPcData[m_byCharCount].worldTblidx = f[15].GetUInt32()
                m_sPcData[m_byCharCount].dwMapInfoIndex = f[16].GetDWORD()
                m_sPcData[m_byCharCount].dwMoney = f[17].GetDWORD()
                m_sPcData[m_byCharCount].dwMoneyBank = f[18].GetDWORD()
                m_sPcData[m_byCharCount].bTutorialFlag = f[19].GetBool()
                m_sPcData[m_byCharCount].bNeedNameChange = f[20].GetBool()
                m_sPcData[m_byCharCount].charTitle = f[23].GetUInt32()
                m_sPcData[m_byCharCount].bInvisibleCostume = f[24].GetBool()
                m_sPcData[m_byCharCount].bySuperiorEffectType = f[25].GetBYTE()

                #set all items invalid to avoid bug
                memset(m_sPcData[m_byCharCount].sItem, INVALID_TBLIDX, len(m_sPcData[m_byCharCount].sItem))

                m_sPcData[m_byCharCount].sDogi.guildId = f[21].GetUInt32()

                #guild mark/dogi
                m_sPcData[m_byCharCount].sDogi.byDojoColor = INVALID_BYTE
                m_sPcData[m_byCharCount].sDogi.byGuildColor = INVALID_BYTE
                m_sPcData[m_byCharCount].sDogi.byType = INVALID_BYTE
                m_sPcData[m_byCharCount].sMark.byMarkInColor = INVALID_BYTE
                m_sPcData[m_byCharCount].sMark.byMarkInLine = INVALID_BYTE
                m_sPcData[m_byCharCount].sMark.byMarkMain = INVALID_BYTE
                m_sPcData[m_byCharCount].sMark.byMarkMainColor = INVALID_BYTE
                m_sPcData[m_byCharCount].sMark.byMarkOutColor = INVALID_BYTE
                m_sPcData[m_byCharCount].sMark.byMarkOutLine = INVALID_BYTE

                m_byCharCount += 1
            if not (result.NextRow()): break  # end of do-while

        #load items & guild info async
        q = AsyncQuery(SQLClassCallbackP1<CPlayer, ACCOUNTID>(self, CPlayer.LoadFromDBProcSecond, accountID))

        for i in range(0, m_byCharCount):
            q.AddQuery("SELECT tblidx,pos,`rank`,grade,battle_attribute FROM items WHERE char_id=%u AND place=6", m_sPcData[i].charId)

        for i in range(0, m_byCharCount):
            if m_sPcData[i].sDogi.guildId > 0:
                q.AddQuery("SELECT mark_in_color,mark_in_line,mark_main,mark_main_color,mark_out_color,mark_out_line,dojo_color,guild_color,dogi_type FROM guilds WHERE id=%u LIMIT 1", m_sPcData[i].sDogi.guildId)

        GetCharDB.QueueAsyncQuery(q)


def LoadFromDBProcSecond(self, results, accountID) -> None:
    if g_PlrMgr.GetPlayer(accountID) == None or GetSession() == None:
        return

    if m_byCharCount > NTL_MAX_COUNT_USER_CHAR_SLOT:
        ERR_LOG(LOG_USER, "Error: User %u has more than 8 chars loaded. Count %u", GetAccountID(), m_byCharCount)
        m_byCharCount = 0
        m_bIsCharLoaded = False

        return

    CNtlPacket packet(len(sCU_CHARACTER_INFO))
    res = packet.GetPacketData()
    res.wOpCode = CU_CHARACTER_INFO

    ERR_LOG(LOG_SYSTEM, "Acc %u load chars. m_byCharCount = %u", GetAccountID(), m_byCharCount)

    if results.size() > 0:
        for i in range(0, m_byCharCount):
            if results[i].result:
                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    f = results[i].result.Fetch()
                    if f:
                        byPos = f[1].GetBYTE()

                        if byPos >= EQUIP_SLOT_TYPE_COUNT:
                            ERR_LOG(LOG_USER, "ERROR: User %u has item on wrong pos.. Place = 7, Pos = %u", GetAccountID(), byPos)
                        else:
                            m_sPcData[i].sItem[byPos].tblidx = f[0].GetUInt32()
                            m_sPcData[i].sItem[byPos].byBattleAttribute = f[4].GetBYTE()
                            m_sPcData[i].sItem[byPos].byGrade = f[3].GetBYTE()
                            m_sPcData[i].sItem[byPos].byRank = f[2].GetBYTE()

                if not (results[i].result.NextRow()): break  # end of do-while

        byGuildLoadSlot = m_byCharCount
        for i in range(m_byCharCount, m_byCharCount * 2):
            bySlot = i - m_byCharCount
            if m_sPcData[bySlot].sDogi.guildId > 0:
                #	ERR_LOG(LOG_SYSTEM, "Char %u Load guild %u. i = %u, bySlot = %u, byGuildLoadSlot = %u", m_sPcData[bySlot].charId, m_sPcData[bySlot].sDogi.guildId, i, bySlot, byGuildLoadSlot);
                qrGuildInfo = results[byGuildLoadSlot].result  #guild info
                if qrGuildInfo:
                    g = qrGuildInfo.Fetch()
                    if g:
                        m_sPcData[bySlot].sMark.byMarkInColor = g[0].GetBYTE()
                        m_sPcData[bySlot].sMark.byMarkInLine = g[1].GetBYTE()
                        m_sPcData[bySlot].sMark.byMarkMain = g[2].GetBYTE()
                        m_sPcData[bySlot].sMark.byMarkMainColor = g[3].GetBYTE()
                        m_sPcData[bySlot].sMark.byMarkOutColor = g[4].GetBYTE()
                        m_sPcData[bySlot].sMark.byMarkOutLine = g[5].GetBYTE()
                        m_sPcData[bySlot].sDogi.byDojoColor = g[6].GetBYTE()
                        m_sPcData[bySlot].sDogi.byGuildColor = g[7].GetBYTE()
                        m_sPcData[bySlot].sDogi.byType = g[8].GetBYTE()

                        byGuildLoadSlot += 1

    for i in range(0, m_byCharCount):
        res.asDelData[i] = m_asDelData[i]
        res.sPcData[i] = m_sPcData[i]


    res.byCount = m_byCharCount
    packet.SetPacketLen(len(sCU_CHARACTER_INFO))
    g_pApp.Send(GetSessionHandle(), packet)


    #load acc data & finish
    q2 = AsyncQuery(SQLClassCallbackP1<CPlayer, ACCOUNTID>(self, CPlayer.LoadFromDBProcEnd, GetAccountID()))
    q2.AddQuery("SELECT premium_slots,is_gm FROM accounts WHERE id = %u LIMIT 1", GetAccountID())
    GetAccDB.QueueAsyncQuery(q2)


def LoadFromDBProcEnd(self, results, accountID) -> None:
    if g_PlrMgr.GetPlayer(accountID) == None or GetSession() == None:
        return

    res = results[0].result
    if res:
        f = res.Fetch()

        m_byPremiumSlotCount = f[0].GetBYTE()
        SetGM(f[1].GetBYTE() > ADMIN_LEVEL_EARLY_ACCESS)

        CNtlPacket packet(len(sCU_CHARACTER_LOAD_RES))
        pres = packet.GetPacketData()
        pres.wOpCode = CU_CHARACTER_LOAD_RES
        pres.wResultCode = 200  # CHARACTER_SUCCESS;
        pres.byPremiumSlotCount = m_byPremiumSlotCount
        pres.bySlotBasic = CREATE_CHAR_BASIC_SLOT
        pres.serverFarmId = GetServerFarmID()
        packet.SetPacketLen(len(sCU_CHARACTER_LOAD_RES))
        g_pApp.Send(GetSessionHandle(), packet)

        m_bIsCharLoaded = True

    DisableLoadCharInfo(True)

    ERR_LOG(LOG_USER, "Account: %u Finish loading characters", GetAccountID())


def SetCharDeleted(self, charId, DelTime) -> None:
    for i in range(0, m_byCharCount):
        if m_sPcData[i].charId == charId:
            m_asDelData[i].charId = charId
            m_asDelData[i].dwRemainTick = DWORD(DelTime - time(None)) * 1000

            break


def UnsetCharDeleted(self, charId) -> None:
    for i in range(0, m_byCharCount):
        if m_asDelData[i].charId == charId:
            m_asDelData[i].charId = INVALID_TBLIDX
            m_asDelData[i].dwRemainTick = INVALID_DWORD

            break


def SetNewCharName(self, charId, wchCharName) -> None:
    for i in range(0, m_byCharCount):
        if m_sPcData[i].charId == charId:
            wcscpy_s(m_sPcData[i].awchName, NTL_MAX_SIZE_CHAR_NAME + 1, wchCharName)

            break

def LoadFromCache(self) -> None:
    CNtlPacket packet(len(sCU_CHARACTER_INFO))
    res = packet.GetPacketData()
    res.wOpCode = CU_CHARACTER_INFO

    for i in range(0, m_byCharCount):
        res.asDelData[i] = m_asDelData[i]
        res.sPcData[i] = m_sPcData[i]

    res.byCount = m_byCharCount
    packet.SetPacketLen(len(sCU_CHARACTER_INFO))
    g_pApp.Send(GetSessionHandle(), packet)

    CNtlPacket packet2(len(sCU_CHARACTER_LOAD_RES))
    pres2 = packet2.GetPacketData()
    pres2.wOpCode = CU_CHARACTER_LOAD_RES
    pres2.wResultCode = 200  # CHARACTER_SUCCESS;
    pres2.byPremiumSlotCount = m_byPremiumSlotCount
    pres2.bySlotBasic = CREATE_CHAR_BASIC_SLOT
    pres2.serverFarmId = GetServerFarmID()
    packet2.SetPacketLen(len(sCU_CHARACTER_LOAD_RES))
    g_pApp.Send(GetSessionHandle(), packet2)

def HasCharacter(self, charId) -> "bool":
    if charId == 0 or charId == INVALID_CHARACTERID:
        return False

    for i in range(0, m_byCharCount):
        if m_asDelData[i].charId == charId:
            return False

        if m_sPcData[i].charId == charId:
            return True

    return False

def HasDelPendingCharacter(self, charId) -> "bool":
    if charId == 0 or charId == INVALID_CHARACTERID:
        return False

    for i in range(0, m_byCharCount):
        if m_asDelData[i].charId == charId:
            return True

    return False

def AddCharacter(self, pSummary) -> None:
    memcpy(m_sPcData[m_byCharCount], pSummary, len(sPC_SUMMARY))

    m_byCharCount += 1


def DecreaseDeleteTime(self, dwTickCount) -> "bool":
    m_dwDeleteTime = UnsignedSafeDecrease<DWORD>(m_dwDeleteTime, dwTickCount)

    return m_dwDeleteTime == 0

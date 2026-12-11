# -*- coding: utf-8 -*-
"""
DboServer/Server/ChatServer/RankBattle.py

Python module, lovingly hand-ported from `DboServer/Server/ChatServer/RankBattle.cpp` (187 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from RankBattle import *  # noqa: F403 (it is fine)
from NtlPacketTU import *  # noqa: F403 (it is fine)
from ChatServer import *  # noqa: F403 (it is fine)


def __init__(self):
    Init()

def __del__(self):
    Destroy()


def Init(self) -> None:
    pass  # TODO(snake): port the rest of this


def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this


def LoadRankBattleList(self, hSession, dwPage, byCompareDay) -> None:
    pCallBack = SQLClassCallbackP3<CRankBattle, HSESSION, DWORD, BYTE>(self, CRankBattle.OnLoadRankBattleList, hSession, dwPage, byCompareDay)
    q = AsyncQuery(pCallBack)
    q.AddQuery("SELECT char_id, points, straight_win FROM rank_battle ORDER BY points DESC LIMIT 10 OFFSET %u", dwPage * 10)  #page * 10 = 1 * 10 = result 11-20 or if page is 2 then 2 * 10 = result 21-30
    GetCharDB.QueueAsyncQuery(q)

def OnLoadRankBattleList(self, results, hSession, dwPage, byCompareDay) -> None:
    byListNum = 0
    rankInfo = [None] * DBO_RANKBATTLE_MAX_RANK_BOARD_RECORD_COUNT  # was sRANKBATTLE_RANK_INFO[DBO_RANKBATTLE_MAX_RANK_BOARD_RECORD_COUNT]
    wchCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    wchGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]

    sData: "sVARIABLE_DATA" = None
    sData.Init(1023)


    if results[0].result:
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            f = results[0].result.Fetch()

            pPlayer = GetCharDB.Query("SELECT char_name, level, class, guild_name FROM characters WHERE id=%u LIMIT 1", f[0].GetUInt32())
            if pPlayer:
                i = pPlayer.Fetch()
                if i:
                    rankInfo[byListNum].nPoint = f[1].GetINT()
                    rankInfo[byListNum].wStraightWinCount = f[2].GetWORD()

                    wcscpy_s(wchCharName, NTL_MAX_SIZE_CHAR_NAME + 1, s2ws(i[0].GetString()).c_str())
                    wcscpy_s(wchGuildName, NTL_MAX_SIZE_GUILD_NAME + 1, s2ws(i[3].GetString()).c_str())


                    rankInfo[byListNum].wCharName = sData.Write(len(wchCharName), wchCharName)
                    rankInfo[byListNum].byLevel = i[1].GetBYTE()
                    rankInfo[byListNum].byClass = i[2].GetBYTE()
                    rankInfo[byListNum].wGuildName = sData.Write(len(wchGuildName), wchGuildName)

                    rankInfo[byListNum += 1].dwCompareRank = 0  #dunno


        if not (results[0].result.NextRow()): break  # end of do-while

    wRankInfo = sData.Write(byListNum * len(sRANKBATTLE_RANK_INFO), rankInfo)
    wPacketSize = sData.GetPacketSize(len(sTU_RANKBATTLE_RANK_LIST_RES))

    CNtlPacket packet(wPacketSize)
    res = packet.GetPacketData()
    res.wOpCode = TU_RANKBATTLE_RANK_LIST_RES
    res.wResultCode = CHAT_SUCCESS
    res.dwPage = dwPage
    res.byCompareDay = byCompareDay
    res.byRankInfoCount = byListNum
    res.wRankInfo = wRankInfo
    sData.CopyTo(res.sData, sData.GetDataSize())
    g_pApp.Send(hSession, packet)


def LoadRankBattleListFindName(self, hSession, wchCharName, dwPage, byCompareDay) -> None:
    #char* target = Ntl_WC2MB(wchCharName);
    #std::string escapeTarget = GetCharDB.EscapeString(target);
    #Ntl_CleanUpHeapString(target);

    #smart_ptr<QueryResult> pPlayer = GetCharDB.Query("SELECT id FROM characters WHERE char_name=\"%s\" LIMIT 1", escapeTarget.c_str());
    #if (pPlayer)
    #{
    #	Field* a = pPlayer->Fetch();

    #//	smart_ptr<QueryResult> pPlayerRank = GetCharDB.Query("SELECT points FROM rank_battle WHERE char_id=%u LIMIT 1", a[0].GetUInt32());
    #//	if (pPlayerRank)
    #//	{
    #//		Field* b = pPlayerRank->Fetch();


    #//		SQLCallbackBase* pCallBack = new SQLClassCallbackP4<CRankBattle, HSESSION, DWORD, BYTE, WCHAR *>(this, &CRankBattle::OnLoadRankBattleListFindName, hSession, dwPage, byCompareDay, wchCharName);
    #//		AsyncQuery * q = new AsyncQuery(pCallBack);
    #//		q->AddQuery("SELECT char_id, points, straight_win FROM rank_battle WHERE points <= %u ORDER BY points DESC LIMIT 10 OFFSET %u", b[0].GetUInt32(), dwPage * 10); //page * 10 = 1 * 10 = result 11-20 or if page is 2 then 2 * 10 = result 21-30
    #//		GetCharDB.QueueAsyncQuery(q);

    #		return;
    #//	}
    #}

    CNtlPacket packet(len(sTU_RANKBATTLE_RANK_FIND_CHARACTER_RES))
    res = packet.GetPacketData()
    res.wOpCode = TU_RANKBATTLE_RANK_FIND_CHARACTER_RES
    res.wResultCode = COMMUNITY_RANK_BATTLE_LIST_NOT_FOUND
    g_pApp.Send(hSession, packet)


def OnLoadRankBattleListFindName(self, results, hSession, dwPage, byCompareDay, wchName) -> None:
    byListNum = 0
    rankInfo = [None] * DBO_RANKBATTLE_MAX_RANK_BOARD_RECORD_COUNT  # was sRANKBATTLE_RANK_INFO[DBO_RANKBATTLE_MAX_RANK_BOARD_RECORD_COUNT]
    wchCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    wchGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]

    sData: "sVARIABLE_DATA" = None
    sData.Init(1023)


    if results[0].result:
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            f = results[0].result.Fetch()

            pPlayer = GetCharDB.Query("SELECT char_name, level, class, guild_name FROM characters WHERE id=%u LIMIT 1", f[0].GetUInt32())
            if pPlayer:
                i = pPlayer.Fetch()
                if i:
                    rankInfo[byListNum].nPoint = f[1].GetINT()
                    rankInfo[byListNum].wStraightWinCount = f[2].GetWORD()

                    wcscpy_s(wchCharName, NTL_MAX_SIZE_CHAR_NAME + 1, s2ws(i[0].GetString()).c_str())
                    wcscpy_s(wchGuildName, NTL_MAX_SIZE_GUILD_NAME + 1, s2ws(i[3].GetString()).c_str())


                    rankInfo[byListNum].wCharName = sData.Write(len(wchCharName), wchCharName)
                    rankInfo[byListNum].byLevel = i[1].GetBYTE()
                    rankInfo[byListNum].byClass = i[2].GetBYTE()
                    rankInfo[byListNum].wGuildName = sData.Write(len(wchGuildName), wchGuildName)

                    rankInfo[byListNum += 1].dwCompareRank = 0  #dunno


        if not (results[0].result.NextRow()): break  # end of do-while

    wRankInfo = sData.Write(byListNum * len(sRANKBATTLE_RANK_INFO), rankInfo)
    wPacketSize = sData.GetPacketSize(len(sTU_RANKBATTLE_RANK_LIST_RES))

    CNtlPacket packet(wPacketSize)
    res = packet.GetPacketData()
    res.wOpCode = TU_RANKBATTLE_RANK_FIND_CHARACTER_RES
    res.wResultCode = CHAT_SUCCESS
    res.dwPage = dwPage
    res.byCompareDay = byCompareDay
    NTL_SAFE_WCSCPY(res.wszCharName, wchName)
    res.byRankInfoCount = byListNum
    res.wRankInfo = wRankInfo
    sData.CopyTo(res.sData, sData.GetDataSize())
    g_pApp.Send(hSession, packet)

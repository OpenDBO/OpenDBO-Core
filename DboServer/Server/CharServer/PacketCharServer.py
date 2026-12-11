# -*- coding: utf-8 -*-
"""
DboServer/Server/CharServer/PacketCharServer.py

Python module, lovingly hand-ported from `DboServer/Server/CharServer/PacketCharServer.cpp` (842 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from .........NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from CharServer import *  # noqa: F403 (it is fine)
from NtlPacketUC import *  # noqa: F403 (it is fine)
from NtlPacketCU import *  # noqa: F403 (it is fine)
from NtlPacketCM import *  # noqa: F403 (it is fine)
from NtlPacketCQ import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from NtlTeleport import *  # noqa: F403 (it is fine)
from Player import *  # noqa: F403 (it is fine)
from NewbieTable import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)



#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def OnInvalid(self, pPacket) -> None:
    UNREFERENCED_PARAMETER(pPacket)


#--------------------------------------------------------------------------------------//
#		Log into Character Server
#--------------------------------------------------------------------------------------//
def SendCharServerReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    app = g_pApp

    if req.accountId == INVALID_ACCOUNTID:
        self.Disconnect(False)
        return

    pPlayer = g_PlrMgr.CreatePlayer(req.accountId, self)
    if pPlayer == None:
        self.Disconnect(False)
        return

    pPlayer.SetServerFarmID(req.serverID)
    SetPlayer(pPlayer)

    #send to master server that user logged in and check auth key
    CNtlPacket packet(len(sCM_LOGIN_REQ))
    res = packet.GetPacketData()
    res.wOpCode = CM_LOGIN_REQ
    res.accountId = req.accountId
    res.serverId = req.serverID
    memcpy(res.abyAuthKey, req.abyAuthKey, len(res.abyAuthKey))
    packet.SetPacketLen( len(sCM_LOGIN_REQ) )
    app.SendTo( app.m_pMasterServerSession, packet )


#--------------------------------------------------------------------------------------//
#		Load Characters
#--------------------------------------------------------------------------------------//
def SendCharLoadReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if not GetPlayer() or not GetPlayer().GetSession():
        return

    if GetPlayer().GetServerFarmID() != req.serverFarmId:
        GetPlayer().SetServerChanged(True)

    if req.accountId != GetPlayer().GetAccountID():
        ERR_LOG(LOG_USER, "req->accountId != this->accountID. Can not load characters.", req.accountId, GetPlayer().GetAccountID())
        self.Disconnect(False)
        return

    app = g_pApp

    GetPlayer().SetServerFarmID(req.serverFarmId)

    CNtlPacket pQry(len(sCQ_CHARACTER_LOAD_REQ))
    qRes = pQry.GetPacketData()
    qRes.wOpCode = CQ_CHARACTER_LOAD_REQ
    qRes.accountId = req.accountId
    qRes.serverFarmId = req.serverFarmId
    pQry.SetPacketLen(len(sCQ_CHARACTER_LOAD_REQ))
    app.SendTo(app.GetQueryServerSession(), pQry)

#--------------------------------------------------------------------------------------//
#		Create Character
#--------------------------------------------------------------------------------------//
def SendCharCreateReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if not GetPlayer() or not GetPlayer().GetSession():
        return
    #printf("%u %u %u %u %u %u %u %u \n", req->byBlood, req->byClass, req->byFace, req->byGender, req->byHair, req->byHairColor, req->byRace, req->bySkinColor);
    app = g_pApp

    #check & remove from queue
    # #ifdef USE_LOGIN_QUEUE_SYSTEM  (preprocessor? i barely know her)
    if GetPlayer().CheckQueue():
        GetPlayer().SetQueue(False)
        g_pQueueManager.RemoveFromQueue(GetPlayer().GetAccountID())
    # #endif

    #DO SOME CHECKS FIRST
    NewbieTblData = None
    resultcode = CHARACTER_SUCCESS
    chname = Ntl_WC2MB(req.awchCharName)
    charname = chname
    #printf("byRace:%u,byClass:%u,byFace:%u,byGender:%u,byHair:%u,byHairColor:%u,bySkinColor:%u \n", req->byRace, req->byClass, req->byFace, req->byGender, req->byHair, req->byHairColor, req->bySkinColor);
    if req.byRace > RACE_LAST or req.byClass > PC_CLASS_1_LAST:
        resultcode = CHARACTER_FAIL
    elif req.byFace == 0 or req.byFace > DBO_CHAR_FACE_SHAPE_COUNT:  #all races have 10 faces
        resultcode = CHARACTER_FAIL
    elif req.byHair == 0 or req.byHair > DBO_CHAR_HAIR_SHAPE_COUNT:  #all races have 10 hairs
        resultcode = CHARACTER_FAIL
    elif req.byHairColor == 0:
        resultcode = CHARACTER_FAIL
    elif req.bySkinColor == 0 or req.bySkinColor > DBO_CHAR_SKIN_COLOR_COUNT:  #all races have 5 hairs
        resultcode = CHARACTER_FAIL
    elif req.byRace == RACE_HUMAN:
        if req.byClass != PC_CLASS_HUMAN_FIGHTER and req.byClass != PC_CLASS_HUMAN_MYSTIC:  #check if creating valid human class
            resultcode = CHARACTER_FAIL
        elif req.byHairColor > DBO_CHAR_HAIR_COLOR_COUNT:  # human has more than 1 hair color
            resultcode = CHARACTER_FAIL
    elif req.byRace == RACE_NAMEK:
        if req.byClass != PC_CLASS_NAMEK_FIGHTER and req.byClass != PC_CLASS_NAMEK_MYSTIC:  #check if creating valid namekian class
            resultcode = CHARACTER_FAIL
        elif req.byHairColor != req.bySkinColor:
            resultcode = CHARACTER_FAIL  # nameks hair color is the same as skin color
    elif req.byRace == RACE_MAJIN:
        if req.byClass != PC_CLASS_MIGHTY_MAJIN and req.byClass != PC_CLASS_WONDER_MAJIN:  #check if creating valid majin class
            resultcode = CHARACTER_FAIL
        elif req.byHairColor != req.bySkinColor:
            resultcode = CHARACTER_FAIL  # majin hair color is the same as skin color
    else:
        resultcode = CHARACTER_FAIL

    if resultcode == CHARACTER_SUCCESS:
        NewbieTblData = app.g_pTableContainer.GetNewbieTable().GetNewbieTbldat(req.byRace, req.byClass)
        if NewbieTblData == None:
            resultcode = CHARACTER_RACE_NOT_ALLOWED
        elif charname.length() < NTL_MIN_SIZE_CHAR_NAME:
            resultcode = CHARACTER_TOO_SHORT_NAME
        elif charname.length() > NTL_MAX_SIZE_CHAR_NAME:
            resultcode = CHARACTER_TOO_LONG_NAME
        elif charname.find_first_not_of("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ01234567890") != str.npos:
            resultcode = CHARACTER_BLOCK_STRING_INCLUDED
        elif GetPlayer().GetCharCount() > NTL_MAX_COUNT_USER_CHAR_SLOT:
            resultcode = CHARACTER_COUNT_OVER
        elif GetPlayer().IsCharsLoaded() == False:
            resultcode = CHARACTER_FAIL

    if resultcode == CHARACTER_SUCCESS:
        CNtlPacket packet(len(sCQ_CHARACTER_ADD_REQ))
        res = packet.GetPacketData()
        res.wOpCode = CQ_CHARACTER_ADD_REQ
        res.accountId = GetPlayer().GetAccountID()
        wcscpy_s(res.awchCharName, NTL_MAX_SIZE_CHAR_NAME + 1, req.awchCharName)
        res.byRace = req.byRace
        res.byClass = req.byClass
        res.byGender = req.byGender
        res.byFace = req.byFace
        res.byHair = req.byHair
        res.byHairColor = req.byHairColor
        res.bySkinColor = req.bySkinColor
        res.byBlood = 0
        NewbieTblData.vSpawn_Loc.CopyTo(res.vSpawn_Loc)
        NewbieTblData.vSpawn_Dir.CopyTo(res.vSpawn_Dir)
        res.byBindType = DBO_BIND_TYPE_POPO_STONE
        res.bindWorldId = NewbieTblData.world_Id
        NewbieTblData.vBind_Loc.CopyTo(res.vBind_Loc)
        NewbieTblData.vBind_Dir.CopyTo(res.vBind_Dir)
        res.mapNameTblidx = NewbieTblData.mapNameTblidx


        for i in range(0, NTL_MAX_NEWBIE_ITEM):
            res.sItem[i].itemNo = INVALID_TBLIDX

            if NewbieTblData.aitem_Tblidx[i] == INVALID_TBLIDX:
                continue

            ItemTblDat = app.g_pTableContainer.GetItemTable().FindData(NewbieTblData.aitem_Tblidx[i])
            if ItemTblDat:
                res.sItem[i].itemNo = ItemTblDat.tblidx

                if ItemTblDat.byEquip_Type >= EQUIP_TYPE_MAIN_WEAPON and ItemTblDat.byEquip_Type <= EQUIP_TYPE_ACCESSORY:
                    res.sItem[i].byPlace = CONTAINER_TYPE_EQUIP
                    res.sItem[i].byPosition = NewbieTblData.abyPos[i]

                elif ItemTblDat.byItem_Type == ITEM_TYPE_BAG:
                    res.sItem[i].byPlace = CONTAINER_TYPE_BAGSLOT
                    res.sItem[i].byPosition = 0
                elif ItemTblDat.byItem_Type == ITEM_TYPE_WAREHOUSE:
                    res.sItem[i].byPlace = CONTAINER_TYPE_BANKSLOT
                    res.sItem[i].byPosition = 0
                else:
                    res.sItem[i].byPlace = CONTAINER_TYPE_BAG1
                    res.sItem[i].byPosition = NewbieTblData.abyPos[i]

                res.sItem[i].byStackcount = NewbieTblData.abyStack_Quantity[i]
                res.sItem[i].byRank = ItemTblDat.byRank
                res.sItem[i].byCurrentDurability = ItemTblDat.byDurability
                res.sItem[i].bNeedToIdentify = False
                res.sItem[i].byBattleAttribute = ItemTblDat.byBattle_Attribute
                res.sItem[i].byRestrictState = ItemTblDat.byRestrictType
                res.sItem[i].sOptionSet.Init()
                res.sItem[i].byDurationType = ItemTblDat.byDurationType

                res.byItemCount += 1

        for i in range(0, NTL_MAX_NEWBIE_SKILL):
            if NewbieTblData.aSkillTblidx[i] != INVALID_TBLIDX:
                res.aSkill[i] = NewbieTblData.aSkillTblidx[i]
                res.bySkillCount += 1

        for i in range(0, 3):
            res.defaultPortalId[i] = NewbieTblData.defaultPortalId[i]

        res.bySuperiorType = 0
        res.bySuperiorValue = 0
        res.serverId = GetPlayer().GetServerFarmID()
        packet.SetPacketLen(len(sCQ_CHARACTER_ADD_REQ))
        app.SendTo(app.GetQueryServerSession(), packet)
    else:
        CNtlPacket packet(len(sCU_CHARACTER_ADD_RES))
        res = packet.GetPacketData()
        res.wOpCode = CU_CHARACTER_ADD_RES
        res.wResultCode = resultcode
        packet.SetPacketLen(len(sCU_CHARACTER_ADD_RES))
        app.Send(GetHandle(), packet)

    Ntl_CleanUpHeapString(chname)

#--------------------------------------------------------------------------------------//
#		Exit Character selection
#--------------------------------------------------------------------------------------//
def SendCharExitReq(self, pPacket) -> None:
    app = g_pApp
    req = pPacket.GetPacketData()

    if not GetPlayer() or not GetPlayer().GetSession():
        return

    # req->byMoveType = 0 == MOVE TO AUTH SERVER
    # req->byMoveType = 2 == MOVE TO GAMESERVER

    CNtlPacket packet(len(sCM_CHARACTER_EXIT_REQ))
    res = packet.GetPacketData()
    res.wOpCode = CM_CHARACTER_EXIT_REQ
    res.accountId = GetPlayer().GetAccountID()
    packet.SetPacketLen( len(sCM_CHARACTER_EXIT_REQ) )
    app.SendTo(app.m_pMasterServerSession, packet)

    if req.byMoveType == 2 and GetPlayer().IsServerChanged() and GetPlayer().GetServerFarmID() != INVALID_SERVERFARMID:  #if move type 2 (move to gameserver) and if serverid changed
        GetAccDB.Execute("UPDATE accounts SET last_server_farm_id=%u WHERE id=%u LIMIT 1", GetPlayer().GetServerFarmID(), GetPlayer().GetAccountID())

#--------------------------------------------------------------------------------------//
#		Delete Character
#--------------------------------------------------------------------------------------//
def SendCharDeleteReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if not GetPlayer() or not GetPlayer().GetSession():
        return

    resultcode = CHARACTER_SUCCESS

    strpassword = req.achPasswd

    if not GetPlayer().IsCharsLoaded():
        resultcode = CHARACTER_FAIL
    elif strpassword.find_first_not_of("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ01234567890") != str.npos:
        resultcode = CHARACTER_BLOCK_STRING_INCLUDED
    elif GetPlayer().HasCharacter(req.charId) == False:
        ERR_LOG(LOG_USER, "Account: %u tried to delete character %u that he dont own !!", GetPlayer().GetAccountID(), req.charId)
        resultcode = CHARACTER_FAIL
    elif strlen(req.achPasswd) < NTL_MAX_SIZE_USERPW_ENCRYPT:
        resultcode = AUTH_TOO_LONG_PASSWORD
    else:
        #check if del password is correct
        delpwcheck = GetAccDB.Query("SELECT del_char_pw FROM accounts WHERE id=%u LIMIT 1", GetPlayer().GetAccountID())
        if delpwcheck:
            delpw = delpwcheck.Fetch()

            if 0 != strcmp(delpw[0].GetString(), req.achPasswd):  #check password
                resultcode = CHARACTER_DELETE_CHAR_FAIL_NOT_MATCH_CODE
            else:
                check = GetCharDB.Query("SELECT game_master, guild_id FROM characters WHERE id=%u AND account_id=%u LIMIT 1", req.charId, GetPlayer().GetAccountID())
                if check:
                    f = check.Fetch()
                    if f[1].GetUInt32() == 0:
                        DelTime = time(0) + 43200

                        if f[0].GetBool() == True:
                            DelTime = time(0) + 60

                        if GetCharDB.Execute("UPDATE characters SET del_char_time=%I64u WHERE id=%u AND account_id=%u LIMIT 1", DelTime, req.charId, GetPlayer().GetAccountID()) == False:
                            resultcode = CHARACTER_DELETE_CHAR_FAIL
                        else:
                            GetPlayer().SetCharDeleted(req.charId, DelTime)
                    else:
                        resultcode = CHARACTER_DELETE_GUILD_LEADER_FAIL
                else:
                    resultcode = CHARACTER_DB_QUERY_FAIL
        else:
            resultcode = CHARACTER_DB_QUERY_FAIL

    CNtlPacket packet(len(sCU_CHARACTER_DEL_RES))
    res = packet.GetPacketData()
    res.wOpCode = CU_CHARACTER_DEL_RES
    res.charId = req.charId
    res.wResultCode = resultcode
    res.dwRemainTick = 43200 * 1000  #time into ms
    packet.SetPacketLen(len(sCU_CHARACTER_DEL_RES))
    g_pApp.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		Cancel char deletion
#--------------------------------------------------------------------------------------//
def SendCancelCharDeleteReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if not GetPlayer() or not GetPlayer().GetSession():
        return

    resultcode = CHARACTER_SUCCESS

    strpassword = req.achPasswd

    if not GetPlayer().IsCharsLoaded():
        resultcode = CHARACTER_FAIL
    elif strpassword.find_first_not_of("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ01234567890") != str.npos:
        resultcode = CHARACTER_BLOCK_STRING_INCLUDED
    elif GetPlayer().HasDelPendingCharacter(req.charId) == False:
        ERR_LOG(LOG_USER, "Account: %u tried to cancel deletion character %u that he dont own !!", GetPlayer().GetAccountID(), req.charId)
        resultcode = CHARACTER_FAIL
    elif strlen(req.achPasswd) < NTL_MAX_SIZE_USERPW_ENCRYPT:
        resultcode = AUTH_TOO_LONG_PASSWORD
    else:
        #check if del password is correct
        delpwcheck = GetAccDB.Query("SELECT del_char_pw FROM accounts WHERE id=%u LIMIT 1", GetPlayer().GetAccountID())
        if delpwcheck:
            delpw = delpwcheck.Fetch()

            if 0 != strcmp(delpw[0].GetString(), req.achPasswd):  #check password
                resultcode = CHARACTER_DELETE_CHAR_FAIL_NOT_MATCH_CODE
            else:
                if GetCharDB.Execute("UPDATE characters SET del_char_time=0 WHERE id=%u AND account_id=%u LIMIT 1", req.charId, GetPlayer().GetAccountID()) == False:
                    resultcode = CHARACTER_DB_QUERY_FAIL
                else:
                    GetPlayer().UnsetCharDeleted(req.charId)
        else:
            resultcode = CHARACTER_DB_QUERY_FAIL

    CNtlPacket packet(len(sCU_CHARACTER_DEL_CANCEL_RES))
    res = packet.GetPacketData()
    res.wOpCode = CU_CHARACTER_DEL_CANCEL_RES
    res.charId = req.charId
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sCU_CHARACTER_DEL_CANCEL_RES))
    g_pApp.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		Character Rename
#--------------------------------------------------------------------------------------//
def SendCharRenameReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if not GetPlayer() or not GetPlayer().GetSession():
        return

    CNtlPacket packet(len(sCU_CHARACTER_RENAME_RES))
    res = packet.GetPacketData()
    res.wOpCode = CU_CHARACTER_RENAME_RES
    res.charId = req.charId
    res.wResultCode = CHARACTER_SUCCESS

    chname = Ntl_WC2MB(req.awchCharName)
    charname = chname

    if not GetPlayer().IsCharsLoaded():
        res.wResultCode = CHARACTER_FAIL
    elif GetPlayer().HasCharacter(req.charId) == False:
        ERR_LOG(LOG_USER, "Account: %u tried to rename character %u that he dont own !!", GetPlayer().GetAccountID(), req.charId)
        res.wResultCode = CHARACTER_FAIL
    elif charname.length() < NTL_MIN_SIZE_CHAR_NAME:
        res.wResultCode = CHARACTER_TOO_SHORT_NAME
    elif charname.length() > NTL_MAX_SIZE_CHAR_NAME:
        res.wResultCode = CHARACTER_TOO_LONG_NAME
    elif charname.find_first_not_of("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ01234567890") != str.npos:
        res.wResultCode = CHARACTER_BLOCK_STRING_INCLUDED
    else:
        check = GetCharDB.Query("SELECT name_change FROM characters WHERE id=%u AND account_id=%u LIMIT 1", req.charId, GetPlayer().GetAccountID())
        if check:
            f = check.Fetch()
            if f[0].GetBool():
                #check name if available
                namecheck = GetCharDB.Query("SELECT id FROM characters WHERE char_name='%s' AND name_change=1 LIMIT 1", GetCharDB.EscapeString(charname).c_str())
                if not namecheck:
                    GetCharDB.Execute("UPDATE characters SET char_name='%s', name_change=0 WHERE id=%u LIMIT 1", GetCharDB.EscapeString(charname).c_str(), req.charId)

                    GetPlayer().SetNewCharName(req.charId, req.awchCharName)
                else:
                    res.wResultCode = CHARACTER_SAMENAME_EXIST
            else:
                res.wResultCode = CHARACTER_FAIL
        else:
            res.wResultCode = CHARACTER_DB_QUERY_FAIL

    packet.SetPacketLen(len(sCU_CHARACTER_RENAME_RES))
    g_pApp.Send(GetHandle(), packet)

    Ntl_CleanUpHeapString(chname)

#--------------------------------------------------------------------------------------//
#		Connection check and login queue function
#--------------------------------------------------------------------------------------//
def SendCharWaitCheckReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if not GetPlayer() or not GetPlayer().GetSession():
        return

    GetPlayer().SetServerChannelID(req.serverChannelId)

    app = g_pApp

    wResultCode = CHARACTER_SUCCESS

    pChannel = g_pServerInfoManager.GetServerChannelInfo(GetPlayer().GetServerFarmID(), req.serverChannelId)
    if pChannel == None or pChannel.bIsVisible == False:
        wResultCode = GAME_SERVER_LOCKED
    elif pChannel.byServerStatus != DBO_SERVER_STATUS_UP:
        wResultCode = GAME_SERVER_LOCKED
    elif pChannel.dwLoad >= pChannel.dwMaxLoad and not GetPlayer().IsGM():  #check if server full and check if is gm. Allow gm connect even when server is full!
        wResultCode = GAME_SERVER_LOCKED

    if not GetPlayer().IsCharsLoaded():
        wResultCode = CHARACTER_FAIL

    if wResultCode != CHARACTER_SUCCESS:
        CNtlPacket packet2(len(sCU_CONNECT_WAIT_CHECK_RES))
        res = packet2.GetPacketData()
        res.wOpCode = CU_CONNECT_WAIT_CHECK_RES
        res.wResultCode = wResultCode
        packet2.SetPacketLen(len(sCU_CONNECT_WAIT_CHECK_RES))
        app.Send(GetHandle(), packet2)
        return

    # #ifdef USE_LOGIN_QUEUE_SYSTEM

    if not GetPlayer().CheckQueue():
        CNtlPacket packet(len(sCU_CONNECT_WAIT_COUNT_NFY))
        res = packet.GetPacketData()
        res.wOpCode = CU_CONNECT_WAIT_COUNT_NFY
        res.dwCountWaiting = INVALID_DWORD
        packet.SetPacketLen(len(sCU_CONNECT_WAIT_COUNT_NFY))
        app.Send(GetHandle(), packet)

        g_pQueueManager.InsertIntoQueue(GetPlayer())
        GetPlayer().SetQueue(True)

        return
    else:
        ERR_LOG(LOG_USER, "User %u is already in queue..", GetPlayer().GetAccountID())

    # #else

    CNtlPacket packet(len(sCU_CONNECT_WAIT_COUNT_NFY))
    res = packet.GetPacketData()
    res.wOpCode = CU_CONNECT_WAIT_COUNT_NFY
    res.dwCountWaiting = 0
    packet.SetPacketLen(len(sCU_CONNECT_WAIT_COUNT_NFY))
    app.Send(GetHandle(), packet)

    # #endif


#--------------------------------------------------------------------------------------//
#		Select character and login to game-server
#--------------------------------------------------------------------------------------//
def SendCharSelectReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if not GetPlayer() or not GetPlayer().GetSession():
        return

    GetPlayer().SetServerChannelID(req.serverChannelId)

    resultcode = CHARACTER_SUCCESS

    app = g_pApp

    if GetPlayer().GetServerFarmID() >= NTL_MAX_GAME_FARM_SERVER or GetPlayer().GetServerChannelID() >= NTL_MAX_SERVER_CHANNEL_COUNT_IN_SERVER_FARM:
        NTL_PRINT(PRINT_APP,"ACCOUNT %d SELECT WRONG SERVER/CHANNEL (%d / %d)", GetPlayer().GetAccountID(), GetPlayer().GetServerFarmID(), GetPlayer().GetServerChannelID())
        resultcode = GAME_WRONG_SERVER_CHANNEL_HAS_BEEN_SPECIFIED
    elif not GetPlayer().IsCharsLoaded():
        resultcode = CHARACTER_FAIL

    # #ifdef USE_LOGIN_QUEUE_SYSTEM
    #check if is in queue

    if GetPlayer().CheckQueue():
        resultcode = CHARACTER_USER_SHOULD_WAIT_FOR_CONNECT

    # #endif

    if GetPlayer().HasCharacter(req.charId) == False:
        ERR_LOG(LOG_USER, "Account: %u tried to select character %u that he dont own !!", GetPlayer().GetAccountID(), req.charId)
        resultcode = CHARACTER_FAIL
    elif resultcode == CHARACTER_SUCCESS:
        pChannel = g_pServerInfoManager.GetServerChannelInfo(GetPlayer().GetServerFarmID(), GetPlayer().GetServerChannelID())
        if pChannel:
            if pChannel.byServerStatus == DBO_SERVER_STATUS_UP and pChannel.bIsVisible == True and pChannel.bIsLocked == False:
                if strcmp(pChannel.sChannelBuff.szServerChannelName, "DEV") == 0 and GetPlayer().IsGM() or strcmp(pChannel.sChannelBuff.szServerChannelName, "DEV") != 0:
                    if pChannel.dwLoad < pChannel.dwMaxLoad or GetPlayer().IsGM():  #check if server full and check if is gm. Allow gm connect even when server is full!
                        GetPlayer().SetCharSelect(req.charId)

                        CNtlPacket packet(len(sCM_MOVE_REQ))
                        res = packet.GetPacketData()
                        res.wOpCode = CM_MOVE_REQ
                        res.accountId = GetPlayer().GetAccountID()
                        packet.SetPacketLen(len(sCM_MOVE_REQ))
                        app.SendTo(app.m_pMasterServerSession, packet)

                        #	NTL_PRINT(PRINT_APP, "Account %d Start log to game server %u \n", this->accountID, time(0));
                    else:
                        resultcode = GAME_CANNOT_CONNECT_TARGET_CHANNEL_FULL
                else:
                    resultcode = CHARACTER_SERVER_LOCKED
            else:
                resultcode = CHARACTER_SERVER_LOCKED
        else:
            resultcode = CHARACTER_SERVER_IS_UNDER_CONSTRUCTION


    if resultcode != CHARACTER_SUCCESS:
        CNtlPacket packet(len(sCU_CHARACTER_SELECT_RES))
        res = packet.GetPacketData()
        res.wOpCode = CU_CHARACTER_SELECT_RES
        res.wResultCode = resultcode
        packet.SetPacketLen( len(sCU_CHARACTER_SELECT_RES) )
        app.Send( GetHandle(), packet )

#--------------------------------------------------------------------------------------//
#		Cancel log in request
#--------------------------------------------------------------------------------------//
def SendCancelWaitReq(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    if not GetPlayer() or not GetPlayer().GetSession():
        return

    CNtlPacket packet(len(sCU_CONNECT_WAIT_CANCEL_RES))
    res = packet.GetPacketData()
    res.wOpCode = CU_CONNECT_WAIT_CANCEL_RES
    res.wResultCode = CHARACTER_SUCCESS
    packet.SetPacketLen( len(sCU_CONNECT_WAIT_CANCEL_RES) )
    g_pApp.Send(GetHandle(), packet)

    GetPlayer().SetServerChannelID(req.serverChannelId)

    #remove from queue
    # #ifdef USE_LOGIN_QUEUE_SYSTEM
    if GetPlayer().CheckQueue():
        GetPlayer().SetQueue(False)
        g_pQueueManager.RemoveFromQueue(GetPlayer().GetAccountID())
    # #endif


#--------------------------------------------------------------------------------------//
#		Send server list || only received when byLastServerFarmID == INVALID_SERVERFARMID
#--------------------------------------------------------------------------------------//
def SendServerListRes(self, pPacket) -> None:
    UNREFERENCED_PARAMETER(pPacket)

    if not GetPlayer() or not GetPlayer().GetSession():
        return

    GetPlayer().SetServerFarmID(INVALID_SERVERFARMID)

    # send farm info
    g_pServerInfoManager.LoadServerList(GetHandle())  #send info from all servers

    CNtlPacket packet2(len(sCU_CHARACTER_SERVERLIST_RES))
    res2 = packet2.GetPacketData()
    res2.wOpCode = CU_CHARACTER_SERVERLIST_RES
    res2.wResultCode = CHARACTER_SUCCESS
    packet2.SetPacketLen( len(sCU_CHARACTER_SERVERLIST_RES) )
    g_pApp.Send(GetHandle(), packet2)



#--------------------------------------------------------------------------------------//
#		Load Server list one || only received when byLastServerFarmID != INVALID_SERVERFARMID
#--------------------------------------------------------------------------------------//
def LoadOneServerList(self, pPacket) -> None:
    UNREFERENCED_PARAMETER(pPacket)

    if not GetPlayer() or not GetPlayer().GetSession():
        return

    # Load farm info
    LoadServerFarmInfo()  # load server info from byLastServerFarmID

    CNtlPacket packet(len(sCU_CHARACTER_SERVERLIST_ONE_RES))
    res = packet.GetPacketData()
    res.wOpCode = CU_CHARACTER_SERVERLIST_ONE_RES
    res.wResultCode = CHARACTER_SUCCESS
    packet.SetPacketLen(len(sCU_CHARACTER_SERVERLIST_ONE_RES))
    g_pApp.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		Load Server Channel info
#--------------------------------------------------------------------------------------//
def LoadServerChannelInfo(self) -> None:
    byCount = 0

    CNtlPacket packet(len(sCU_SERVER_CHANNEL_INFO))
    res = packet.GetPacketData()
    res.wOpCode = CU_SERVER_CHANNEL_INFO

    pFarm = g_pServerInfoManager.GetServerFarmInfo(GetPlayer().GetServerFarmID())
    if pFarm:
        #	printf("Channels found %u \n", pFarm->mapGameServerChannelInfo.size());
        for d in :map<SERVERCHANNELID, sSERVER_CHANNEL_INFO*>.iterator it = pFarm.mapGameServerChannelInfo.begin(); it != pFarm.mapGameServerChannelInfo.end(); it += 1:
            pChannel = it.second
            if pChannel and pChannel.bIsVisible:
                #		printf("LoadServerChannelInfo: server %u channel %u \n", pChannel->serverFarmId, pChannel->byServerChannelIndex);
                res.serverChannelInfo[byCount].serverFarmId = pChannel.serverFarmId
                res.serverChannelInfo[byCount].byServerChannelIndex = pChannel.byServerChannelIndex
                res.serverChannelInfo[byCount].dwLoad = DWORD(pChannel.dwLoad / pChannel.dwMaxLoad * 100.)
                res.serverChannelInfo[byCount].bIsVisible = pChannel.bIsVisible
                res.serverChannelInfo[byCount].dwMaxLoad = 100
                res.serverChannelInfo[byCount].byServerStatus = pChannel.byServerStatus
                res.serverChannelInfo[byCount].bIsScrambleChannel = pChannel.bIsScrambleChannel
                memcpy(res.serverChannelInfo[byCount].sChannelBuff, pChannel.sChannelBuff, len(_CHANNEL_BUFF))
                res.serverChannelInfo[byCount].bUnknown = pChannel.bUnknown
                byCount += 1

    res.byCount = byCount
    packet.SetPacketLen(len(sCU_SERVER_CHANNEL_INFO))
    g_pApp.Send(GetHandle(), packet)


#--------------------------------------------------------------------------------------//
#		Send farm server info from current server
#--------------------------------------------------------------------------------------//
def LoadServerFarmInfo(self) -> None:
    if GetPlayer().GetServerFarmID() == INVALID_SERVERFARMID:
        g_pServerInfoManager.LoadServerList(GetHandle())

        ERR_LOG(LOG_USER, "GetPlayer()->GetServerFarmID() == INVALID_SERVERFARMID. Load all server info..")
        return

    pFarm = g_pServerInfoManager.GetServerFarmInfo(GetPlayer().GetServerFarmID())
    if pFarm:
        CNtlPacket packet(len(sCU_SERVER_FARM_INFO))
        res = packet.GetPacketData()
        res.wOpCode = CU_SERVER_FARM_INFO
        res.serverFarmInfo.serverFarmId = pFarm.serverFarmId
        wcscpy_s(res.serverFarmInfo.wszGameServerFarmName, NTL_MAX_SIZE_SERVER_FARM_NAME_UNICODE + 1, pFarm.wszGameServerFarmName)
        res.serverFarmInfo.byServerStatus = pFarm.byServerStatus
        res.serverFarmInfo.dwLoad = DWORD(pFarm.dwLoad / pFarm.dwMaxLoad * 100.)
        res.serverFarmInfo.dwMaxLoad = 100
        packet.SetPacketLen(len(sCU_SERVER_FARM_INFO))
        g_pApp.Send(GetHandle(), packet)

def LoadAllServerFarmInfo(self) -> None:
    pFarm = g_pServerInfoManager.GetServerFarmInfo(GetPlayer().GetServerFarmID())
    if pFarm:
        CNtlPacket packet(len(sCU_SERVER_FARM_INFO))
        res = packet.GetPacketData()
        res.wOpCode = CU_SERVER_FARM_INFO
        res.serverFarmInfo.serverFarmId = pFarm.serverFarmId
        wcscpy_s(res.serverFarmInfo.wszGameServerFarmName, NTL_MAX_SIZE_SERVER_FARM_NAME_UNICODE + 1, pFarm.wszGameServerFarmName)
        res.serverFarmInfo.byServerStatus = pFarm.byServerStatus
        res.serverFarmInfo.dwLoad = DWORD(pFarm.dwLoad / pFarm.dwMaxLoad * 100.)
        res.serverFarmInfo.dwMaxLoad = 100
        packet.SetPacketLen(len(sCU_SERVER_FARM_INFO))
        g_pApp.Send(GetHandle(), packet)

# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/DragonballScramble.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/DragonballScramble.cpp` (638 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from .........NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from DragonballScramble import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from NtlPacketGM import *  # noqa: F403 (it is fine)
from NtlPacketGQ import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from DragonBallReturnPointTable import *  # noqa: F403 (it is fine)
from NtlRandom import *  # noqa: F403 (it is fine)
from ItemManager import *  # noqa: F403 (it is fine)
from ItemDrop import *  # noqa: F403 (it is fine)


def __init__(self):
    m_dwNextUpdateTick = GetTickCount()

    Init()

    m_timeEnd = INVALID_DBOTIME  #dont do this inside init or scramble will restart automatic after it ends within 2 hours


def __del__(self):
    Destroy()


def Init(self) -> None:
    m_bOnOff = False
    m_timeStart = INVALID_DBOTIME

    memset(m_arrBalls, None, len(m_arrBalls))
    m_mapPlayers.clear()


def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this


def Create(self) -> None:
    pass  # TODO(snake): port the rest of this


def TickProcess(self, dwTick) -> None:
    app = g_pApp

    if dwTick < m_dwNextUpdateTick:
        return

    curTime = app.GetTime()

    if m_bOnOff == False:
        if m_timeEnd > curTime:  #to avoid that scramble will start again once it has end very fast
            return

        timeStruct = []
        localtime_s(timeStruct, curTime)

        if timeStruct.tm_wday == 1 and (timeStruct.tm_hour == 12 or timeStruct.tm_hour == 13):  #check if its monday 12, 13 o clock
            m_timeStart = curTime

            timeEndStruct = timeStruct
            timeEndStruct.tm_sec = 0
            timeEndStruct.tm_min = 0
            timeEndStruct.tm_hour = 14

            m_timeEnd = mktime(timeEndStruct)

            StartEvent(False)
        elif timeStruct.tm_wday == 3 and (timeStruct.tm_hour == 0 or timeStruct.tm_hour == 1):  #check if its wednesday 0, 1 o clock
            m_timeStart = curTime

            timeEndStruct = timeStruct
            timeEndStruct.tm_sec = 0
            timeEndStruct.tm_min = 0
            timeEndStruct.tm_hour = 2

            m_timeEnd = mktime(timeEndStruct)

            StartEvent(False)
        elif timeStruct.tm_wday == 5 and (timeStruct.tm_hour == 20 or timeStruct.tm_hour == 21):  #check if its friday 20, 21 o clock
            m_timeStart = curTime

            timeEndStruct = timeStruct
            timeEndStruct.tm_sec = 0
            timeEndStruct.tm_min = 0
            timeEndStruct.tm_hour = 22

            m_timeEnd = mktime(timeEndStruct)

            StartEvent(False)
    else:
        if curTime >= m_timeEnd:
            EndEvent()
        else:
            SendDragonballLocation()

    m_dwNextUpdateTick = dwTick + 2000  #update again in 2 seconds


def StartEvent(self, bStartByCommand=True*/) -> None:
    if bStartByCommand:
        if m_bOnOff:
            return

        app = g_pApp

        m_timeStart = app.GetTime()
        m_timeEnd = m_timeStart + 7200

    m_bOnOff = True

    # -- Spawn the balls
    for i in range(0, NTL_ITEM_MAX_DRAGONBALL):
        m_arrBalls[i].bOnGround = True
        m_arrBalls[i].hOwner = INVALID_HOBJECT

        pTbldat = g_pTableContainer.GetDragonBallReturnPointTable().FindData(RandomRange(1, g_pTableContainer.GetDragonBallReturnPointTable().GetNumberOfTables()))

        m_arrBalls[i].vLoc.x = pTbldat.fField_X
        m_arrBalls[i].vLoc.y = pTbldat.fField_Y
        m_arrBalls[i].vLoc.z = pTbldat.fField_Z

        pBall = g_pItemManager.CreateSingleDrop(100., 200041 + i)
        if pBall:
            pBall.AddToGround(1, m_arrBalls[i].vLoc)

            m_arrBalls[i].hHandle = pBall.GetID()
            m_arrBalls[i].tblidx = pBall.GetTblidx()
        else:
            ERR_LOG(LOG_GENERAL, "FAILED TO CREATE DRAGONBALL SCRAMBLE DROP. TBLIDX %u", 200041 + i)

    ERR_LOG(LOG_GENERAL, "<Dragonball Scramble Event> Start %I64u, End %I64u, Duration in seconds %I64u", m_timeStart, m_timeEnd, m_timeEnd - m_timeStart)

    CNtlPacket packet(len(sGU_DRAGONBALL_SCRAMBLE_SEASON_STATE_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_DRAGONBALL_SCRAMBLE_SEASON_STATE_NFY
    res.bIsTypeChange = True
    res.wSeasonState = eSTART
    g_pObjectManager.SendPacketToAll(packet)

    wMsg = NTL_W("Dragonball Scramble Event Started!")

    app = g_pApp

    CNtlPacket packetGM(len(sGM_DRAGONBALL_SCRAMBLE_SEASON_STATE_NFY))
    resGM = packetGM.GetPacketData()
    resGM.wOpCode = GM_DRAGONBALL_SCRAMBLE_SEASON_STATE_NFY
    resGM.serverChannelID = app.m_config.byChannel
    resGM.serverFarmID = app.m_config.byServerID
    resGM.wSeasonState = eSTART
    app.SendTo(app.GetMasterServerSession(), packetGM)

    CNtlPacket packetGQ(len(sGQ_DRAGONBALL_SCRAMBLE_NFY))
    resGQ = packetGQ.GetPacketData()
    resGQ.wOpCode = GQ_DRAGONBALL_SCRAMBLE_NFY
    resGQ.bStart = True
    app.SendTo(app.GetQueryServerSession(), packetGQ)


def EndEvent(self, bForce=False*/) -> None:
    if m_bOnOff == False and bForce == False:
        return


    ERR_LOG(LOG_GENERAL, "<Dragonball Scramble Event> End.")


    CNtlPacket packet(len(sGU_DRAGONBALL_SCRAMBLE_SEASON_STATE_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_DRAGONBALL_SCRAMBLE_SEASON_STATE_NFY
    res.bIsTypeChange = True
    res.wSeasonState = eEND
    g_pObjectManager.SendPacketToAll(packet)

    app = g_pApp


    CNtlPacket packetGM(len(sGM_DRAGONBALL_SCRAMBLE_SEASON_STATE_NFY))
    resGM = packetGM.GetPacketData()
    resGM.wOpCode = GM_DRAGONBALL_SCRAMBLE_SEASON_STATE_NFY
    resGM.serverChannelID = app.m_config.byChannel
    resGM.serverFarmID = app.m_config.byServerID
    resGM.wSeasonState = eEND
    app.SendTo(app.GetMasterServerSession(), packetGM)

    CNtlPacket packetGQ(len(sGQ_DRAGONBALL_SCRAMBLE_NFY))
    resGQ = packetGQ.GetPacketData()
    resGQ.wOpCode = GQ_DRAGONBALL_SCRAMBLE_NFY
    resGQ.bStart = False
    app.SendTo(app.GetQueryServerSession(), packetGQ)

    # ---

    for i in range(0, NTL_ITEM_MAX_DRAGONBALL):
        if m_arrBalls[i].hOwner != INVALID_HOBJECT:
            pPlayer = g_pObjectManager.GetPC(m_arrBalls[i].hOwner)
            if pPlayer:
                pPlayer.SetDragonballScrambleBallFlag(0)

                pItem = pPlayer.GetPlayerItemContainer().GetItem(m_arrBalls[i].hHandle)
                if pItem:
                    pItem.SetCount(0, False, True)
                else:
                    ERR_LOG(LOG_GENERAL, "DRAGONBALL-SCRAMBLE: COULD NOT DELETE BALL FROM PLAYER")

            m_arrBalls[i].hOwner = INVALID_HOBJECT
        else:
            pBall = g_pItemManager.FindDrop(m_arrBalls[i].hHandle)
            if pBall:
                g_pItemManager.DestroyItemDropOverTime(pBall)
            else:
                ERR_LOG(LOG_GENERAL, "DRAGONBALL-SCRAMBLE: COULD NOT FIND BALL ON GROUND !")

    # -- remove scramble flag from everyone

    for d in :map<CHARACTERID, HOBJECT>.iterator it = m_mapPlayers.begin(); it != m_mapPlayers.end(); it += 1:
        pPlayer = g_pObjectManager.GetPC(it.second)
        if pPlayer:
            pPlayer.SetDragonballScramble(False)
            pPlayer.SetDragonballScrambleBallFlag(0)

    # -- Init everything

    Init()

def EndEventNfy(self) -> None:
    if m_bOnOff == False:
        return

    CNtlPacket packet(len(sGU_DRAGONBALL_SCRAMBLE_SEASON_STATE_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_DRAGONBALL_SCRAMBLE_SEASON_STATE_NFY
    res.bIsTypeChange = True
    res.wSeasonState = eEND
    g_pObjectManager.SendPacketToAll(packet)

    for d in :map<CHARACTERID, HOBJECT>.iterator it = m_mapPlayers.begin(); it != m_mapPlayers.end(); it += 1:
        pPlayer = g_pObjectManager.GetPC(it.second)
        if pPlayer:
            pPlayer.SetDragonballScramble(False)
            pPlayer.SetDragonballScrambleBallFlag(0)

    Init()

def RequestJoin(self, pPlayer) -> None:
    wResultCode = SCRAMBLE_CANNOT_NO_SEASON

    if m_bOnOff == True:
        if pPlayer.GetLevel() < DBO_DRAGONBALL_SCRAMBLE_JOIN_LEVEL:
            wResultCode = SCRAMBLE_CANNOT_JOIN_LEVEL_IS_TOO_LOW
        elif pPlayer.GetCurWorld() == None:
            wResultCode = GAME_WORLD_NOT_FOUND  #to do
        elif pPlayer.GetWorldID() != 1:  #1 = main world
            wResultCode = GAME_FAIL
        elif pPlayer.GetCurWorld().GetRuleType() == GAMERULE_TIMEQUEST:
            wResultCode = SCRAMBLE_CANNOT_JOIN_WHILE_TMQ
        elif pPlayer.GetCurWorld().GetRuleType() == GAMERULE_RANKBATTLE or pPlayer.GetRankBattleRegisterObject() != INVALID_HOBJECT:
            wResultCode = SCRAMBLE_CANNOT_JOIN_WHILE_RANKBATTLE
        elif pPlayer.GetCurWorld().GetRuleType() == GAMERULE_DOJO:
            wResultCode = SCRAMBLE_CANNOT_JOIN_WHILE_DOJO
        elif pPlayer.GetCurWorld().GetRuleType() >= GAMERULE_MINORMATCH and pPlayer.GetCurWorld().GetRuleType() <= GAMERULE_TEINKAICHIBUDOKAI:
            wResultCode = SCRAMBLE_CANNOT_JOIN_WHILE_TENKAICHIBUDOKAI
        elif pPlayer.GetFreeBattleID() != INVALID_DWORD:
            wResultCode = SCRAMBLE_CANNOT_JOIN_WHILE_FREEBATTLE
        elif pPlayer.GetAirState() == AIR_STATE_ON:
            wResultCode = GAME_COMMON_CANT_DO_THAT_IN_AIR_MODE_STATE
        elif pPlayer.GetBusID() != INVALID_HOBJECT:
            wResultCode = SCRAMBLE_CANNOT_RIDE_BUS_WHILE_JOINED
        elif pPlayer.GetAspectStateId() == ASPECTSTATE_VEHICLE:
            wResultCode = GAME_CHAR_IS_WRONG_STATE
        elif m_mapPlayers.find(pPlayer.GetCharID()) != m_mapPlayers.end() or pPlayer.GetDragonballScramble():
            wResultCode = GAME_GAMERULE_REG_ALREADY_JOINED_DOJO_SCRAMBLE
        else:
            wResultCode = GAME_SUCCESS

    CNtlPacket packet(len(sGU_DRAGONBALL_SCRAMBLE_JOIN_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_DRAGONBALL_SCRAMBLE_JOIN_RES
    res.wResultCode = wResultCode
    pPlayer.SendPacket(packet)

    if wResultCode == GAME_SUCCESS:
        pPlayer.SetDragonballScramble(True)

        m_mapPlayers.insert(

        #NFY everyone around (including the player). Players who are in range already will not receive the flag through the pc brief.
        CNtlPacket packetNfy(len(sGU_DRAGONBALL_SCRAMBLE_JOIN_NFY))
        res2 = packetNfy.GetPacketData()
        res2.wOpCode = GU_DRAGONBALL_SCRAMBLE_JOIN_NFY
        res2.handle = pPlayer.GetID()
        pPlayer.Broadcast(packetNfy)

        CNtlPacket packet3(len(sGU_DRAGONBALL_SCRAMBLE_SEASON_STATE_NFY))
        res3 = packet3.GetPacketData()
        res3.wOpCode = GU_DRAGONBALL_SCRAMBLE_SEASON_STATE_NFY
        res3.bIsTypeChange = True
        res3.wSeasonState = eREFRESH
        pPlayer.SendPacket(packet3)

        SendDragonballLocation(pPlayer)

        pPlayer.GetCharAtt().CalculateAll()

def RequestBallLoc(self, pPlayer, bEnable) -> None:
    wResultCode = GAME_SUCCESS

    if m_bOnOff == True:
        if pPlayer.GetDragonballScramble() == False:
            wResultCode = GAME_GAMERULE_REG_ALREADY_JOINED_DOJO_SCRAMBLE
    else:
        wResultCode = SCRAMBLE_CANNOT_NO_SEASON

    if wResultCode == GAME_SUCCESS:
        SendDragonballLocation(pPlayer)

    CNtlPacket packet(len(sGU_DRAGONBALL_SCRAMBLE_BALL_LOC_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_DRAGONBALL_SCRAMBLE_BALL_LOC_RES
    res.wResultCode = wResultCode
    res.bEnable = bEnable
    pPlayer.SendPacket(packet)

def SpawnBall(self, pPlayer, bFaint=False*/, bLogout=False*/) -> None:
    if bLogout:
        m_mapPlayers.erase(pPlayer.GetCharID())

    if pPlayer.GetDragonballScrambleBallFlag() == 0:
        return

    CNtlPacket packetNfy(len(sGU_DRAGONBALL_SCRAMBLE_HAS_BALL_NFY))
    res = packetNfy.GetPacketData()
    res.wOpCode = GU_DRAGONBALL_SCRAMBLE_HAS_BALL_NFY
    res.handle = pPlayer.GetID()
    res.byHasDragonBallFlag = 0
    BroadCast(packetNfy)

    pPlayer.SetDragonballScrambleBallFlag(0)

    for i in range(0, NTL_ITEM_MAX_DRAGONBALL):
        if pPlayer.GetID() == m_arrBalls[i].hOwner:
            pItem = pPlayer.GetPlayerItemContainer().GetItem(m_arrBalls[i].hHandle)
            if pItem and pItem.IsLocked() == False:
                pItem.SetCount(0, False, True)

                m_arrBalls[i].hOwner = INVALID_HOBJECT

                if bFaint == False:
                    pTbldat = g_pTableContainer.GetDragonBallReturnPointTable().FindData(RandomRange(1, g_pTableContainer.GetDragonBallReturnPointTable().GetNumberOfTables()))

                    m_arrBalls[i].vLoc.x = pTbldat.fField_X
                    m_arrBalls[i].vLoc.y = pTbldat.fField_Y
                    m_arrBalls[i].vLoc.z = pTbldat.fField_Z
                else:
                    pPlayer.GetCurLoc().CopyTo(m_arrBalls[i].vLoc)

                    m_arrBalls[i].vLoc.x += 5.

                pBall = g_pItemManager.CreateSingleDrop(100., 200041 + i)
                if pBall:
                    m_arrBalls[i].bOnGround = True

                    pBall.AddToGround(1, m_arrBalls[i].vLoc)

                    m_arrBalls[i].hHandle = pBall.GetID()
                else:
                    ERR_LOG(LOG_GENERAL, "FAILED TO CREATE DRAGONBALL SCRAMBLE DROP. TBLIDX %u", 200041 + i)

def PickUpBall(self, pPlayer, hHandle, tblidx) -> None:
    for i in range(0, NTL_ITEM_MAX_DRAGONBALL):
        ball = m_arrBalls[i]

        if ball.bOnGround == True and ball.tblidx == tblidx:
            ball.bOnGround = False
            ball.hHandle = hHandle
            ball.hOwner = pPlayer.GetID()

            #printf("MAKE_BIT_FLAG(tblidx(%u) - 200040 - 1): %u \n", tblidx, MAKE_BIT_FLAG(tblidx - 200040 - 1));
            pPlayer.SetDragonballScrambleBallFlag(pPlayer.GetDragonballScrambleBallFlag() + MAKE_BIT_FLAG(tblidx - 200040 - 1))

            CNtlPacket packetNfy(len(sGU_DRAGONBALL_SCRAMBLE_HAS_BALL_NFY))
            res = packetNfy.GetPacketData()
            res.wOpCode = GU_DRAGONBALL_SCRAMBLE_HAS_BALL_NFY
            res.handle = pPlayer.GetID()
            res.byHasDragonBallFlag = pPlayer.GetDragonballScrambleBallFlag()
            BroadCast(packetNfy)

            break


def ThrowBall(self, pPlayer, pItem) -> "bool":
    if m_bOnOff == False or pItem.IsLocked():
        return False

    for i in range(0, NTL_ITEM_MAX_DRAGONBALL):
        ball = m_arrBalls[i]

        if ball.bOnGround or ball.hOwner != pPlayer.GetID() or ball.hHandle != pItem.GetID():
            continue

        pItem.SetCount(0, False, True)

        ball.hOwner = INVALID_HOBJECT

        pPlayer.GetCurLoc().CopyTo(ball.vLoc)
        ball.vLoc.x += 1.

        pBall = g_pItemManager.CreateSingleDrop(100., DBO_BATTLE_DRAGONBALL_FIRST_TBLIDX + i)
        if pBall:
            ball.bOnGround = True

            pBall.AddToGround(1, ball.vLoc)

            ball.hHandle = pBall.GetID()
        else:
            ERR_LOG(LOG_GENERAL, "FAILED TO CREATE DRAGONBALL SCRAMBLE DROP. TBLIDX %u", DBO_BATTLE_DRAGONBALL_FIRST_TBLIDX + i)

        pPlayer.SetDragonballScrambleBallFlag((pPlayer.GetDragonballScrambleBallFlag() & ~MAKE_BIT_FLAG(i)))

        CNtlPacket packetNfy(len(sGU_DRAGONBALL_SCRAMBLE_HAS_BALL_NFY))
        res = packetNfy.GetPacketData()
        res.wOpCode = GU_DRAGONBALL_SCRAMBLE_HAS_BALL_NFY
        res.handle = pPlayer.GetID()
        res.byHasDragonBallFlag = pPlayer.GetDragonballScrambleBallFlag()
        BroadCast(packetNfy)

        return True

    return False


def BroadCast(self, pPacket) -> None:
    for d in :map<CHARACTERID, HOBJECT>.iterator it = m_mapPlayers.begin(); it != m_mapPlayers.end(); it += 1:
        pPlayer = g_pObjectManager.GetPC(it.second)
        if pPlayer and pPlayer.IsInitialized():
            pPlayer.SendPacket(pPacket)

def SendDragonballLocation(self, pPlayer=None*/) -> None:
    CNtlPacket packetNfy(len(sGU_DRAGONBALL_SCRAMBLE_BALL_LOC_UPDATE_NFY))
    res = packetNfy.GetPacketData()
    res.wOpCode = GU_DRAGONBALL_SCRAMBLE_BALL_LOC_UPDATE_NFY

    for i in range(0, NTL_ITEM_MAX_DRAGONBALL):
        balls = m_arrBalls[i]

        if balls.bOnGround:
            NtlLocationCompress(res.vBallLoc[i], balls.vLoc.x, balls.vLoc.y, balls.vLoc.z)
        else:
            pBallOwner = g_pObjectManager.GetPC(balls.hOwner)
            if pBallOwner:
                NtlLocationCompress(res.vBallLoc[i], pBallOwner.GetCurLoc().x, pBallOwner.GetCurLoc().y, pBallOwner.GetCurLoc().z)
            else:
                ERR_LOG(LOG_GENERAL, "DRAGONBALL-SCRAMBLE: FATAL ERROR! Player does not exist anymore.")

    if pPlayer == None:
        BroadCast(packetNfy)
    else:
        pPlayer.SendPacket(packetNfy)


def LoadEvent(self, pChar) -> None:
    if m_bOnOff == False:
        return

    CNtlPacket packet(len(sGU_DRAGONBALL_SCRAMBLE_SEASON_STATE_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_DRAGONBALL_SCRAMBLE_SEASON_STATE_NFY
    res.bIsTypeChange = False  #if true = window will pop up. Otherwise no window
    res.wSeasonState = eSTART
    pChar.SendPacket(packet)

def RefreshEvent(self, pChar) -> None:
    if m_bOnOff == False:  #joined on another channel or the event ended while we were away
        pChar.SetDragonballScramble(False)
        pChar.SetDragonballScrambleBallFlag(0)
        pChar.GetCharAtt().CalculateAll()
        return

    CNtlPacket packet(len(sGU_DRAGONBALL_SCRAMBLE_SEASON_STATE_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_DRAGONBALL_SCRAMBLE_SEASON_STATE_NFY
    res.bIsTypeChange = False  #if true = window will pop up. Otherwise no window
    res.wSeasonState = eSTART
    pChar.SendPacket(packet)

    CNtlPacket packet2(len(sGU_DRAGONBALL_SCRAMBLE_SEASON_STATE_NFY))
    res2 = packet2.GetPacketData()
    res2.wOpCode = GU_DRAGONBALL_SCRAMBLE_SEASON_STATE_NFY
    res2.bIsTypeChange = True  #if true = window will pop up. Otherwise no window
    res2.wSeasonState = eREFRESH
    pChar.SendPacket(packet2)

    m_mapPlayers[pChar.GetCharID()] = pChar.GetID()  #handle changes after relog

    SendDragonballLocation(pChar)

def GetRemainingTime(self) -> "DBOTIME":
    if m_bOnOff == False:
        return 0

    curTime = (g_pApp).GetTime()

    return (m_timeEnd > curTime) ? m_timeEnd - curTime : 0

def GetBallsOnGroundCount(self) -> "BYTE":
    byCount = 0

    for i in range(0, NTL_ITEM_MAX_DRAGONBALL):
        if m_arrBalls[i].bOnGround:
            byCount += 1

    return byCount

# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/Lobby.py

Python module, lovingly hand-ported from `DboClient/Client/Main/Lobby.cpp` (238 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from Lobby import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

def __init__(self):
    super().__init__()  # was a C++ initializer list: hServer(INVALID_SERVERFARMID)
    ,eServerState(DBO_SERVER_STATUS_UP)
,bySelectedChannelIndex(INVALID_BYTE)
,m_bySelectedCharacterIndex(INVALID_BYTE)
,byCharacterCount(0)
,byChannelCount(0)
,bSuccess_Loaded_Last_Used_Character(False)
,bLoadedLastCharacter(False)
    ZeroMemory(awcServerName, len(awcServerName))

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CLobby::Create" )

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CLobby::Destroy")

    NTL_RETURNVOID()

def SetServerInfo(self, pServerInfo) -> "VOID":
    if not pServerInfo:
        DBO_FAIL("Null pointer of server infomation")
        return

    hServer = pServerInfo.serverFarmId
    eServerState = pServerInfo.byServerStatus
    uiUseRate = pServerInfo.dwLoad
    memset(awcServerName, 0, len(awcServerName))

    if pServerInfo.wszGameServerFarmName:
        wcscpy_s(awcServerName, NTL_MAX_SIZE_SERVER_FARM_NAME_UNICODE + 1, pServerInfo.wszGameServerFarmName)

def RefreshServerInfo(self, eStatus, uiUseRate) -> "VOID":
    self.eServerState = eStatus
    self.uiUseRate = uiUseRate

def SetChannelInfo(self, byCount, pChannelInfo) -> "VOID":
    if not pChannelInfo:
        DBO_FAIL("Null pointer of channel infomation")
        return

    if NTL_MAX_SERVER_CHANNEL_COUNT_IN_SERVER_FARM < byCount:
        DBO_FAIL("Too many channel infomation : " << byCount)
        return

    byChannelCount = byCount
    memcpy(atChannel, pChannelInfo, len(sDBO_GAME_SERVER_CHANNEL_INFO) * byChannelCount)

def SetCharacterInfo(self, byCount, pPC_SUMMARY) -> "VOID":
    if not pPC_SUMMARY:
        DBO_FAIL("Null pointer of character infomation")
        return

    if NTL_MAX_COUNT_USER_CHAR_SLOT < byCount:
        DBO_FAIL("Too many character infomation : " << byCount)
        return

    byCharacterCount = byCount

    for i in range(0, byCharacterCount):
        memcpy(atLobbyCharacter[i].tSummary, pPC_SUMMARY[i], len(sPC_SUMMARY))

def SetDeletingCharcterInfo(self, pDELETE_WAIT_CHARACTER_INFO) -> "VOID":
    if not pDELETE_WAIT_CHARACTER_INFO:
        DBO_FAIL("Null pointer of deleting character infomation")
        return

    #for( RwUInt8 i = 0 ; i < NTL_MAX_COUNT_USER_CHAR_SLOT ; ++i )
    if True:  # scoped block (python does not have those, so here is an if)
        for k in range(0, byCharacterCount):
            if atLobbyCharacter[k].tSummary.charId == pDELETE_WAIT_CHARACTER_INFO[k].charId:
                fTime_util_Deletion = (pDELETE_WAIT_CHARACTER_INFO[k].dwRemainTick) / 1000.

                atLobbyCharacter[k].bReservatedDelete = True
                atLobbyCharacter[k].fTime_util_Deletion = fTime_util_Deletion

def AddCharacter(self, pSummary) -> "RwBool":
    if not pSummary:
        return False

    if byCharacterCount >= NTL_MAX_COUNT_USER_CHAR_SLOT:
        return False


    memcpy(atLobbyCharacter[byCharacterCount].tSummary, pSummary, len(sPC_SUMMARY))
    atLobbyCharacter[byCharacterCount].bReservatedDelete = False
    atLobbyCharacter[byCharacterCount].fTime_util_Deletion = 0.

    byCharacterCount += 1

    return True

def RemoveCharacter(self, charID) -> "RwUInt8":
    if INVALID_CHARACTERID == charID:
        return INVALID_BYTE

    byDeletedIndex = INVALID_BYTE

    for i in range(0, NTL_MAX_COUNT_USER_CHAR_SLOT):
        if INVALID_BYTE != byDeletedIndex and i > 0:
            memcpy(atLobbyCharacter[i-1].tSummary, atLobbyCharacter[i].tSummary, len(sPC_SUMMARY))
            atLobbyCharacter[i-1].bReservatedDelete = atLobbyCharacter[i].bReservatedDelete
            atLobbyCharacter[i-1].fTime_util_Deletion = atLobbyCharacter[i].fTime_util_Deletion

        if atLobbyCharacter[i].tSummary.charId == charID:
            byDeletedIndex = i
            byCharacterCount -= 1


    if INVALID_BYTE == byDeletedIndex:
        return INVALID_BYTE

    # 마직막 슬롯은 항상 비운다
    atLobbyCharacter[NTL_MAX_COUNT_USER_CHAR_SLOT-1].tSummary.charId = INVALID_CHARACTERID

    return byDeletedIndex

def SetReserveDeleteCharacter(self, charID, fTime_util_Deletion) -> "VOID":
    for i in range(0, byCharacterCount):
        if atLobbyCharacter[i].tSummary.charId == charID:
            atLobbyCharacter[i].bReservatedDelete = True
            atLobbyCharacter[i].fTime_util_Deletion = fTime_util_Deletion
            return

def CancelDeleteCharacter(self, charID) -> "VOID":
    for i in range(0, byCharacterCount):
        if atLobbyCharacter[i].tSummary.charId == charID:
            atLobbyCharacter[i].bReservatedDelete = False
            atLobbyCharacter[i].fTime_util_Deletion = 0.
            return

def Rename(self, charID, pwcName) -> "VOID":
    if not pwcName:
        return

    for i in range(0, byCharacterCount):
        if atLobbyCharacter[i].tSummary.charId == charID:
            uiNameLength = wcslen(pwcName)

            if NTL_MAX_SIZE_CHAR_NAME < uiNameLength:
                uiNameLength = NTL_MAX_SIZE_CHAR_NAME

            atLobbyCharacter[i].tSummary.bNeedNameChange = False
            memcpy(atLobbyCharacter[i].tSummary.awchName, pwcName, len(WCHAR)*uiNameLength)
            return

def GetCharacter(self, charID) -> "sLOBBY_CHARACTER":
    if INVALID_CHARACTERID == charID:
        return None

    for i in range(0, byCharacterCount):
        if atLobbyCharacter[i].tSummary.charId == charID:
            return &(atLobbyCharacter[i])

    return None

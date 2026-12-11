# -*- coding: utf-8 -*-
"""
DboServer/Server/CharServer/Player.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/CharServer/Player.h` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __PLAYER___  (preprocessor? i barely know her)
__PLAYER___ = True


from NtlCharacter import *  # noqa: F403 (it is fine)
from CallBack import *  # noqa: F403 (it is fine)


CClientSession = object  # forward declaration (python: "what is a forward declaration")

class CPlayer:

    # public:  (we are all consenting adults here)

    def __init__(self, accountId, pSession): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def SetSession(self, pSession) -> None:
        m_pSession = pSession
    def GetSession(self) -> "CClientSession":
        return m_pSession

    def SetSessionHandle(self, handle) -> None:
        m_hSession = handle
    def GetSessionHandle(self) -> "HSESSION":
        return m_hSession

    def GetAccountID(self) -> "ACCOUNTID":
        return m_accountId

    def SetServerFarmID(self, id) -> None:
        m_serverFarmID = id
    def GetServerFarmID(self) -> "SERVERFARMID":
        return m_serverFarmID

    def SetServerChannelID(self, id) -> None:
        m_serverChannelID = id
    def GetServerChannelID(self) -> "SERVERCHANNELID":
        return m_serverChannelID

    def IsServerChanged(self) -> "bool":
        return m_bIsServerChanged
    def SetServerChanged(self, bFlag) -> None:
        m_bIsServerChanged = bFlag

    def CheckQueue(self) -> "bool":
        return m_bIsQueue
    def SetQueue(self, b) -> None:
        m_bIsQueue = b

    def SetCharSelect(self, id) -> None:
        m_characterSelectId = id
    def GetCharSelect(self) -> "CHARACTERID":
        return m_characterSelectId

    def IsGM(self) -> "bool":
        return m_bIsGM
    def SetGM(self, bFlag) -> None:
        m_bIsGM = bFlag

    def GetCharCount(self) -> "BYTE":
        return m_byCharCount


    # public:  (we are all consenting adults here)

    def LoadCharactersFromDB(self) -> None: ...

    def LoadFromDBProc(self, results, accountID) -> None: ...
    def LoadFromDBProcSecond(self, results, accountID) -> None: ...
    def LoadFromDBProcEnd(self, results, accountID) -> None: ...

    def SetCharDeleted(self, charId, DelTime) -> None: ...
    def UnsetCharDeleted(self, charId) -> None: ...

    def SetNewCharName(self, charId, wchCharName) -> None: ...

    def IsCharsLoaded(self) -> "bool":
        return m_bIsCharLoaded

    def DisableLoadCharInfo(self, bFlag) -> None:
        m_bIsStartCharLoading = bFlag
    def IsCharLoadRequestPossible(self) -> "bool":
        return m_bIsStartCharLoading

    def LoadFromCache(self) -> None: ...

    def HasCharacter(self, charId) -> "bool": ...
    def HasDelPendingCharacter(self, charId) -> "bool": ...

    def AddCharacter(self, pSummary) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_accountId: "ACCOUNTID" = None

    self.m_pSession: "CClientSession" = None
    self.m_hSession: "HSESSION" = None

    self.m_serverFarmID: "SERVERFARMID" = None
    self.m_serverChannelID: "SERVERCHANNELID" = None
    self.m_bIsServerChanged: "bool" = None

    self.m_bIsQueue: "bool" = None

    self.m_characterSelectId: "CHARACTERID" = None

    self.m_byPremiumSlotCount: "BYTE" = None

    self.m_bIsGM: "bool" = None

    self.m_bIsStartCharLoading: "bool" = None
    self.m_bIsCharLoaded: "bool" = None

    self.m_byCharCount: "BYTE" = None
    self.m_asDelData = [None] * NTL_MAX_COUNT_USER_CHAR_SLOT  # was sDELETE_WAIT_CHARACTER_INFO[NTL_MAX_COUNT_USER_CHAR_SLOT]
    self.m_sPcData = [None] * NTL_MAX_COUNT_USER_CHAR_SLOT  # was sPC_SUMMARY[NTL_MAX_COUNT_USER_CHAR_SLOT]



    #async delete
    # public:  (we are all consenting adults here)

    def DecreaseDeleteTime(self, dwTickCount) -> "bool": ...

    # private:  (we are all consenting adults here)

    self.m_dwDeleteTime: "DWORD" = None


# #endif

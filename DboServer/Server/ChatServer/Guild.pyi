# -*- coding: utf-8 -*-
"""
DboServer/Server/ChatServer/Guild.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/ChatServer/Guild.h` (116 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_GUILD___  (preprocessor? i barely know her)
__SERVER_GUILD___ = True

from NtlGuild import *  # noqa: F403 (it is fine)
import map  # surely this is on PyPI

CPlayer = object  # forward declaration (python: "what is a forward declaration")
CNtlPacket = object  # forward declaration (python: "what is a forward declaration")
CDojo = object  # forward declaration (python: "what is a forward declaration")

class CGuild:

    # public:  (we are all consenting adults here)

    def __init__(self, info): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def InsertOnlineMember(self, charId, pPlayer) -> None: ...
    def EraseOnlineMember(self, charId) -> None: ...

    def GetMemberInfo(self, charID) -> "sDBO_GUILD_MEMBER_INFO": ...
    def GetMemberInfo(self, wchCharName) -> "sDBO_GUILD_MEMBER_INFO": ...
    def AddMemberInfo(self, pMemberInfo) -> None: ...
    def DelMemberInfo(self, charID) -> None: ...

    def AddMemberInfo(self, rMemberData) -> None: ...

    def SetGuildFunctionFlag(self, qwGuildFunctionFlag) -> None: ...

    def AddSecondGuildMaster(self, charId) -> None: ...
    def RemoveSecondGuildMaster(self, charId) -> None: ...

    # private:  (we are all consenting adults here)

    self.guildInfo: "sDBO_GUILD_DATA" = None

    MEMBER_MAP = dict
    self.mapMembers: "MEMBER_MAP" = None

    dict m_mapMemberInfo

    self.m_pkDojo: "CDojo" = None

    self.m_dojoTblidxWarRequest: "TBLIDX" = None

    self.m_GuildBankUser: "CHARACTERID" = None

    # public:  (we are all consenting adults here)

    def GetDojo(self) -> "CDojo":
        return m_pkDojo

    def GetInfo(self) -> "sDBO_GUILD_DATA":
        return &guildInfo

    def UpdateNotice(self, wchName, wchNotice) -> None: ...

    def Broadcast(self, pPacket, exceptId=INVALID_CHARACTERID) -> None: ...

    def SetMember(self, bOnline, player) -> None: ...

    def GetMember(self, memberId) -> "CPlayer": ...

    def UpdateMemberInfoMapName(self, charID, mapNameTblidx) -> None: ...
    def UpdateMemberInfoClass(self, charID, byNewClass) -> None: ...
    def UpdateMemberInfoLevel(self, charID, byNewLevel) -> None: ...
    def UpdateMemberInfoReputation(self, charID, dwReputation) -> None: ...
    def UpdateMemberInfoCharName(self, charID, wchNewCharName) -> None: ...
    def UpdateMemberInfoOnline(self, charID, mapNameTblidx) -> None: ...
    def UpdateMemberInfoOffline(self, charID) -> None: ...

    def LoadGuildMembers(self, player) -> None: ...

    def IsGuildMaster(self, memberId) -> "bool": ...

    def IsSecondGuildMaster(self, memberId) -> "BYTE": ...  #return 255 if not second guild master

    def GetGuildMaster(self) -> "CHARACTERID":
        return guildInfo.guildMaster
    def SetGuildMaster(self, charId) -> None:
        guildInfo.guildMaster = charId

    def DisbandGuild(self) -> None: ...

    def GetTotalMemberCount(self) -> "DWORD":
        return m_mapMemberInfo.size()
    def GetOnlineMemberCount(self) -> "DWORD":
        return mapMembers.size()

    def CanAppointSecondMaster(self, rwResultcode, appointCharId) -> "bool": ...

    def UpdateReputation(self, dwPoints, bIsPlus) -> None: ...

    def AddFunction(self, pMaster, dwZeniCost, byFunction, bIsGuildFunction=True) -> "WORD": ...

    def CanOpenGuildBank(self, charId) -> "WORD": ...
    def CloseGuildBank(self) -> None: ...

    def IsGuildBankInUse(self) -> "bool":
        return m_GuildBankUser != INVALID_CHARACTERID
    def GetGuildBankUser(self) -> "CHARACTERID":
        return m_GuildBankUser

    def SetGuildMark(self, mark) -> None: ...

    def SetGuildName(self, wchNewName) -> None: ...
    def GetGuildName(self) -> "WCHAR":
        return guildInfo.wszName

    #DOJO
    def HasDojo(self) -> "bool":  #return false if dojo is null
        return m_pkDojo == None ? False : True
    def SetDojo(self, dojo) -> None:
        m_pkDojo = dojo

    def SetDojoTblidxWarRequest(self, idx) -> None:
        m_dojoTblidxWarRequest = idx
    def GetDojoTblidxWarRequest(self) -> "TBLIDX":
        return m_dojoTblidxWarRequest

    def FillOnlineMember(self, pCharID, rbyCount) -> None: ...



# #endif

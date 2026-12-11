# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/Guild.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/Guild.h` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSingleton import *  # noqa: F403 (it is fine)
from NtlGuild import *  # noqa: F403 (it is fine)
import map  # surely this is on PyPI

CPlayer = object  # forward declaration (python: "what is a forward declaration")
CNtlPacket = object  # forward declaration (python: "what is a forward declaration")

class CGuild:
    # public:  (we are all consenting adults here)

    def __init__(self, guildId, wszGuildName, guildMark, sDogi, qwGuildFunctionFlag): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def GetGuildID(self) -> "GUILDID":
        return m_guildId
    def GetGuildName(self) -> "WCHAR":
        return m_wszGuildName
    def GetGuildMark(self) -> "sDBO_GUILD_MARK":
        return &m_guildMark
    def GetGuildDogiData(self) -> "sDBO_DOGI_DATA":
        return &m_sDogi
    def GetGuildFunctionFlag(self) -> "QWORD":
        return m_qwGuildFunctionFlag

    def SetGuildFunctionFlag(self, qwFlag) -> None:
        m_qwGuildFunctionFlag = qwFlag
    def SetGuildName(self, wszGuildName) -> None: ...
    def SetGuildMark(self, rMark) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_guildId: "GUILDID" = None
    self.m_wszGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]
    self.m_guildMark: "sDBO_GUILD_MARK" = None
    self.m_sDogi: "sDBO_DOGI_DATA" = None
    self.m_qwGuildFunctionFlag: "QWORD" = None


class CGuildManager(CNtlSingleton<CGuildManager>):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def CreateGuild(self, guildId, wszGuildName, guildMark, sDogi, qwGuildFunctionFlag) -> None: ...

    def DestroyGuild(self, guildId) -> None: ...

    def GetGuild(self, guildId) -> "CGuild": ...

    def UpdateGuildMember(self, hHandle, guildID, bEnter) -> None: ...

    def UpdateGuildMark(self, guildId, mark) -> None: ...

    def UpdateGuildName(self, guildId, wchNewGuildName) -> None: ...

    def GuildTeleportProposal(self, pPlayer, guildId) -> None: ...

    def Broadcast(self, guildId, pPacket) -> None: ...


    # private:  (we are all consenting adults here)

    dict m_mapGuilds

    std.multimap<GUILDID, HOBJECT> m_mapGuildMembers


GetGuildManager = lambda : CGuildManager.GetInstance()
g_pGuildManager = GetGuildManager()

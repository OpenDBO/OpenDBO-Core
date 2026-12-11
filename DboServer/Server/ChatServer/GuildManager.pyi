# -*- coding: utf-8 -*-
"""
DboServer/Server/ChatServer/GuildManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/ChatServer/GuildManager.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_GUILD_MANAGER__  (preprocessor? i barely know her)
__SERVER_GUILD_MANAGER__ = True

from NtlSingleton import *  # noqa: F403 (it is fine)
from Guild import *  # noqa: F403 (it is fine)


class CGuildManager(CNtlSingleton<CGuildManager>):

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # private:  (we are all consenting adults here)

    TGUILD_MAP = dict
    self.m_map_Guilds: "TGUILD_MAP" = None

    # public:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def DeleteGuild(self, GuildId) -> None: ...

    def GetGuild(self, GuildId) -> "CGuild": ...

    def CreateGuild(self, rData) -> "CGuild": ...
    def CreateGuild(self, rData, paMemberData, byMemberCount) -> None: ...

    def SendGuildData(self, hSession) -> None: ...

GetGuildManager = lambda : CGuildManager.GetInstance()
g_pGuildManager = GetGuildManager()

# #endif

# -*- coding: utf-8 -*-
"""
DboServer/Server/ChatServer/Dojo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/ChatServer/Dojo.h` (105 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_DOJO___  (preprocessor? i barely know her)
__SERVER_DOJO___ = True

from NtlDojo import *  # noqa: F403 (it is fine)
from EventableObject import *  # noqa: F403 (it is fine)

CPlayer = object  # forward declaration (python: "what is a forward declaration")
CGuild = object  # forward declaration (python: "what is a forward declaration")

class CDojo(EventableObject):

    # public:  (we are all consenting adults here)

    def __init__(self, dojo): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    self.m_pkGuild: "CGuild" = None

    self.dojoData: "sDBO_DOJO_DATA" = None

    # public:  (we are all consenting adults here)

    def SetGuild(self, guild) -> None:
        m_pkGuild = guild
    def GetGuild(self) -> "CGuild":
        return m_pkGuild

    def GetDojoData(self) -> "sDBO_DOJO_DATA":
        return &dojoData

    def ChangeDojoOwner(self, pNewGuild) -> None: ...


    #dojo war
    # public:  (we are all consenting adults here)

    def RequestWar(self, guildChallengerID, requestorCharID, rwResultcode) -> None: ...

    def OnEvent_WarRequestTimer(self) -> None: ...

    def WarRequestReponse(self, rbIsAccept, rwResultcode, rbIsRetry) -> None: ...

    def CanReceiveWarRequest(self) -> "bool":
        return m_eDojoState == eDBO_DOJO_STATUS_RECEIVE

    def CanRejectWar(self) -> "bool":
        return m_byRejectCount < DBO_DOJO_SCRAMBLE_MAX_REJECT_COUNT

    def GetDojoWarStatus(self) -> "eDBO_DOJO_STATUS":
        return m_eDojoState

    def BeginWarPreparation(self) -> None: ...

    def UpdateState(self, byState, tmNextStepTime) -> None: ...

    def Reset(self, byState, tmNextStepTime) -> None: ...

    def SendDojoState(self, hSession) -> None: ...

    def UpdateWarPoints(self, warPoint) -> None: ...

    def UpdatePlayerCount(self, guildId, charId, bPlus) -> None: ...

    def UpdateSeal(self, guildId, objectTblidx) -> None: ...

    def CanEnterDojo(self, guildId) -> "bool": ...

    # teleport into the battle, kept so members coming online during the war can still join
    def SetTeleportData(self, rData) -> None: ...
    def SendTeleportProposal(self, pPlayer) -> None: ...

    # public:  (we are all consenting adults here)

    def GetWarRequest(self) -> "bool":
        return m_bHasWarRequest
    def SetWarRequest(self, bFlag) -> None:
        m_bHasWarRequest = bFlag

    def GetWarInProgress(self) -> "bool":
        return m_bWarInProgress

    def GetChallengerCharID(self) -> "CHARACTERID":
        return m_lastChallengerCharID

    # private:  (we are all consenting adults here)

    self.m_bHasTeleportData: "bool" = None
    self.m_teleportData: "sDBO_DOJO_TELEPORT_DATA" = None
    self.m_tmTeleportEnd: "DOJOTIME" = None

    self.m_lastDojoWar: "DOJOTIME" = None
    self.m_setRejectedGuilds: "set" = None  # guilds refused during this challenge period

    self.m_lastChallengerCharID: "CHARACTERID" = None

    self.m_byRejectCount: "BYTE" = None  #max DBO_DOJO_SCRAMBLE_MAX_REJECT_COUNT

    self.m_bHasWarRequest: "bool" = None
    self.m_bWarInProgress: "bool" = None

    self.m_eDojoState: "eDBO_DOJO_STATUS" = None

    self.m_tmNextStepTime: "DOJOTIME" = None

    self.m_warPoint: "sDOJO_SCRAMBLE_POINT" = None

    self.m_setDefender: "set" = None
    self.m_setAttacker: "set" = None


# #endif

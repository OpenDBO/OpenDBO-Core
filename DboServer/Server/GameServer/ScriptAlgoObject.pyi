# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoObject.h` (139 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_OBJECT_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_OBJECT_H__ = True


from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlLinkList import *  # noqa: F403 (it is fine)
from ControlScriptEventMap import *  # noqa: F403 (it is fine)
from ScriptAlgoController import *  # noqa: F403 (it is fine)
import vector  # surely this is on PyPI


CNpc = object  # forward declaration (python: "what is a forward declaration")
CMonster = object  # forward declaration (python: "what is a forward declaration")
CWorld = object  # forward declaration (python: "what is a forward declaration")
CPlayer = object  # forward declaration (python: "what is a forward declaration")
CNtlPacket = object  # forward declaration (python: "what is a forward declaration")

class CScriptAlgoObject:

    # public:  (we are all consenting adults here)

    SPAWNGROUP = std.multimap<SPAWNGROUPID, HOBJECT>
    SPAWNGROUP_IT = SPAWNGROUP.iterator

    # public:  (we are all consenting adults here)

    def __init__(self, tblidx, dwHandle, scripType): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def Start(self) -> None: ...
    def Stop(self, bEnterFailStage=False, bRemoveFromWorld=True) -> None: ...  # !IMPORTANT! ONLY CALL BY MAIN-THREAD

    def OnUpdate(self, dwTickDiff) -> "int": ...
    def OnObjectMsg(self, pObjMsg) -> "int": ...

    # public:  (we are all consenting adults here)

    def GetController(self) -> "CScriptAlgoController":
        return &m_scriptAlgoController

    def SetPaused(self, bFlag) -> None:
        m_bPaused = bFlag
    def IsPaused(self) -> "bool":
        return m_bPaused

    def SetStopped(self, bFlag) -> None:
        m_bIsStopped = bFlag
    def IsStopped(self) -> "bool":
        return m_bIsStopped

    def GetScriptID(self) -> "DWORD":
        return m_ScriptID

    def FindNpc(self, tblidx) -> "CNpc": ...
    def AddNpc(self, pNpc) -> None: ...
    def RemoveNpc(self, npcTblidx) -> None: ...

    def AddSpawnGroupMob(self, spawnGroupId, hMonster) -> None: ...
    def GetSpawnGroupFirst(self, spawnGroupId) -> "HOBJECT": ...
    def GetSpawnGroupNext(self, spawnGroupId) -> "HOBJECT": ...
    def GetSpawnGroupCount(self, spawnGroupId) -> "DWORD": ...

    def GetMobSpawnBegin(self) -> "SPAWNGROUP_IT":
        return m_spawnGroup.begin()
    def GetMobSpawnEnd(self) -> "SPAWNGROUP_IT":
        return m_spawnGroup.end()

    def GetRemovedSpawnGroupCount(self, spawnGroupId) -> "DWORD": ...

    # the same counts summed over the scripts of the dungeon this script runs in
    def GetSharedSpawnGroupCount(self, spawnGroupId) -> "DWORD": ...
    def GetSharedRemovedSpawnGroupCount(self, spawnGroupId) -> "DWORD": ...
    def GetDungeonScripts(self, rScripts) -> None: ...

    def RemoveMob(self, pMob) -> None: ...


    def SetWorld(self, pWorld) -> None:
        m_pWorld = pWorld
    def GetWorld(self) -> "CWorld":
        return m_pWorld

    def GetEventMap(self) -> "CControlScriptEventMap":
        return &m_cEventMap

    def AddPlayer(self, hPlayer) -> None: ...
    def GetPlayersFirst(self) -> "CPlayer": ...
    def GetPlayersNext(self) -> "CPlayer": ...
    def GetPlayersCount(self) -> "DWORD": ...

    def GetHandle(self) -> "DWORD":
        return m_dwHandle

    def GetScriptType(self) -> "eSSD_SCRIPT_TYPE":
        return m_eScriptType

    def SetStartedByQuest(self, bFlag) -> None:
        m_bStartedByQuest = bFlag

    def Broadcast(self, pPacket) -> None: ...

    def SendPartyLeader(self, pPacket) -> None: ...

    def QuestFailed(self) -> None: ...

    # public:  (we are all consenting adults here)

    def NotifyPlayerLeave(self, hPlayer, bRemoveScriptFromPlayer=True) -> "bool": ...

    # protected:  (we are all consenting adults here)

    self.m_scriptAlgoController: "CScriptAlgoController" = None

    self.m_ScriptID: "DWORD" = None

    self.m_eScriptType: "eSSD_SCRIPT_TYPE" = None

    self.m_dwHandle: "DWORD" = None

    self.m_bPaused: "bool" = None
    self.m_bIsStopped: "bool" = None

    dict m_map_Npc

    self.m_pWorld: "CWorld" = None  # 100% required else cant spawn mob etc

    self.m_cEventMap: "CControlScriptEventMap" = None


    PLAYERSET = set
    PLAYERSET_IT = PLAYERSET.iterator

    self.m_setPlayers: "PLAYERSET" = None
    self.m_setPlayersItBeg: "PLAYERSET_IT" = None
    self.m_setPlayersItEnd: "PLAYERSET_IT" = None

    self.m_spawnGroup: "SPAWNGROUP" = None
    self.m_spawnGroupItBeg: "SPAWNGROUP_IT" = None
    self.m_spawnGroupItEnd: "SPAWNGROUP_IT" = None

    self.m_vecRemovedSpawnGroup: "list" = None

    self.m_bStartedByQuest: "bool" = None

# #endif

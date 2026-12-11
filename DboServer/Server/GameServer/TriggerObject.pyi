# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TriggerObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TriggerObject.h` (112 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_TRIGGER_OBJECT__  (preprocessor? i barely know her)
__SERVER_TRIGGER_OBJECT__ = True


from ObjectTable import *  # noqa: F403 (it is fine)
from SpawnObject import *  # noqa: F403 (it is fine)


CCharacter = object  # forward declaration (python: "what is a forward declaration")
CWorld = object  # forward declaration (python: "what is a forward declaration")
CWorldCell = object  # forward declaration (python: "what is a forward declaration")
CNtlPacket = object  # forward declaration (python: "what is a forward declaration")
CPlayer = object  # forward declaration (python: "what is a forward declaration")

class CTriggerObject(CSpawnObject):
    @dataclass  # was a struct
    class sTRIGGER_EXECUTER:
        def Init(self) -> None:
            hPc = INVALID_HOBJECT
            dwStartTickCount = INVALID_DWORD
            dwWaitTick = INVALID_DWORD
            questID = INVALID_QUESTID
            pTSTrigger = None
            tcID = NTL_TS_TC_ID_INVALID
            taID = NTL_TS_TA_ID_INVALID

        self.hPc: "HOBJECT" = None  # PC handler
        self.dwStartTickCount: "QWORD" = None  # GetTickCount64 when pc start executing this object
        self.dwWaitTick: "DWORD" = None  # Tick until next process
        self.questID: "QUESTID" = None  # Has a quest attached to it?
        self.pTSTrigger: "CNtlTSTrigger" = None  # TS File
        self.tcID: "NTL_TS_TC_ID" = None  # Currrent trigger container id
        self.taID: "NTL_TS_TA_ID" = None  # Current trigger action id


    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...

    # public:  (we are all consenting adults here)

    def Create(self, hHandle) -> None: ...
    def SetToObjTable(self, pObjTblData) -> None: ...

    def TickProcess(self, dwTickDiff) -> None: ...

    def CopyToObjectInfo(self, pObjectInfo, playerCharID) -> None: ...

    # public:  (we are all consenting adults here)

    def UpdateToObjectState(self, byMainState, bySubStateFlag, dwTime) -> None: ...

    def EncodeInsertPacket(self, pPlayer) -> None: ...

    # public:  (we are all consenting adults here)

    def GetMainState(self) -> "BYTE":
        return tobjectState.byState

    def GetSubState(self) -> "BYTE":
        return tobjectState.bySubStateFlag

    def GetStateTime(self) -> "DWORD":
        return tobjectState.dwStateTime

    # public:  (we are all consenting adults here)

    def GetTbldat(self) -> "sOBJECT_TBLDAT":
        return m_pObjTbldat

    def GetTblidx(self) -> "TBLIDX":
        return m_pObjTbldat.tblidx

    def GetCurLoc(self) -> "CNtlVector":
        return m_pObjTbldat.vLoc

    def GetStateType(self) -> "BYTE":
        return m_pObjTbldat.byStateType

    def GetContent(self) -> "TBLIDX":
        return m_pObjTbldat.contentsTblidx

    def GetZone(self) -> "ZONEID":
        return m_pObjTbldat.ZoneId

    def GetFunc(self) -> "DWORD":
        return m_pObjTbldat.dwFunction

    # public:  (we are all consenting adults here)

    def IsBeingExecuted(self) -> "bool":
        return m_bIsExecuting

    def StartExecuting(self, pPlayer, bIsQuestIdTriggerId, questId=INVALID_QUESTID) -> "bool": ...
    def OnStartExecuting(self, pEntity, pPlayer, questId) -> "int": ...

    def ProcessTsEntity(self, pEntity, pPlayer) -> "WORD": ...

    def StopExecuting(self, bReset, bUpdate) -> None: ...


    # private:  (we are all consenting adults here)
    self.m_pObjTbldat: "sOBJECT_TBLDAT" = None

    self.tobjectState: "sTOBJECT_STATE" = None

    self.m_bIsExecuting: "bool" = None  #is this object being executed already?

    self.m_executer: "sTRIGGER_EXECUTER" = None



# #endif

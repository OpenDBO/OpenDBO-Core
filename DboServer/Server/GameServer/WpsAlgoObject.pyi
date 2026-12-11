# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsAlgoObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WpsAlgoObject.h` (91 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __WPS_ALGO_DBOG_OBJECT_H__  (preprocessor? i barely know her)
__WPS_ALGO_DBOG_OBJECT_H__ = True

from ScriptAlgoObject import *  # noqa: F403 (it is fine)

from WorldPlayTable import *  # noqa: F403 (it is fine)


CObjectMsg = object  # forward declaration (python: "what is a forward declaration")
CQuestProgress = object  # forward declaration (python: "what is a forward declaration")
CDwcDungeon = object  # forward declaration (python: "what is a forward declaration")

class CWpsAlgoObject(CScriptAlgoObject):

    # public:  (we are all consenting adults here)

    def __init__(self, tblidx, pWorldPlayTbldat, dwHandle): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def Start(self) -> None: ...
    def Stop(self, bEnterFailStage=False, bRemoveFromWorld=True) -> None: ...  # !IMPORTANT! ONLY CALL BY MAIN-THREAD

    # public:  (we are all consenting adults here)

    def OnUpdate(self, dwTickDiff) -> "int": ...

    # public:  (we are all consenting adults here)

    def GetWorldPlayTbldat(self) -> "sWORLDPLAY_TBLDAT":
        return m_pWorldPlayTbldat

    def GetExecuterType(self) -> "BYTE":
        return m_pWorldPlayTbldat.byExecuterType
    def GetShareType(self) -> "BYTE":
        return m_pWorldPlayTbldat.byShareType

    def SetCCBDStage(self, byStage) -> None:
        m_byCCBDStage = byStage
    def GetCCBDStage(self) -> "BYTE":
        return m_byCCBDStage
    def SetCCBDTimeLimit(self, bFlag) -> None:
        m_bCCBDTimeLimit = bFlag
    def GetCCBDTimeLimit(self) -> "bool":
        return m_bCCBDTimeLimit
    def SetCCBDFail(self, bFlag) -> None:
        m_bCCBDFail = bFlag
    def GetCCBDFail(self) -> "bool":
        return m_bCCBDFail

    def SetCCBDStartStage(self, byStage) -> None:
        m_byCCBDStartStage = byStage
    def GetCCBDStartStage(self) -> "BYTE":
        return m_byCCBDStartStage

    # public:  (we are all consenting adults here)

    def NotifyPlayerLeave(self, hPlayer, bRemoveScriptFromPlayer=True) -> "bool": ...

    # public:  (we are all consenting adults here)

    def SendToPlayers(self, pPacket) -> None: ...  # players of the script which are inside the script world

    def GetDwcDungeon(self) -> "CDwcDungeon": ...  # dragon world challenge the players of the script are in

    def RegisterEventStatusMobCount(self, byGroup, byIndex, spawnGroupId, wMaxCount) -> None: ...
    def UnregisterEventStatus(self, byGroup, byIndex) -> None: ...
    def UnregisterEventStatusGroup(self, byGroup) -> None: ...

    # private:  (we are all consenting adults here)

    def UpdateEventStatusMobCount(self) -> None: ...

    @dataclass  # was a struct
    class sEVENTSTATUS_MOB_COUNT:
        self.byGroup: "BYTE" = None
        self.byIndex: "BYTE" = None
        self.spawnGroupId: "SPAWNGROUPID" = None
        self.wMaxCount: "WORD" = None
        self.wCount: "WORD" = None

    self.m_vecEventStatusMobCount: "list" = None

    # private:  (we are all consenting adults here)

    self.m_pWorldPlayTbldat: "sWORLDPLAY_TBLDAT" = None

    self.m_byCCBDStage: "BYTE" = None
    self.m_bCCBDTimeLimit: "bool" = None
    self.m_bCCBDFail: "bool" = None

    self.m_byCCBDStartStage: "BYTE" = None

# #endif

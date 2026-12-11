# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsScriptAlgoAction_CCBD_stage.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WpsScriptAlgoAction_CCBD_stage.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_ACTION_CCBD_STAGE_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_ACTION_CCBD_STAGE_H__ = True

from ScriptAlgoAction import *  # noqa: F403 (it is fine)


class CWpsScriptAlgoAction_CCBD_stage(CScriptAlgoAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnEnter(self) -> None: ...

    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    def SpawnNextStage(self) -> None: ...
    def TeleportToBoss(self) -> None: ...
    def TeleportOut(self) -> None: ...

    def CheckPlayersState(self) -> "bool": ...
    def IsEveryoneReady(self) -> "bool": ...

    # public:  (we are all consenting adults here)

    self.m_byStage: "BYTE" = None
    self.m_bDirectPlay: "bool" = None  #if false then it is boss stage !
    self.m_dwFailTimer: "DWORD" = None

    self.m_bIsEveryoneReady: "bool" = None

# #endif

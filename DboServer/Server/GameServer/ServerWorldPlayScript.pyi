# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ServerWorldPlayScript.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ServerWorldPlayScript.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPS_SCRIPT__  (preprocessor? i barely know her)
__SERVER_WPS_SCRIPT__ = True

from ControlScript import *  # noqa: F403 (it is fine)
from ControlScriptNodeState import *  # noqa: F403 (it is fine)


class CServerWorldPlayScript(CControlScript):

    # public:  (we are all consenting adults here)
    def __init__(self, pManager, lpszFileName): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def Load(self, achBuffer) -> "bool":
        return True
    def Load(self, lpszScriptFile) -> "bool": ...
    def CheckIntegrity(self) -> "bool": ...

    # public:  (we are all consenting adults here)

    def Destroy(self) -> None:
        pass

    def Find(self, byStageNumber) -> "CControlScriptNodeState": ...
    def AddStage(self, byStageNumber, pGameStage) -> "bool": ...

    def AttachScript(self, pControlState, pFactory, byStageNumber) -> "bool": ...

    def LuaBind(self) -> "bool": ...

    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # private:  (we are all consenting adults here)

    dict m_gameStageList



# #endif

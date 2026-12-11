# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ControlStateManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ControlStateManager.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_CONTROLSTATE_MANAGER__  (preprocessor? i barely know her)
__SERVER_CONTROLSTATE_MANAGER__ = True

import map  # surely this is on PyPI
from ComplexState import *  # noqa: F403 (it is fine)

CNpc = object  # forward declaration (python: "what is a forward declaration")

class CControlStateManager:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def Create(self, pBotNpc) -> "bool": ...
    def Destroy(self) -> None: ...

    def AddState(self, aisnodeID, dwValue) -> "bool": ...
    def UpdateState(self, aisnodeID, dwValue) -> "bool": ...

    def GetState(self, aisnodeID) -> "DWORD": ...

    def DeleteState(self, aisnodeID) -> None: ...
    def AllDeleteState(self) -> "bool": ...

    def CopySubControl(self, nodeID, pFrom, pTo, factory) -> "bool": ...


    # protected:  (we are all consenting adults here)

    dict m_mapState

    # private:  (we are all consenting adults here)

    self.m_pBotNpc: "CNpc" = None



# #endif

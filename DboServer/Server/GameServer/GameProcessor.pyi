# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/GameProcessor.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/GameProcessor.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DBOG_GAME_PROCESSOR_H__  (preprocessor? i barely know her)
__DBOG_GAME_PROCESSOR_H__ = True


from NtlSingleton import *  # noqa: F403 (it is fine)
from EventableObject import *  # noqa: F403 (it is fine)


CGameMain = object  # forward declaration (python: "what is a forward declaration")
CPacketEvent = object  # forward declaration (python: "what is a forward declaration")
CPacketEventObj = object  # forward declaration (python: "what is a forward declaration")

class CGameProcessor(CNtlSingleton<CGameProcessor>, EventableObject):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def Create(self, dwTimeTick, pGameMain) -> "bool": ...

    def Run(self, dwTickCount) -> None: ...

    def GetTickCount(self) -> "DWORD":
        return m_dwTickCount

    def PostClientPacketEvent(self, pEvent) -> None: ...

    # public:  (we are all consenting adults here)

    def StartServerShutdownEvent(self) -> None: ...
    def EndServerShutdownEvent(self) -> None: ...
    def OnEvent_ServerShutdown(self) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_pEventHolder: "EventableObjectHolder" = None

    self.m_pGameMainRef: "CGameMain" = None

    self.m_pPacketEvent: "CPacketEvent" = None

    self.m_dwTickCount: "DWORD" = None
    self.m_dwTickOld: "DWORD" = None
    self.m_dwTickDiff: "DWORD" = None
    self.m_dwTickTime: "DWORD" = None

    self.m_dwLastTimeGameMainUpdated: "DWORD" = None

    self.m_fMultiple: "float" = None

    self.m_dwLogTick: "DWORD" = None

    self.m_nSumEventTick: "UINT64" = None

GetCGameProcessor = lambda : CGameProcessor.GetInstance()
g_pGameProcessor = GetCGameProcessor()

# #endif

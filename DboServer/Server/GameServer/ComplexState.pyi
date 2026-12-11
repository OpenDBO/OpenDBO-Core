# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ComplexState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ComplexState.h` (72 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_COMPLEXSTATE__  (preprocessor? i barely know her)
__SERVER_COMPLEXSTATE__ = True

from ControlStateEx import *  # noqa: F403 (it is fine)

CControlStateFactory = object  # forward declaration (python: "what is a forward declaration")

class CComplexState(CControlState):

    # public:  (we are all consenting adults here)

    def __init__(self, controlStateID, lpszControlStateName): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnContinue(self) -> None:
        pass
    def OnPause(self) -> None:
        pass

    def Start(self) -> None: ...
    def Pause(self) -> None: ...
    def Stop(self) -> None: ...

    def AddSubControlList(self, controlstate, bFront) -> "bool": ...
    def AddSubControlQueue(self, controlstate, bFront) -> "bool": ...


    # public:  (we are all consenting adults here)

    def RemoveAllSubControl(self) -> None: ...

    def DestroyAllSubControl(self) -> None: ...

    def AllSubControlStop(self) -> None: ...

    def MoveSubControl(self, pTo) -> "bool": ...
    def CopySubControl(self, pTo, pControlFactory) -> "bool": ...

    def RemoveSubControlList(self, controlStateID) -> "bool": ...
    def RemoveSubControlQueue(self, controlStateID) -> "bool": ...

    def RemoveAllSubControlList(self) -> None: ...
    def RemoveAllSubControlQueue(self) -> None: ...

    def DestroyAllSubControlList(self) -> None: ...
    def DestroyAllSubControlQueue(self) -> None: ...

    def UpdateSubControlList(self, dwTickTime, fMultiple) -> "int": ...
    def UpdateSubControlQueue(self, dwTickTime, fMultiple) -> "int": ...


    # public:  (we are all consenting adults here)

    def GetCurrentAction(self) -> "CComplexState": ...

    # public:  (we are all consenting adults here)

    def OnUpdate(self, dwTickTime, fMultiple) -> "int": ...
    def OnObjectMsg(self, objmsg) -> "int": ...



    # protected:  (we are all consenting adults here)

    self.m_subControlList: "CNtlLinkList" = None
    self.m_subControlQueue: "CNtlLinkList" = None



# #endif

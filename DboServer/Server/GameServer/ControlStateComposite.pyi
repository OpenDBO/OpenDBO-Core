# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ControlStateComposite.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ControlStateComposite.h` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_CONTROLSTATE_COMPOSITE__  (preprocessor? i barely know her)
__SERVER_CONTROLSTATE_COMPOSITE__ = True

from ControlStateFactory import *  # noqa: F403 (it is fine)

CControlAction = object  # forward declaration (python: "what is a forward declaration")


class CControlStateComposite(CControlState):

    # public:  (we are all consenting adults here)

    def __init__(self, controlStateID, lpszControlStateName): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnUpdate(self, dwTickTime, fMultiple) -> "int": ...
    def OnObjectMsg(self, objmsg) -> "int": ...
    def AddSubControlList(self, pControlState, bFront) -> "bool": ...
    def AddSubControlQueue(self, pControlState, bFront) -> "bool": ...

    # public:  (we are all consenting adults here)

    def RemoveAllSubControl(self) -> None: ...
    def DestroyAllSubControl(self) -> None: ...

    # public:  (we are all consenting adults here)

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

    def GetCurrentAction(self) -> "CControlAction": ...
    def GetNextAction(self) -> "CControlAction": ...


    # protected:  (we are all consenting adults here)

    self.m_subControlList: "CNtlLinkList" = None
    self.m_subControlQueue: "CNtlLinkList" = None



# #endif

# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ControlStateEx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ControlStateEx.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_CONTROLSTATE_EX__  (preprocessor? i barely know her)
__SERVER_CONTROLSTATE_EX__ = True


from ControlState import *  # noqa: F403 (it is fine)
from ComplexState import *  # noqa: F403 (it is fine)
from ControlStateComposite import *  # noqa: F403 (it is fine)


CObjectMsg = object  # forward declaration (python: "what is a forward declaration")

class CControlStateEx(CControlState):

    # public:  (we are all consenting adults here)
    def __init__(self, controlStateID, lpszControlStateName): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnUpdate(self, dwTickTime, fMultiple) -> "int": ...
    def OnObjectMsg(self, pObjectMsg) -> "int": ...
    def AddSubControlList(self, state, bFront) -> "bool": ...
    def AddSubControlQueue(self, state, bFront) -> "bool": ...

    # public:  (we are all consenting adults here)

    def RemoveAllSubControl(self) -> None: ...

    def GetSubControlQueue(self, id) -> "CControlStateEx": ...

    def RemoveAllSubControlList(self) -> None: ...
    def RemoveAllSubControlQueue(self) -> None: ...

    def UpdateSubControlList(self, dwTickTime, fMultiple) -> "int": ...
    def UpdateSubControlQueue(self, dwTickTime, fMultiple) -> "int": ...

    def ClearRemovableList(self) -> None: ...
    def ClearRemovableQueue(self) -> None: ...

    def IsRemovable(self) -> "bool":
        return m_bRemovable
    def IsRemoving(self) -> "bool":
        return m_bRemoving

    def SetRemoving(self, b) -> None:
        m_bRemoving = b
    def IsEmpty(self) -> "bool":
        return not m_subControlList.GetCount() and not m_subControlQueue.GetCount()

    # private:  (we are all consenting adults here)

    self.m_subControlList: "CNtlLinkList" = None
    self.m_subControlQueue: "CNtlLinkList" = None
    self.m_bRemovable: "bool" = None
    self.m_bRemoving: "bool" = None


# #endif

# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ControlState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ControlState.h` (106 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_CONTROLSTATE__  (preprocessor? i barely know her)
__SERVER_CONTROLSTATE__ = True


from NtlLinkList import *  # noqa: F403 (it is fine)
from ControlScriptGlobal import *  # noqa: F403 (it is fine)


CSvrScrVariableMap = object  # forward declaration (python: "what is a forward declaration")

CControlScriptNode = object  # forward declaration (python: "what is a forward declaration")

CObjectMsg = object  # forward declaration (python: "what is a forward declaration")

class CControlState(CNtlLinkObject):

    # public:  (we are all consenting adults here)
    def __init__(self, controlStateID, lpszControlStateName): ...
    def __del__(self): ...

    class eSTATUS(IntEnum):
        ACTIVATED = 0
        INACTIVATED = 1
        COMPLETED = 2
        FAILED = 3
        CHANGED = 4
        BLOCKED = 0x5
        SYSTEMERROR = 0x6
        PAUSED = 0x7
        CLEARED = 0x8
        STATUS_COUNT = auto()

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None:
        pass
    def OnExit(self) -> None:
        pass
    def OnUpdate(self, dwTickTime, fMultiple) -> "int":
        return m_status
    def OnObjectMsg(self, msg) -> "int":
        return m_status
    @abstractmethod
    def AddSubControlList(self, state, bFront) -> "bool": ...
    @abstractmethod
    def AddSubControlQueue(self, state, bFront) -> "bool": ...
    def AttachControlScriptNode(self, scriptnode) -> "bool":
        return True


    # public:  (we are all consenting adults here)

    def GetParent(self) -> "CControlState":
        return m_pParent
    def SetParent(self, controlstate) -> None:
        m_pParent = controlstate

    def SetStatus(self, status) -> None:
        m_status = status
    def GetStatus(self) -> "int":
        return m_status
    def IsStatus(self, status) -> "bool":
        return (status == m_status ? True : False)

    def GetControlStateID(self) -> "int":
        return m_controlStateID

    def GetControlStateName(self) -> "char const":
        return m_lpszControlStateName

    def SetLoopCount(self, dw) -> None:
        m_dwConditionLoopCount = dw
    def GetLoopCount(self) -> "DWORD":
        return m_dwConditionLoopCount

    def SetDoAttachChild(self, b) -> None:
        m_bDoAttachChild = b
    def DoAttachChild(self) -> "bool":
        return m_bDoAttachChild


    # public:  (we are all consenting adults here)

    def Start(self) -> None: ...
    def Stop(self) -> None: ...
    def CopyTo(self, destState) -> None: ...


    # public:  (we are all consenting adults here)

    def CreateVariableMap(self) -> "bool": ...

    def GetCurrentVariableMap(self) -> "CSvrScrVariableMap":
        return m_pVariableMap
    def GetValidVariableMap(self) -> "CSvrScrVariableMap": ...

    def GetVariable(self, name, eVarType) -> "sSSD_VARIABLE": ...
    def GetVariable(self, name) -> "sSSD_VARIABLE": ...
    def UpdateVariable(self, name, sVariable) -> "eSSD_VARIABLE_RESULT": ...



    # protected:  (we are all consenting adults here)

    self.m_pParent: "CControlState" = None

    self.m_status: "int" = None

    self.m_controlStateID: "int" = None

    self.m_lpszControlStateName: "char" = None

    self.m_dwConditionLoopCount: "DWORD" = None

    self.m_pVariableMap: "CSvrScrVariableMap" = None

    self.m_bDoAttachChild: "bool" = None



# #endif

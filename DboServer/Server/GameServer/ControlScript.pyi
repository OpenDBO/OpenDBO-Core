# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ControlScript.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ControlScript.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_CONTROLSCRIPT__  (preprocessor? i barely know her)
__SERVER_CONTROLSCRIPT__ = True


import map  # surely this is on PyPI


CControlScriptManager = object  # forward declaration (python: "what is a forward declaration")
CControlScriptNode = object  # forward declaration (python: "what is a forward declaration")
CControlScriptNodeAction = object  # forward declaration (python: "what is a forward declaration")
CControlScriptNodeCondition = object  # forward declaration (python: "what is a forward declaration")
CControlStateFactory = object  # forward declaration (python: "what is a forward declaration")
CControlState = object  # forward declaration (python: "what is a forward declaration")
CNtlString = object  # forward declaration (python: "what is a forward declaration")

class CControlScript:

    # public:  (we are all consenting adults here)
    def __init__(self, pManager=None, lpszFileName=None): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def CreateControlScriptNodeAction(self, lpszScriptNodeName) -> "CControlScriptNodeAction": ...
    def CreateControlScriptNodeCondition(self, lpszScriptNodeName) -> "CControlScriptNodeCondition": ...

    def Save(self) -> "bool": ...
    def AttachScript(self, pControlState, pFactory) -> "bool": ...

    def Load(self, achBuffer) -> "bool": ...
    def Load(self, lpszScriptFile) -> "bool": ...

    def CheckIntegrity(self) -> "bool": ...

    # public:  (we are all consenting adults here)

    def GetScriptManager(self) -> "CControlScriptManager":
        return m_pScriptManager

    def GetFileName(self) -> "char":
        return m_strScriptFileName.c_str()

    def SetSSEPath(self, lpszSSEPath) -> None:
        m_strSSEPath.Format("%s", lpszSSEPath)
    def GetSSEPath(self) -> "char":
        return m_strSSEPath.c_str()

    def AddScriptNode(self, pScriptNode) -> "bool": ...
    def GetScriptNode(self, dwNodeIndex) -> "CControlScriptNode": ...

    def GetScriptNodeCount(self) -> "DWORD":
        return m_mapScriptNode.size()


    # protected:  (we are all consenting adults here)

    self.m_pScriptManager: "CControlScriptManager" = None

    self.m_strScriptFileName: "CNtlString" = None

    self.m_strSSEPath: "CNtlString" = None

    dict m_mapScriptNode



# #endif

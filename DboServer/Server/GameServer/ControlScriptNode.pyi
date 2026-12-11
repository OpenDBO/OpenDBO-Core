# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ControlScriptNode.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ControlScriptNode.h` (145 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_CONTROLSCRIPT_NODE__  (preprocessor? i barely know her)
__SERVER_CONTROLSCRIPT_NODE__ = True


from NtlLinkList import *  # noqa: F403 (it is fine)
from NtlString import *  # noqa: F403 (it is fine)

from ControlScriptGlobal import *  # noqa: F403 (it is fine)

CControlScriptNodeParam_Number = object  # forward declaration (python: "what is a forward declaration")
CControlScriptNodeParam_String = object  # forward declaration (python: "what is a forward declaration")


CControlScriptManager = object  # forward declaration (python: "what is a forward declaration")
CSvrScrVariableMap = object  # forward declaration (python: "what is a forward declaration")
CControlState = object  # forward declaration (python: "what is a forward declaration")
CControlStateFactory = object  # forward declaration (python: "what is a forward declaration")
CControlScriptNodeParam = object  # forward declaration (python: "what is a forward declaration")
CControlScript = object  # forward declaration (python: "what is a forward declaration")


class CControlScriptNode(CNtlLinkObject):
    # public:  (we are all consenting adults here)

    class ePARAM_TYPE(IntEnum):
        PARAM_NUMBER = 0x0
        PARAM_STRING = 0x1
        MAX_PARAM_TYPE = 0x2
        INVALID_PARAM_TYPE = 0xFF

    @dataclass  # was a struct
    class sPARAMETER_INFO:
        self.bLastParameter: "bool" = None
        self.eParamType: "ePARAM_TYPE" = None
        self.strParamName: "CNtlString" = None
        self.bIndispensable: "bool" = None

    class eNODE_TYPE(IntEnum):
        NODE_STATE = 0x0
        NODE_ACTION = 0x1
        NODE_CONDITION = 0x2
        NODE_PARAM = 0x3
        MAX_NODE_TYPE = 0x4

    # public:  (we are all consenting adults here)

    def __init__(self, ctrlScrNodeID, lpszName, bVariableContainer): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    @abstractmethod
    def GetNodeType(self) -> "eNODE_TYPE": ...


    # public:  (we are all consenting adults here)


    def GetParameterMap(self) -> "sPARAMETER_INFO":
        return None
    def CheckParameter(self) -> "bool":
        return True
    def AttachScript(self, pControlState, pControlFactory, bAttachCurrent) -> "bool": ...
    def AddChild(self, pNode) -> "bool": ...
    def AddParam(self, paramstring) -> "bool": ...
    def AddParam(self, paramnumber) -> "bool": ...

    def Create(self, bVarContainer) -> "bool": ...
    def Destroy(self) -> None: ...
    def CheckIntegrity(self) -> "bool": ...

    def FindParameterInfo(self, lpszParamName) -> "sPARAMETER_INFO": ...
    def FindParamterNode(self, lpszParamName) -> "CControlScriptNodeParam": ...
    def CreateControlScriptNodeParam(self, lpszParamName, lpszValue) -> "CControlScriptNodeParam_String": ...
    def CreateControlScriptNodeParam(self, lpszParamName, number) -> "CControlScriptNodeParam_Number": ...

    def GetID(self) -> "int":
        return m_ctrlScrNodeID

    def GetName(self) -> "char":
        return m_strName.c_str()

    def GetScriptManager(self) -> "CControlScriptManager":
        return m_pScriptManager
    def SetScriptManager(self, manager) -> None:
        m_pScriptManager = manager

    def GetScript(self) -> "CControlScript":
        return m_pScript
    def SetScript(self, controlscript) -> None:
        m_pScript = controlscript

    def GetParent(self) -> "CControlScriptNode":
        return m_pParent
    def SetParent(self, controlscriptnode) -> None:
        m_pParent = controlscriptnode

    def IsComplete(self) -> "bool":
        return m_bCompleted
    def SetComplete(self, b) -> None:
        m_bCompleted = b

    def SetNodeIndex(self, dwNodeIndex) -> None:
        m_dwNodeIndex = dwNodeIndex
    def GetNodeIndex(self) -> "DWORD":
        return m_dwNodeIndex

    def SetUnitId(self, szUnitId) -> None:
        m_strUnitId.operator=(szUnitId)
    def GetUnitId(self) -> "char":
        return m_strUnitId.c_str()

    def GetChildNodeIndex(self, ctrlId) -> "DWORD": ...

    def GetChildNode(self, ctrlId) -> "CControlScriptNode": ...

    def GetCurrentVariableMap(self) -> "CSvrScrVariableMap":
        return m_pVariableMap
    def GetValidVariableMap(self) -> "CSvrScrVariableMap": ...

    def GetVariable(self, name) -> "sSSD_VARIABLE": ...
    def UpdateVariable(self, name, sVariable) -> "eSSD_VARIABLE_RESULT": ...


    def GetNodeTypeName(self, eNodeType) -> "char": ...
    def GetParamTypeName(self, eParamType) -> "char": ...

    def SetLoopCount(self, dwLoopCount) -> None:
        m_dwConditionLoopCount = dwLoopCount
    def GetLoopCount(self) -> "DWORD":
        return m_dwConditionLoopCount


    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...
    def CheckParameterMap(self) -> "bool": ...


    # protected:  (we are all consenting adults here)

    self.m_pScriptManager: "CControlScriptManager" = None
    self.m_pScript: "CControlScript" = None
    self.m_pParent: "CControlScriptNode" = None
    self.m_ctrlScrNodeID: "int" = None
    self.m_strName: "CNtlString" = None
    self.m_childList: "CNtlLinkList" = None
    self.m_paramList: "CNtlLinkList" = None
    self.m_bCompleted: "bool" = None
    self.m_nScriptLine: "int" = None
    self.m_dwNodeIndex: "DWORD" = None
    self.m_strUnitId: "CNtlString" = None
    self.m_dwConditionLoopCount: "DWORD" = None
    self.m_pVariableMap: "CSvrScrVariableMap" = None


# #endif

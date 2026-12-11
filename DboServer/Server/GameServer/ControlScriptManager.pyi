# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ControlScriptManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ControlScriptManager.h` (95 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_CONTROLSCRIPT_MANAGER__  (preprocessor? i barely know her)
__SERVER_CONTROLSCRIPT_MANAGER__ = True

CControlScript = object  # forward declaration (python: "what is a forward declaration")
CControlScriptNodeFactory = object  # forward declaration (python: "what is a forward declaration")

CControlState = object  # forward declaration (python: "what is a forward declaration")
CControlStateFactory = object  # forward declaration (python: "what is a forward declaration")


from NtlString import *  # noqa: F403 (it is fine)
import map  # surely this is on PyPI

from ControlScript import *  # noqa: F403 (it is fine)


class CControlScriptManager:

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    class eFILE_TYPE(IntEnum):
        FILE_SCRIPT = auto()
        FILE_PACK = auto()
        FILE_ENCRYPT = auto()
        FILE_ALL = auto()
        INVALID_FILE_TYPE = auto()

    # public:  (we are all consenting adults here)

    @abstractmethod
    def Create(self, lpszScriptPath, eLoadFileType, lpszScriptFileExt, lpszScriptPackFileExt, lpszScriptEncryptFileExt) -> "bool": ...

    def SetLogFunction(self) -> None:
        pass

    @abstractmethod
    def CreateControlScript(self, lpszScriptFileName) -> "CControlScript": ...

    @abstractmethod
    def GetControlScriptNodeFactory(self) -> "CControlScriptNodeFactory": ...


    # public:  (we are all consenting adults here)

    def Destroy(self) -> None:
        pass

    def Load(self, lpszScriptPath, eLoadFileType) -> "bool": ...

    def Unload(self) -> None: ...

    def Reload(self) -> "bool": ...

    def Save(self, lpszScriptPath) -> "bool":
        return True

    def AttachScript(self, pControlState, pFactory, dwScriptNumber) -> "bool": ...

    # protected:  (we are all consenting adults here)

    def LoadScript(self, lpszScriptPath, lpszScriptFile, lpszSSEPath) -> "bool": ...

    # public:  (we are all consenting adults here)

    def GetPath(self) -> "char":
        return m_strPath.c_str()

    def FindScript(self, dwScriptNumber) -> "CControlScript": ...

    # protected:  (we are all consenting adults here)

    def LoadScriptFile(self, lpszScriptPath, lpszFileName, lpszSSEPath) -> "bool": ...
    def LoadScriptPackFile(self, lpszScriptPath, lpszFileName) -> "bool":
        return False
    def LoadScriptEncryptFile(self, lpszScriptPath, lpszFileName) -> "bool":
        return False
    def CheckScript(self) -> "bool": ...

    def LoadFile(self, lpszScriptPath, lpszSearchFileName, lpszSSEPath) -> "bool": ...

    # private:  (we are all consenting adults here)

    SCRIPTLIST = dict
    SCRIPT_VAL = SCRIPTLIST.value_type

    self.m_scriptList: "SCRIPTLIST" = None

    # protected:  (we are all consenting adults here)

    self.m_strPath: "CNtlString" = None
    self.m_strScriptFileExt: "CNtlString" = None
    self.m_strScriptPackFileExt: "CNtlString" = None
    self.m_strScriptEncryptFileExt: "CNtlString" = None



# #endif

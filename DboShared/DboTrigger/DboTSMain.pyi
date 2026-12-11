# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSMain.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSMain.h` (111 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSMAIN_H_  (preprocessor? i barely know her)
_DBO_TSMAIN_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


CDboTSEntityFactory = object  # forward declaration (python: "what is a forward declaration")
CDboTSCtrlFactory = object  # forward declaration (python: "what is a forward declaration")
CDboTSUIFactory = object  # forward declaration (python: "what is a forward declaration")
CDboTSQAgency = object  # forward declaration (python: "what is a forward declaration")
CDboTSQRecv = object  # forward declaration (python: "what is a forward declaration")
CNtlUnzip = object  # forward declaration (python: "what is a forward declaration")


#
# Trigger system main
# Description: Managing overall resources used in the trigger system,
# Trigger agency Is responsible for the creation and destruction


class CDboTSMain(CNtlTSMain):
    NTL_TS_DECLARE_RTTI

    # Declarations
    # public:  (we are all consenting adults here)
    hashdef_EVT_MAPPER_LIST = dict

    # Member variables
    # protected:  (we are all consenting adults here)
    # Log
    self.m_pLog: "CNtlTSLog" = None

    # Factories
    self.m_pEntityFactory: "CDboTSEntityFactory" = None
    self.m_pCtrlFactory: "CDboTSCtrlFactory" = None
    self.m_pUIFactory: "CDboTSUIFactory" = None

    # Event mapper
    self.m_defEvtMapper: "hashdef_EVT_MAPPER_LIST" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def Create(self) -> "bool": ...
    def Delete(self) -> None: ...

    def GetEntityFactory(self) -> "CDboTSEntityFactory": ...
    def GetControlFactory(self) -> "CDboTSCtrlFactory": ...
    def GetUIFactory(self) -> "CDboTSUIFactory": ...

    def GetEventMapper(self) -> "hashdef_EVT_MAPPER_LIST": ...
    def FindEventMapper(self, strMapper) -> "CNtlTSEvtMapper": ...

    def DeleteAgency(self, pTSAgency) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    def LoadLog(self) -> "bool": ...
    def UnloadLog(self) -> None: ...

    def LoadFactories(self) -> "bool": ...
    def UnloadFactories(self) -> None: ...

    def LoadScripts(self) -> "bool": ...
    def UnloadAllScripts(self) -> None: ...

    def LoadEventMappers(self) -> "bool": ...
    def UnloadEventMappers(self) -> None: ...

    def LoadRecv(self) -> "bool": ...
    def UnloadRecv(self) -> None: ...

    # Loads the TS file (.t) to sub-folders that contain a specified folder
    def LoadTSPath(self, strPath, defTList) -> "bool": ...
    # Loads the TS file (.t) in a Zip file
    def LoadTSZip(self, strFile, defTList) -> "bool": ...
    # Loads the TS file (.t) in encrypted Zip files
    def LoadTSCryptoData(self, strFile, defTList) -> "bool": ...
    # Load the Zip file in an encrypted file
    def LoadTSCryptoData_UnZip(self, strFile, pclUnzip) -> "bool": ...

    def LoadTriggerObject(self, strPath, pFileName, defTList) -> "bool": ...
    def LoadTriggerObject(self, strPath, pFileName, pBuff, nSize, defTList) -> "bool": ...
    def LoadTriggerObjectFromUnZip(self, tID, pclUnzip, defTList) -> "bool": ...


def GetEntityFactory(self) -> "CDboTSEntityFactory":
    return m_pEntityFactory

def GetControlFactory(self) -> "CDboTSCtrlFactory":
    return m_pCtrlFactory

def GetUIFactory(self) -> "CDboTSUIFactory":
    return m_pUIFactory


# #endif

# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboTSCMain.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboTSCMain.h` (185 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCMAIN_H_  (preprocessor? i barely know her)
_DBO_TSCMAIN_H_ = True


from DboTSCore import *  # noqa: F403 (it is fine)


sUZ_FILEINFO = object  # forward declaration (python: "what is a forward declaration")


CDboTSEntityFastFinder = object  # forward declaration (python: "what is a forward declaration")
CNPCTable = object  # forward declaration (python: "what is a forward declaration")
CObjectTable = object  # forward declaration (python: "what is a forward declaration")
CDboTSCQAgency = object  # forward declaration (python: "what is a forward declaration")
CDboTSCTAgency = object  # forward declaration (python: "what is a forward declaration")
CDboTSCObjAgency = object  # forward declaration (python: "what is a forward declaration")
CDboTSCQRecv = object  # forward declaration (python: "what is a forward declaration")
CDboTSCTRecv = object  # forward declaration (python: "what is a forward declaration")
CNtlUnzip = object  # forward declaration (python: "what is a forward declaration")


#
# Client TS main


class CDboTSCMain(CDboTSMain):
    NTL_TS_DECLARE_RTTI

    # Declarations
    # public:  (we are all consenting adults here)
    NPC_POS_KEY = unsigned __int64

    @dataclass  # was a struct
    class sNPC_POS_INFO:
        self.Pos: "RwV3d" = None

    mapdef_NPC_POS_LIST = dict

    # Member variables
    # public:  (we are all consenting adults here)
    self.s_pInstance: "CDboTSCMain" = None

    # protected:  (we are all consenting adults here)
    self.m_bCreated: "bool" = None

    # Path
    self.m_strQuestPath: "str" = None
    self.m_strTriggerPath: "str" = None
    self.m_strObjectPath: "str" = None

    # Entity fast finder for quest search system
    self.m_pEntityFastFinder: "CDboTSEntityFastFinder" = None

    # Agency
    self.m_pQAgency: "CDboTSCQAgency" = None
    self.m_pTAgency: "CDboTSCTAgency" = None
    self.m_pObjAgency: "CDboTSCObjAgency" = None

    # Trigger system
    self.m_bSchedulingLoad: "bool" = None

    self.m_pclQuestZip: "CNtlUnzip" = None
    self.m_defQuest: "CNtlTSMain.mapdef_TLIST" = None

    self.m_pclTriggerZip: "CNtlUnzip" = None
    self.m_defTrigger: "CNtlTSMain.mapdef_TLIST" = None

    self.m_pclObjectZip: "CNtlUnzip" = None
    self.m_defObject: "CNtlTSMain.mapdef_TLIST" = None

    # Trigger receiver
    self.m_pQRecv: "CDboTSCQRecv" = None
    self.m_pTRecv: "CDboTSCTRecv" = None

    # NPC Position list
    self.m_defNPCPosList: "mapdef_NPC_POS_LIST" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def IsCreated(self) -> "bool": ...

    def Create(self) -> "bool": ...
    def Delete(self) -> None: ...

    def CreateAgency_Quest(self) -> "CDboTSCQAgency": ...
    def DeleteAgency_Quest(self) -> None: ...

    def CreateAgency_Trigger(self) -> "CDboTSCTAgency": ...
    def DeleteAgency_Trigger(self) -> None: ...

    def CreateAgency_Object(self) -> "CDboTSCObjAgency": ...
    def DeleteAgency_Object(self) -> None: ...

    def GetEntityFastFinder(self) -> "CDboTSEntityFastFinder": ...

    def FindQuestFromTS(self, tId) -> "CNtlTSTrigger": ...
    def BeginQuestFromTS(self) -> "CNtlTSMain.mapdef_TLISTC_CIT": ...
    def EndQuestFromTS(self) -> "CNtlTSMain.mapdef_TLISTC_CIT": ...

    def FindTriggerFromTS(self, tId) -> "CNtlTSTrigger": ...
    def BeginTriggerFromTS(self) -> "CNtlTSMain.mapdef_TLISTC_CIT": ...
    def EndTriggerFromTS(self) -> "CNtlTSMain.mapdef_TLISTC_CIT": ...

    def FindObjectFromTS(self, tId) -> "CNtlTSTrigger": ...
    def BeginObjectFromTS(self) -> "CNtlTSMain.mapdef_TLISTC_CIT": ...
    def EndObjectFromTS(self) -> "CNtlTSMain.mapdef_TLISTC_CIT": ...

    def GetQAgency(self) -> "CDboTSCQAgency": ...
    def GetTAgency(self) -> "CDboTSCTAgency": ...

    def GetQRecv(self) -> "CDboTSCQRecv": ...
    def GetTRecv(self) -> "CDboTSCTRecv": ...

    def FindNPCPosition(self, WorldIdx, NPCIdx) -> "RwV3d": ...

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

    def RegisterNPCPosition(self, WorldIdx, NPCIdx, v3Pos) -> None: ...
    def ClearAllNPCPosition(self) -> None: ...

    def LoadEventMapper(self, pFileInfo, pBuf) -> None: ...

    def HasEventMapperFromFile(self) -> "bool": ...
    def LoadEventMapperFromFile(self) -> "bool": ...
    def LoadEventMapperFromRunTime(self) -> "bool": ...
    def BuildSideIconEventMapper(self) -> "bool": ...

def GetTSCMain() -> "CDboTSCMain":
    return CDboTSCMain.s_pInstance


def GetEntityFastFinder(self) -> "CDboTSEntityFastFinder":
    return m_pEntityFastFinder


def GetQAgency(self) -> "CDboTSCQAgency":
    return m_pQAgency

def GetTAgency(self) -> "CDboTSCTAgency":
    return m_pTAgency

def GetQRecv(self) -> "CDboTSCQRecv":
    return m_pQRecv

def GetTRecv(self) -> "CDboTSCTRecv":
    return m_pTRecv


# #endif

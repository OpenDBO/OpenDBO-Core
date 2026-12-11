# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSQCtrl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSQCtrl.h` (174 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSQCTRL_H_  (preprocessor? i barely know her)
_DBO_TSQCTRL_H_ = True


from DboTSTCtrl import *  # noqa: F403 (it is fine)


#
# Quest controller
# Name server for, that is responsible for processing the shared data and the client operation routine


class CDboTSQCtrl(CDboTSTCtrl):
    NTL_TS_DECLARE_RTTI

    # Declarations
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sQUEST_STOC_EVT_DATA:
        self.tcId: "NTL_TS_TC_ID" = None
        self.taId: "NTL_TS_TA_ID" = None

        self.eSToCEvtDataType: "eSTOC_EVT_DATA_TYPE" = None
        self.uSToCEvtData: "uSTOC_EVT_DATA" = None

        self.eSToCEvtCondDataType: "eSTOC_EVT_COND_DATA_TYPE" = None
        self.uSToCEvtCondData: "uSTOC_EVT_COND_DATA" = None

        self.uiSToCEvtSubCondDataType: "int" = None  # eSTOC_EVT_SUB_COND_DATA_FLAG 이 Bit flag로 등록됨
        self.sSToCEvtSubCondData: "sSTOC_EVT_SUB_COND_DATA" = None

        def Init(self) -> None:
            tcId = NTL_TS_TC_ID_INVALID
            taId = NTL_TS_TA_ID_INVALID

            eSToCEvtDataType = eSTOC_EVT_DATA_TYPE_INVALID
            memset( uSToCEvtData, 0xffffffff, len( uSToCEvtData ) )

            eSToCEvtCondDataType = eSTOC_EVT_COND_DATA_TYPE_INVALID
            memset( uSToCEvtCondData, 0xffffffff, len( uSToCEvtCondData ) )

            uiSToCEvtSubCondDataType = eSTOC_EVT_SUB_COND_DATA_FLAG_INVALID
            memset( sSToCEvtSubCondData, 0, len( sSToCEvtSubCondData ) )

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_pSavedCurTSP: "CNtlTSCont" = None  # Stored in the current TSP bound group
    self.m_pSavedPreTSP: "CNtlTSCont" = None  # TSP bound group of previously saved
    self.m_sSToCEvtData: "sQUEST_STOC_EVT_DATA" = None  # Server Event Information
    self.m_tgExcCGroup: "NTL_TS_TG_ID" = None  # Execute client group

    self.m_tcQuestInfo: "NTL_TS_TC_ID" = None  # Quest Information Container ID
    self.m_taQuestInfo: "NTL_TS_TA_ID" = None  # Quest Action ID information

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    # Saved TSP
    def GetSavedCurTSP(self) -> "CNtlTSCont": ...
    def GetSavedPreTSP(self) -> "CNtlTSCont": ...

    # Server Events
    def GetServerEvtContainerID(self) -> "NTL_TS_TC_ID": ...
    def GetServerEvtActionID(self) -> "NTL_TS_TA_ID": ...

    def GetServerEvtDataType(self) -> "eSTOC_EVT_DATA_TYPE": ...
    def GetServerEvtData(self) -> "uSTOC_EVT_DATA": ...

    def GetServerEvtCondDataType(self) -> "eSTOC_EVT_COND_DATA_TYPE": ...
    def GetServerEvtCondData(self) -> "uSTOC_EVT_COND_DATA": ...

    def GetServerEvtSubCondDataType(self) -> "int": ...
    def GetServerEvtSubCondData(self) -> "sSTOC_EVT_SUB_COND_DATA": ...

    def GetSToCEvtDBData(self, sSvrEvtData) -> None: ...
    def SetSToCEvtDBData(self, sSvrEvtData, bIgnoreUserDataField) -> None: ...

    # Execute client group
    def GetExcCGroup(self) -> "NTL_TS_TG_ID": ...
    def SetExcCGroup(self, tgId) -> None: ...

    # Quest info
    def GetQuestInfo(self, tcID, taID) -> None: ...
    def SetQuestInfo(self, tcID, taID) -> None: ...

    # Quest Controller Setting
    def LoadQuestProgressInfo_V0(self, uData) -> None: ...
    def SaveQuestProgressInfo_V0(self, uData) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # Quest step progression processing functions
    def MoveTSP(self, pCurCont, pNextCont, bSave) -> None: ...


def GetSavedCurTSP(self) -> "CNtlTSCont":
    return m_pSavedCurTSP

def GetSavedPreTSP(self) -> "CNtlTSCont":
    return m_pSavedPreTSP

def GetServerEvtContainerID(self) -> "NTL_TS_TC_ID":
    return m_sSToCEvtData.tcId

def GetServerEvtActionID(self) -> "NTL_TS_TA_ID":
    return m_sSToCEvtData.taId

def GetServerEvtDataType(self) -> "eSTOC_EVT_DATA_TYPE":
    if NTL_TS_TC_ID_INVALID == m_sSToCEvtData.tcId or NTL_TS_TA_ID_INVALID == m_sSToCEvtData.taId:
        return eSTOC_EVT_DATA_TYPE_INVALID

    return m_sSToCEvtData.eSToCEvtDataType

def GetServerEvtData(self) -> "uSTOC_EVT_DATA":
    return m_sSToCEvtData.uSToCEvtData

def GetServerEvtCondDataType(self) -> "eSTOC_EVT_COND_DATA_TYPE":
    return m_sSToCEvtData.eSToCEvtCondDataType

def GetServerEvtCondData(self) -> "uSTOC_EVT_COND_DATA":
    return m_sSToCEvtData.uSToCEvtCondData

def GetServerEvtSubCondDataType(self) -> "int":
    return m_sSToCEvtData.uiSToCEvtSubCondDataType

def GetServerEvtSubCondData(self) -> "sSTOC_EVT_SUB_COND_DATA":
    return m_sSToCEvtData.sSToCEvtSubCondData

def GetExcCGroup(self) -> "NTL_TS_TC_ID":
    return m_tgExcCGroup

def GetQuestInfo(self, tcID, taID) -> None:
    tcID = m_tcQuestInfo
    taID = m_taQuestInfo


# #endif

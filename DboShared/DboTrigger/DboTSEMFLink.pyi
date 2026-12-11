# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSEMFLink.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSEMFLink.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSEMFLINK_H_  (preprocessor? i barely know her)
_DBO_TSEMFLINK_H_ = True


#
# Event mapper flink


class CDboTSEMFLink(CNtlTSEvtMapper):
    NTL_TS_DECLARE_RTTI


    @dataclass  # was a struct
    class sFLINK:
        self.nPrevQuestCount: "int" = None
        self.vecPrevQuestIds: "list" = None
        self.nNexteQuestCount: "int" = None
        self.vecNextQuestIds: "list" = None

    # Declarations
    # public:  (we are all consenting adults here)



    # Member variables
    # protected:  (we are all consenting adults here)

    dict m_mapFlink

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def FindTSList(self, uiId, strKey) -> "vecdef_TID_LIST": ...

    def Clear(self) -> None: ...

    def Load(self, strFileName) -> "bool": ...
    def Load(self, pData, nDataSize) -> "bool": ...

    def Save(self, strFileName) -> "bool": ...

    def AddBuildData(self, strKey, TList, pTblList, pParameter) -> "bool": ...
    def DelBuildData(self, strKey) -> "bool": ...


    def GetNextQuestID(self, questId) -> "WORD": ...

# #endif

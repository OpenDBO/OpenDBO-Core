# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSEMSearchQuest.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSEMSearchQuest.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSEMSEARCHQUEST_H_  (preprocessor? i barely know her)
_DBO_TSEMSEARCHQUEST_H_ = True


#
# Event mapper quest search


class CDboTSEMSearchQuest(CNtlTSEvtMapper):
    NTL_TS_DECLARE_RTTI

    # Declarations
    # public:  (we are all consenting adults here)
    mapdef_SEARCHQUEST_MAPPER = dict

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_defSearchQuestMapper: "mapdef_SEARCHQUEST_MAPPER" = None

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

# #endif

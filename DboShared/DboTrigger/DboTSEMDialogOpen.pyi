# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSEMDialogOpen.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSEMDialogOpen.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSEMDIALOGOPEN_H_  (preprocessor? i barely know her)
_DBO_TSEMDIALOGOPEN_H_ = True


#
# Event mapper DIALOG OPEN


class CDboTSEMDialogOpen(CNtlTSEvtMapper):
    NTL_TS_DECLARE_RTTI

    # Declarations
    # public:  (we are all consenting adults here)
    mapdef_DIALOGOPEN_MAPPER = dict

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_defDialogOpenMapper: "mapdef_DIALOGOPEN_MAPPER" = None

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

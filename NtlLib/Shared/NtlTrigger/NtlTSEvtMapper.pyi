# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSEvtMapper.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSEvtMapper.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSEVTMAPPER_H_  (preprocessor? i barely know her)
_NTL_TSEVTMAPPER_H_ = True


from NtlTSControlObject import *  # noqa: F403 (it is fine)
from NtlTSMain import *  # noqa: F403 (it is fine)


#
# Event mapper


class CNtlTSEvtMapper(CNtlTSControlObject):
    NTL_TS_DECLARE_RTTI

    # Declarations
    # public:  (we are all consenting adults here)
    vecdef_TID_LIST = list
    hashdef_TS_LIST = dict
    mapdef_MAPPER = dict

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_defMapper: "mapdef_MAPPER" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __del__(self):
        Clear()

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

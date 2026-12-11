# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSEMPrivateShop.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSEMPrivateShop.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSEMPRIVATESHOP_H_  (preprocessor? i barely know her)
_DBO_TSEMPRIVATESHOP_H_ = True


#
# Event mapper private shop


class CDboTSEMPrivateShop(CNtlTSEvtMapper):
    NTL_TS_DECLARE_RTTI

    # Declarations
    # public:  (we are all consenting adults here)
    mapdef_PRIVATESHOP_MAPPER = dict

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_defPrivateShopMapper: "mapdef_PRIVATESHOP_MAPPER" = None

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

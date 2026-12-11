# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviEntity.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviEntity.h` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_ENTITY_H_  (preprocessor? i barely know her)
_NTL_NAVI_ENTITY_H_ = True


#////////////////////////////////////////////////////////////////////////
#
#	CNtlNaviEntity
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviEntity:
    # public:  (we are all consenting adults here)
    def __init__(self):
        return
    def __del__(self):
        return


#////////////////////////////////////////////////////////////////////////
#
#	CNtlNaviEntityWE
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviEntityWE(CNtlNaviEntity):
    # public:  (we are all consenting adults here)
    def __init__(self):
        return
    def __del__(self):
        return

    # public:  (we are all consenting adults here)
    @abstractmethod
    def ImportWEData(self, pPath) -> "bool": ...
    @abstractmethod
    def ExportPEData(self, pPath) -> "bool": ...
    @abstractmethod
    def ExportPEData(self, pPath, list) -> "bool": ...
    @abstractmethod
    def UpdateToolData(self) -> "bool": ...


#////////////////////////////////////////////////////////////////////////
#
#	CNtlNaviEntityPE
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviEntityPE(CNtlNaviEntity):
    # public:  (we are all consenting adults here)
    def __init__(self):
        return
    def __del__(self):
        return

    # public:  (we are all consenting adults here)
    @abstractmethod
    def ImportPathData(self, pPath, byLoadFlags) -> "bool": ...
    @abstractmethod
    def CheckLoadComplete(self) -> "bool": ...


# #endif

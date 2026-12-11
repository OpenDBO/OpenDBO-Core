# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviResMng.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviResMng.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_RES_MNG_H_  (preprocessor? i barely know her)
_NTL_NAVI_RES_MNG_H_ = True


#////////////////////////////////////////////////////////////////////////
#
#	CNtlNaviResMng
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviResMng:
    # public:  (we are all consenting adults here)
    class eNAVI_MESH_TYPE(IntEnum):
        eNAVI_MESH_TYPE_NAVI_MESH = auto()
        eNAVI_MESH_TYPE_OBS_MESH = auto()
        eNAVI_MESH_TYPE_INVALID = auto()

    mmapdef_RES_NAME_LIST = std.multimap< str, str >
    mmapdef_RES_NAME_LIST_IT = mmapdef_RES_NAME_LIST.iterator
    pairdef_RES_NAME_LIST = std.pair< mmapdef_RES_NAME_LIST_IT, mmapdef_RES_NAME_LIST_IT >

    # protected:  (we are all consenting adults here)
    self.m_defNaviResList: "mmapdef_RES_NAME_LIST" = None
    self.m_defObsResList: "mmapdef_RES_NAME_LIST" = None

    self.m_pairResNameList: "pairdef_RES_NAME_LIST" = None
    self.m_defResNameListIT: "mmapdef_RES_NAME_LIST_IT" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Load(self, pPath) -> "bool": ...

    def BeginNaviRes(self, pModelName) -> "char": ...
    def NextNaviRes(self) -> "char": ...

    def BeginObsRes(self, pModelName) -> "char": ...
    def NextObsRes(self) -> "char": ...

    # private:  (we are all consenting adults here)
    def SplitResName(self, strFileName, strModelName) -> "eNAVI_MESH_TYPE": ...


# #endif

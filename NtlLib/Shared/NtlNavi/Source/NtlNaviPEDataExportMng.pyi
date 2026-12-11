# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviPEDataExportMng.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviPEDataExportMng.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_PEDATA_EXPORT_MNG_H_  (preprocessor? i barely know her)
_NTL_NAVI_PEDATA_EXPORT_MNG_H_ = True


CNtlNaviResMng = object  # forward declaration (python: "what is a forward declaration")
CNtlNaviWEWorld = object  # forward declaration (python: "what is a forward declaration")


#////////////////////////////////////////////////////////////////////////
#
#	CNtlNaviPEDataExportMng
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviPEDataExportMng:
    # public:  (we are all consenting adults here)
    mapdef_WE_WORLD_LIST = dict



    # protected:  (we are all consenting adults here)
    self.m_pNaviResMng: "CNtlNaviResMng" = None
    self.m_defWEWorldList: "mapdef_WE_WORLD_LIST" = None


    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)
    def Create(self) -> "bool": ...

    def Delete(self) -> None: ...

    def UpdateToolData(self) -> "bool": ...

    def GetListImportedWorldIDList(self, vecOut) -> None: ...

    def ImportWorld(self, pWorldPath) -> "bool": ...

    def ImportWorldAll(self, pRootPath) -> "bool": ...

    def ExportWorldList(self, pRootPath, list) -> "bool": ...

    def ExportWorldAll(self, pRootPath) -> "bool": ...


# #endif

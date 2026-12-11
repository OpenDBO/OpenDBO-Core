# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviWEWorld.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviWEWorld.h` (72 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_WE_WORLD_H_  (preprocessor? i barely know her)
_NTL_NAVI_WE_WORLD_H_ = True


from NtlNaviEntity import *  # noqa: F403 (it is fine)
from NtlNaviODGroupExporter import *  # noqa: F403 (it is fine)
from NtlNaviIDGroupExporter import *  # noqa: F403 (it is fine)


CNtlNaviResMng = object  # forward declaration (python: "what is a forward declaration")
CNtlNaviDataMng = object  # forward declaration (python: "what is a forward declaration")


#////////////////////////////////////////////////////////////////////////
#
#	CNtlNaviWEWorld
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviWEWorld(CNtlNaviEntityWE):
    # public:  (we are all consenting adults here)
    vecdef_ODGROUP_EXPORTER_LIST = list
    vecdef_IDGROUP_EXPORTER_LIST = list


    # protected:  (we are all consenting adults here)
    self.m_pNaviResMng: "CNtlNaviResMng" = None
    self.m_pNaviDataMng: "CNtlNaviDataMng" = None
    self.m_defODGroupExporterList: "vecdef_ODGROUP_EXPORTER_LIST" = None
    self.m_defIDGroupExporterList: "vecdef_IDGROUP_EXPORTER_LIST" = None


    # public:  (we are all consenting adults here)
    def __init__(self, pNaviResMng): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)
    def ImportWEData(self, pPath) -> "bool": ...
    def ExportPEData(self, pPath) -> "bool": ...
    def ExportPEData(self, pPath, list) -> "bool": ...
    def UpdateToolData(self) -> "bool": ...

    def GetWorldID(self) -> "int": ...


    # protected:  (we are all consenting adults here)
    def Destroy(self) -> None: ...

    def ExportODWorldInfo(self, pExportPath) -> "bool": ...
    def ExportIDWorldInfo(self, pExportPath) -> "bool": ...

    def ExportODWorldGroup(self, pExportPath) -> "bool": ...
    def ExportODWorldProperty(self, pExportPath) -> "bool": ...

    def ExportIDWorld(self, pExportPath) -> "bool": ...
    def ExportIDWorldProperty(self, pExportPath) -> "bool": ...

    def ExportODWorldGroup(self, pExportPath, list) -> "bool": ...
    def ExportODWorldProperty(self, pExportPath, list) -> "bool": ...

    def AttachODGroupExporter(self, pExportPath, pNaviResMng, pNaviDataMng, sInputParam) -> None: ...
    def ClearODGroupExporter(self) -> None: ...

    def AttachIDGroupExporter(self, pExportPath, pNaviResMng, pNaviDataMng, sInputParam) -> None: ...
    def ClearIDGroupExporter(self) -> None: ...


# #endif

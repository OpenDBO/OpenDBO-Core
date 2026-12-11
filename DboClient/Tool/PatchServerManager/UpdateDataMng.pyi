# -*- coding: utf-8 -*-
"""
DboClient/Tool/PatchServerManager/UpdateDataMng.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/PatchServerManager/UpdateDataMng.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_UPDATEDATAMNG_H_  (preprocessor? i barely know her)
_NTL_UPDATEDATAMNG_H_ = True


from EventDef import *  # noqa: F403 (it is fine)
from PatchInfo import *  # noqa: F403 (it is fine)
from Patcher import *  # noqa: F403 (it is fine)
from IntegritySys import *  # noqa: F403 (it is fine)


class CUpdateDataMng:
    # Declarations
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sFILE_INFO:
        self.bZip: "bool" = None
        self.strSrcPath: "CString" = None
        self.strDestPath: "CString" = None
    mapdef_UpdateFileList = dict

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_strMngPath: "CString" = None

    self.m_clHistory: "CPatchHistory" = None
    self.m_clRTPatcher: "CPatcher" = None
    self.m_clIntegritySys: "CIntegritySys" = None

    self.m_defUpdateFileList: "mapdef_UpdateFileList" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Operations
    # public:  (we are all consenting adults here)
    def Create(self, strMngPath) -> "bool": ...
    def Delete(self) -> None: ...

    def BuildRollbackEntryPoint(self) -> "bool": ...
    def BuildUpdateData(self) -> "bool": ...
    def RunUpdateData(self) -> "bool": ...
    def FinishUpdateData(self) -> "bool": ...

    def MessageProc(self, eMsg, pData) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    def RegisterUpdateFile(self, strSrcPath, strDestPath, bZip) -> "bool": ...
    def RegisterUpdateFolder(self, strSrcPath, strDestPath, bZip) -> "bool": ...


# #endif

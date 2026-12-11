# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviPEDataImportMng.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviPEDataImportMng.h` (79 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_PEDATA_IMPORT_MNG_H_  (preprocessor? i barely know her)
_NTL_NAVI_PEDATA_IMPORT_MNG_H_ = True


from NtlNaviLoadFinishCheckThread import *  # noqa: F403 (it is fine)


CNtlNaviPEWorld = object  # forward declaration (python: "what is a forward declaration")


#////////////////////////////////////////////////////////////////////////
#
#	CNtlNaviPEDataImportMng
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviPEDataImportMng(CNtlNaviLoadFinishCheckThread):
    # public:  (we are all consenting adults here)
    mapdef_PE_WORLD_LIST = dict


    # protected:  (we are all consenting adults here)
    self.m_csLoadingFailed: "CNtlNaviCS" = None
    self.m_bLoadingFailed: "bool" = None

    self.m_csPEWorldList: "CNtlNaviCS" = None
    self.m_defPEWorldList: "mapdef_PE_WORLD_LIST" = None

    self.m_uiLoadBeginTime: "int" = None
    self.m_uiLoadEndTime: "int" = None


    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)
    def Create(self) -> "bool": ...

    def Delete(self) -> None: ...

    def WaitUntilLoadingFinish(self, uiWaitTime, uiResult) -> "bool": ...

    def GetLoadingTime(self) -> "int": ...

    def CreateInstanceHandler(self, uiWorldID) -> "NAVI_INST_HANDLE": ...

    def DeleteInstanceHandler(self, hHandle) -> None: ...

    def FindNaviWorld(self, hHandle) -> "CNtlNaviPEWorld": ...

    def FindNaviWorld(self, uiWorldID) -> "CNtlNaviPEWorld": ...

    def ImportWorlds(self, pRootPath, defWorldIDList, byLoadFlags) -> "bool": ...


    # protected:  (we are all consenting adults here)
    def IsLoadingFailed(self) -> "bool": ...

    def SetLoadingFailed(self, bLoadingFailed) -> None: ...

    def ImportWorld(self, pRootPath, uiWorldID, byLoadFlags) -> "bool": ...

    def AttachWorld(self, uiWorldID, pPEWorld) -> None: ...

    def ClearWorld(self) -> None: ...

    def GetAttachedWorldCnt(self) -> "int": ...

    def GetAttachedWorld(self, nIndex) -> "CNtlNaviPEWorld": ...

    def ThreadCallBackFunc(self) -> "int": ...


# #endif

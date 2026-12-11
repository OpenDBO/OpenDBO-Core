# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviLoadingQueue.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviLoadingQueue.h` (103 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_LOADING_QUEUE_H_  (preprocessor? i barely know her)
_NTL_NAVI_LOADING_QUEUE_H_ = True


from NtlNaviSync import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
#	CNtlNaviLoadEntity
#
#////////////////////////////////////////////////////////////////////////

class CNtlNaviLoadingEntity:
    # protected:  (we are all consenting adults here)
    self.m_csError: "CNtlNaviCS" = None
    self.m_bError: "bool" = None


    # public:  (we are all consenting adults here)
    def __init__(self):
        m_bError = False
    def __del__(self):
        return


    # public:  (we are all consenting adults here)
    def IsError(self) -> "bool": ...
    def SetError(self, bError) -> None: ...

    @abstractmethod
    def RunMultiThread(self) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
#	CNtlLoadingQueue
#
#////////////////////////////////////////////////////////////////////////

class CNtlLoadingQueue:
    # public:  (we are all consenting adults here)
    class AnonymousEnum9157(IntEnum):
        eMAX_THREAD_CNT = 1

    vecdef_ENTITY_LIST = list


    # protected:  (we are all consenting adults here)
    self.s_pLoadingQueue: "CNtlLoadingQueue" = None


    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CNtlLoadingQueue": ...


    # protected:  (we are all consenting adults here)
    self.m_bCreated: "bool" = None

    self.m_clExitCS: "CNtlNaviCS" = None
    self.m_bExit: "bool" = None

    self.m_hEvent: "HANDLE" = None

    self.m_arhThread = [None] * eMAX_THREAD_CNT  # was HANDLE[eMAX_THREAD_CNT]

    self.m_clEntityToLoadCS: "CNtlNaviCS" = None
    self.m_defEntityToLoadList: "vecdef_ENTITY_LIST" = None

    self.m_clEntityLoadedCS: "CNtlNaviCS" = None
    self.m_defEntityLoadedList: "vecdef_ENTITY_LIST" = None


    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)
    def Create(self) -> "bool": ...
    def Delete(self) -> None: ...

    def IsExit(self) -> "bool": ...
    def SetExit(self) -> None: ...

    def IsEmptyEntityToLoad(self) -> "bool": ...
    def AttachEntityToLoad(self, pEntity) -> None: ...
    def DetachEntityToLoad(self, pEntity) -> "bool": ...

    def AttachEntityLoaded(self, pEntity) -> None: ...
    def DetachEntityLoaded(self, pEntity) -> "bool": ...

    def ThreadCallBackFunc(self) -> "int": ...


    # protected:  (we are all consenting adults here)
    def TakeEntityToLoad(self) -> "CNtlNaviLoadingEntity": ...

    def ThreaFuncCB(self, pParam) -> "int __stdcall": ...



# #endif

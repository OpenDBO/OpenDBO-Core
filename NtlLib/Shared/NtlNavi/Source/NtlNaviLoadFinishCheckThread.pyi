# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviLoadFinishCheckThread.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviLoadFinishCheckThread.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_LOAD_FINISH_CHECK_THREAD_H_  (preprocessor? i barely know her)
_NTL_NAVI_LOAD_FINISH_CHECK_THREAD_H_ = True


from NtlNaviSync import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
#	CNtlNaviLoadFinishCheckThread
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviLoadFinishCheckThread:
    # protected:  (we are all consenting adults here)
    self.m_hLoadingFinish: "HANDLE" = None

    self.m_clExitCS: "CNtlNaviCS" = None
    self.m_bExit: "bool" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)
    def Create(self) -> "bool": ...

    def Delete(self) -> None: ...

    def Begin(self) -> "bool": ...

    def End(self) -> None: ...

    def GetLoadingFinishEvent(self) -> "HANDLE": ...

    def IsExit(self) -> "bool": ...

    def SetExit(self, bExit) -> None: ...

    @abstractmethod
    def ThreadCallBackFunc(self) -> "int": ...


    # protected:  (we are all consenting adults here)
    def ThreaFuncCB(self, pParam) -> "int __stdcall": ...



# #endif

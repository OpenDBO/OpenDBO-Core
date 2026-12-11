# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlLoadingController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/NtlLoadingController.h` (82 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlLoadingController.h
# Author		: JeongHo,Rho
# Copyright	: (주)NTL
# Date			: 2007. 2. 13
# Abstract		:
#
# Desc         :
#
# #ifndef _NTL_LOADINGCONTROLLER_H_  (preprocessor? i barely know her)
_NTL_LOADINGCONTROLLER_H_ = True

from NtlDebug import *  # noqa: F403 (it is fine)

class CNtlLoadingController:
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_pCS: "CRITICAL_SECTION" = None

    # Construction and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self):
        m_pCS = None

    def __del__(self):
        Delete()

    # Methods
    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CNtlLoadingController": ...

    def Create(self) -> "bool": ...
    def Delete(self) -> None: ...

    def Lock(self) -> None: ...
    def Unlock(self) -> None: ...


def Create(self) -> "bool":
    m_pCS = NTL_NEW CRITICAL_SECTION
    InitializeCriticalSection( m_pCS )
    return True

def Delete(self) -> None:
    if m_pCS:
        DeleteCriticalSection( m_pCS )

        NTL_DELETE( m_pCS )

def Lock(self) -> None:
    if m_pCS:
        EnterCriticalSection( m_pCS )

def Unlock(self) -> None:
    if m_pCS:
        LeaveCriticalSection( m_pCS )


# #endif

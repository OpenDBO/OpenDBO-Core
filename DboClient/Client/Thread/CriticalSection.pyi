# -*- coding: utf-8 -*-
"""
DboClient/Client/Thread/CriticalSection.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Thread/CriticalSection.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: CriticalSection.h
# Author		: Jeong Ho, Rho
# Copyright	: (주)NTL
# Date			: 2007. 1. 3
# Abstract		: Critical section
#
# Desc         :
#


# #ifndef __CRITICAL_SECTION_H__  (preprocessor? i barely know her)
__CRITICAL_SECTION_H__ = True


class CCriticalSection:
    # protected:  (we are all consenting adults here)
    self.m_sCS: "CRITICAL_SECTION" = None

    # public:  (we are all consenting adults here)
    def __init__(self):
        InitializeCriticalSection( m_sCS )
    def __del__(self):
        DeleteCriticalSection( m_sCS )

    # public:  (we are all consenting adults here)
    def Lock(self) -> None:
        EnterCriticalSection( m_sCS )
    def Unlock(self) -> None:
        LeaveCriticalSection( m_sCS )


# #endif

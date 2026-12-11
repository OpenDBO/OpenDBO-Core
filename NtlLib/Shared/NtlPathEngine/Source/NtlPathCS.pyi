# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlPathCS.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlPathCS.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlPathCS.h
# Author		: Haesung, Cho
# Copyright		: (주)NTL
# Date			: 2009. 03. 19
# Abstract		: Pathengine Critical section for multi-thread
#
# Desc:
#

# #ifndef _NTL_PATH_CS_H_  (preprocessor? i barely know her)
_NTL_PATH_CS_H_ = True

class CNtlPathCS:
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

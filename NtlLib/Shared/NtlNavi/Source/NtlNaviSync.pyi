# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviSync.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviSync.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_SYNC_H_  (preprocessor? i barely know her)
_NTL_NAVI_SYNC_H_ = True


#////////////////////////////////////////////////////////////////////////
#
#	CNtlNaviCS
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviCS:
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


#////////////////////////////////////////////////////////////////////////
#
#	CNtlNaviAutoCS
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviAutoCS:
    # protected:  (we are all consenting adults here)
    self.m_pCS: "CNtlNaviCS" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pCS):
        m_pCS = pCS

        m_pCS.Lock()

    def __del__(self):
        m_pCS.Unlock()



# #endif

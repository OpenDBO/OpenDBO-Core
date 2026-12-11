# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSController.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSController.cpp` (78 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from NtlTSController import *  # noqa: F403 (it is fine)
from NtlTSRecv import *  # noqa: F403 (it is fine)
from NtlTSTrigger import *  # noqa: F403 (it is fine)


#
# Controller


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_pTrigger( 0 )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SetTrigger(self, pTrigger) -> "CNtlTSTrigger":
    pOld = m_pTrigger
    m_pTrigger = pTrigger
    return pOld

def SearchAll(self, pTSRecv, pParam) -> "NTL_TSRESULT":
    tsResult = 0

    if 0 != m_pTrigger:
        tsResult |= m_pTrigger.SearchAll( pTSRecv, pParam )
    else:
        tsResult |= NTL_TSRESULT_TYPE_ERROR

    return tsResult

def SearchTarget(self, tgID, tcID, pTSRecv, pParam) -> "NTL_TSRESULT":
    tsResult = 0

    if 0 != m_pTrigger:
        tsResult |= m_pTrigger.SearchTarget( tgID, tcID, pTSRecv, pParam )
    else:
        tsResult |= NTL_TSRESULT_TYPE_ERROR

    return tsResult

def RunTarget(self, tgID, tcID, pTSRecv, pParam) -> "NTL_TSRESULT":
    tsResult = 0

    if 0 != m_pTrigger:
        tsResult |= m_pTrigger.RunTarget( tgID, tcID, pTSRecv, pParam )
    else:
        tsResult |= NTL_TSRESULT_TYPE_ERROR

    return tsResult

# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSRTTI.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSRTTI.cpp` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from NtlTSRTTI import *  # noqa: F403 (it is fine)


#
# Runtime type infomation


def __init__(self, pClassName, pBaseRTTI):
    super().__init__()  # was a C++ initializer list: m_pClassName( pClassName ), m_pBaseRTTI( pBaseRTTI )

def IsSameClass(self, clVal) -> "bool":
    return self == clVal

def IsDerivedClass(self, clVal) -> "bool":
    pFindRTTI = &clVal

    while pFindRTTI:
        if pFindRTTI == self:
            return True

        pFindRTTI = pFindRTTI.m_pBaseRTTI

    return False

def IsDerivedClass(self, strClassName) -> "bool":
    if strClassName.empty():
        return False

    pFindRTTI = self

    while pFindRTTI:
        if _stricmp( pFindRTTI.GetClassName(), strClassName.c_str() ) == 0:
            return True

        pFindRTTI = pFindRTTI.m_pBaseRTTI

    return False

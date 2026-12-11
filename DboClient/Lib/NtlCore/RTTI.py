# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/RTTI.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/RTTI.cpp` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlcore import *  # noqa: F403 (it is fine)
from rtti import *  # noqa: F403 (it is fine)


def __init__(self, NULL):
    pass  # TODO(snake): port the rest of this

def __init__(self, className, baseRTTI):
    pass  # TODO(snake): port the rest of this

def GetClassName(self) -> "str":
    return m_className

def IsExactly(self, rtti) -> "bool":
    return (self == rtti)

def DerivesFrom(self, rtti) -> "bool":
    pCompare = self

    while pCompare != None:
        if pCompare == rtti:
            return True

        pCompare = pCompare.m_pBaseRTTI

    return False

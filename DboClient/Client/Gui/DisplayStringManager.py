# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DisplayStringManager.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/DisplayStringManager.cpp` (74 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)


def GetInstance(self) -> "CDisplayStringManager":
    Instance: "CDisplayStringManager" = None
    return &Instance

def AddString(self, eType, wKey, wstr) -> None:
    if eType == CLIENT_ONLY_MSG:
        dict.iterator it = m_mapClientString.find(wKey)
        if it != m_mapClientString.end():
            NTL_ASSERT(False, "DisplayString Error: Duplicate ID - " << wKey.c_str())
            return

        m_mapClientString[wKey] = wstr
    else:
        dict.iterator it = m_mapServerString.find(wKey)
        if it != m_mapServerString.end():
            NTL_ASSERT(False, "DisplayString Error: Duplicate ID - " << wKey.c_str())
            return

        m_mapServerString[wKey] = wstr


def GetString(self, key, eType) -> "WCHAR":
    if eType == CLIENT_ONLY_MSG:
        dict.iterator it = m_mapClientString.find(key)
        if it != m_mapClientString.end():
            return it.second.c_str()
    else:
        dict.iterator it = m_mapServerString.find(key)
        if it != m_mapServerString.end():
            return it.second.c_str()

    DBO_WARNING_MESSAGE("Missing string with key: " << key)
    awcBuffer = L"String not found"

    return awcBuffer

def InsertOptions(self, Parser, eType=CLIENT_ONLY_MSG*/) -> None:
    NTL_FUNCTION("CDisplayStringManager::InsertOptions")


    DataOption = Parser.GetDataOptions()
    it: "CDisplayParser.MapDataOption.const_iterator" = None

    for it in range(DataOption.begin(), DataOption.end()):
        AddString(eType, it.first, it.second)

    NTL_RETURNVOID()

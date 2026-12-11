# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/Registry.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/Registry.cpp` (77 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlcore import *  # noqa: F403 (it is fine)
from registry import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SetRegistry(self, SubKey, ValueName, Value) -> None:
    hkResult: "HKEY" = None
    hKey = HKEY_LOCAL_MACHINE
    ret: "LONG" = None
    dwState: "DWORD" = None

    ret = RegCreateKeyEx(hKey, SubKey.c_str(), None, None, REG_OPTION_NON_VOLATILE, KEY_ALL_ACCESS, None, hkResult, dwState)
    if ret != ERROR_SUCCESS:
        return

    ret = RegSetValueEx(hkResult, ValueName.c_str(), None, REG_SZ, (Value.c_str()), DWORD(Value.length()))

    if ret != ERROR_SUCCESS:
        RegCloseKey(hkResult)
        return

    RegCloseKey(hkResult)

def GetRegistry(self, SubKey, ValueName, Value) -> None:
    hkResult: "HKEY" = None
    hKey = HKEY_LOCAL_MACHINE
    ret: "LONG" = None
    DWORD dwByte, dwType
    szBuff = [None] * 80  # was char[80]

    ZeroMemory(szBuff, len(char) * 80)

    ret = RegOpenKeyEx(hKey, SubKey.c_str(), 0, KEY_ALL_ACCESS, hkResult)
    if ret != ERROR_SUCCESS:
        Value = "ERROR"

    ret = RegQueryValueEx(hkResult, ValueName.c_str(), 0, dwType, szBuff, dwByte)

    if ret != ERROR_SUCCESS:
        RegCloseKey(hkResult)
        Value = "ERROR"
        return

    RegCloseKey(hkResult)

    Value = szBuff

def DelRegistry(self, SubKey, ValueName) -> None:
    hkResult: "HKEY" = None
    hKey = HKEY_LOCAL_MACHINE
    ret: "LONG" = None

    ret = RegOpenKeyEx(hKey, SubKey.c_str(), 0, KEY_ALL_ACCESS, hkResult )
    if ret != ERROR_SUCCESS:
        return

    RegDeleteValue(hkResult, ValueName.c_str())
    RegCloseKey(hkResult)

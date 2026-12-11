# -*- coding: utf-8 -*-
"""
DboClient/Localize/Include/NMCrypt.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Localize/Include/NMCrypt.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# NMCrypt.h : header file
#

# #if !defined(_NMCRYPT_H_)  (preprocessor? i barely know her)
_NMCRYPT_H_ = True

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000


CRYPT_SUCCESS = 0
CRYPT_INPUT_FAIL = -1
CRYPT_OUTPUT_FAIL = -2

def EncryptString(psSource, psKey, psTarget) -> None: ...
def DecryptString(psSource, psKey, psTarget) -> "int": ...

# 클립보드를 통한 암호화/복호화(개선된 버전)
def SetNMClipData(str, key) -> "bool": ...
def GetNMClipData(pstr, maxlen, key, bClearData=True) -> "bool": ...


# #endif // !defined(_NMCRYPT_H_)

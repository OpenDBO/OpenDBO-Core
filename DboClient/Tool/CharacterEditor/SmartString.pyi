# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/SmartString.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/CharacterEditor/SmartString.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined(_SMARTSTRING_H)  (preprocessor? i barely know her)
_SMARTSTRING_H = True

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000
# SmartString.h : header file
#
#///////////////////////////////////////////////////////////////////////////
#
# Copyright ?1999, Stefan Belopotocan, http://welcome.to/StefanBelopotocan
#
#///////////////////////////////////////////////////////////////////////////

#///////////////////////////////////////////////////////////////////////////
# CSmartString

class CSmartString:
    # Constuctors and d-tor
    # public:  (we are all consenting adults here)
    def __init__(self, pText=None): ...
    def __init__(self, nIdText): ...
    def __init__(self, d): ...

    def __del__(self): ...

    # Operators
    self.operator = (const CSmartString& data)
    self.operator = (LPCTSTR pData)

    operator LPCTSTR() const

    # Operations
    # protected:  (we are all consenting adults here)
    def SetCString(self, strText) -> None: ...
    def SetLPCTSTR(self, pText) -> None: ...
    def Clear(self) -> None: ...

    # Data
    # private:  (we are all consenting adults here)
    union
        m_pStrText: "CString" = None
        m_pText: "LPCTSTR" = None
    self.m_bCString: "bool" = None

def __init__(self, pText):
    SetLPCTSTR(pText)

# #endif // !defined(_SMARTSTRING_H)

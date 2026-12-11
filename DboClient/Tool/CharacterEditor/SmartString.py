# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/SmartString.py

Python module, lovingly hand-ported from `DboClient/Tool/CharacterEditor/SmartString.cpp` (101 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# SmartString.cpp : implementation file
#
#///////////////////////////////////////////////////////////////////////////
#
# Copyright � 1999, Stefan Belopotocan, http://welcome.to/StefanBelopotocan
#
#///////////////////////////////////////////////////////////////////////////

from stdafx import *  # noqa: F403 (it is fine)
from SmartString import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

#///////////////////////////////////////////////////////////////////////////
# CSmartString

def __init__(self, nIdText):
    m_bCString = True
    m_pStrText = CString

    # #ifdef _DEBUG
    if not m_pStrText.LoadString(nIdText):
        TRACE("\nError loading string %d", nIdText)
    # #else
    m_pStrText.LoadString(nIdText)
    # #endif

def SetCString(self, strText) -> None:
    m_bCString = True
    m_pStrText = CString(strText)

def SetLPCTSTR(self, pText) -> None:
    m_bCString = False
    m_pText = pText

def Clear(self) -> None:
    if m_bCString:
        del m_pStrText
    m_pStrText = None

def __init__(self, d):
    if d.m_bCString:
        SetCString(*d.m_pStrText)
    else:
        SetLPCTSTR(d.m_pText)

def __del__(self):
    if m_bCString:
        del m_pStrText

CSmartString& CSmartString.operator=(const CSmartString& data)
    Clear()

    if data.m_bCString:
        SetCString(*data.m_pStrText)
    else:
        SetLPCTSTR(data.m_pText)

    return *self

#
# CSmartString& CSmartString::operator=(const CString& strText)
# {
# Clear();
# SetCString(strText);
#
# return *this;
# }

CSmartString& CSmartString.operator=(LPCTSTR pData)
    Clear()
    SetLPCTSTR(pData)

    return *self

def LPCTSTR() -> "CSmartString.operator":
    return m_bCString ? m_pStrText.operator LPCTSTR() : m_pText

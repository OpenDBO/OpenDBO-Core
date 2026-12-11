# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_COND_Reputation.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_COND_Reputation.cpp` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_COND_Reputation.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_COND_Reputation import *  # noqa: F403 (it is fine)


# CAttr_COND_Reputation 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_COND_Reputation::IDD)
        def m_nMinRT() -> ",":
            def m_nMaxRT() -> ",":
                pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("minrt"), m_nMinRT )
    strData += PakingPageData( _T("maxrt"), m_nMaxRT )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("minrt") == strKey:
        m_nMinRT = atoi( strValue.GetBuffer() )
    elif _T("maxrt") == strKey:
        m_nMaxRT = atoi( strValue.GetBuffer() )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_COND_ATTR_REPUTATION_MIN_EDITOR, m_nMinRT)
    DDX_Text(pDX, IDC_TS_COND_ATTR_REPUTATION_MAX_EDITOR, m_nMaxRT)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_COND_Reputation 메시지 처리기입니다.

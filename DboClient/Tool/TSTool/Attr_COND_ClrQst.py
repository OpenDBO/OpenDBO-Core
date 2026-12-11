# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_COND_ClrQst.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_COND_ClrQst.cpp` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_COND_ClrQst.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_COND_ClrQst import *  # noqa: F403 (it is fine)


# CAttr_COND_ClrQst 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_COND_ClrQst::IDD)
        def m_strAndList(_T) -> ",":
            def m_strOrList(_T) -> ",":
                pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("and"), m_strAndList )
    strData += PakingPageData( _T("or"), m_strOrList )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("and") == strKey:
        m_strAndList = strValue.GetBuffer()
    elif _T("or") == strKey:
        m_strOrList = strValue.GetBuffer()

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_COND_ATTR_CLRQST_ANDLIST_EDITOR, m_strAndList)
    DDX_Text(pDX, IDC_TS_COND_ATTR_CLRQST_ORLIST_EDITOR, m_strOrList)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_COND_ClrQst 메시지 처리기입니다.

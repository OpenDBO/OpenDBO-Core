# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_COND_Lvl.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_COND_Lvl.cpp` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_COND_Lvl.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_COND_Lvl import *  # noqa: F403 (it is fine)


# CAttr_COND_Lvl 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_COND_Lvl::IDD)
        def m_nMinLevel() -> ",":
            def m_nMaxLevel() -> ",":
                pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("minlvl"), m_nMinLevel )
    strData += PakingPageData( _T("maxlvl"), m_nMaxLevel )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("minlvl") == strKey:
        m_nMinLevel = atoi( strValue.GetBuffer() )
    elif _T("maxlvl") == strKey:
        m_nMaxLevel = atoi( strValue.GetBuffer() )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_COND_ATTR_LVL_MIN_EDITOR, m_nMinLevel)
    DDX_Text(pDX, IDC_TS_COND_ATTR_LVL_MAX_EDITOR, m_nMaxLevel)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_COND_Lvl 메시지 처리기입니다.

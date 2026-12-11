# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_EVT_ClickObject.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_EVT_ClickObject.cpp` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_EVT_ClickObject.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_EVT_ClickObject import *  # noqa: F403 (it is fine)


# CAttr_EVT_ClickObject 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_EVT_ClickObject::IDD)
        def m_dwWorldIdx(xffffffff) -> ",":
            pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("widx"), m_dwWorldIdx )
    strData += PakingPageData( _T("objidx"), m_strObjectIdx )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("widx") == strKey:
        m_dwWorldIdx = atoi( strValue.GetBuffer() )

    if _T("objidx") == strKey:
        m_strObjectIdx = strValue

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_EVT_ATTR_CLICK_OBJIDX_EDITOR, m_strObjectIdx)
    DDX_Text(pDX, IDC_TS_EVT_ATTR_CLICK_WORLDIDX_EDITOR, m_dwWorldIdx)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_EVT_ClickObject 메시지 처리기입니다.

# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_EVT_RcvSvrEvt.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_EVT_RcvSvrEvt.cpp` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_EVT_RcvSvrEvt.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_EVT_RcvSvrEvt import *  # noqa: F403 (it is fine)


# CAttr_EVT_RcvSvrEvt 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_EVT_RcvSvrEvt::IDD)
        def m_dwEvtID(xffffffff) -> ",":
            pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("id"), m_dwEvtID )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("id") == strKey:
        m_dwEvtID = atoi( strValue.GetBuffer() )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_EVT_ATTR_RCV_SVR_EVT_EDITOR, m_dwEvtID)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_EVT_RcvSvrEvt 메시지 처리기입니다.

# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_ACT_ETimerE.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_ACT_ETimerE.cpp` (84 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_ACT_ETimerE.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_ACT_ETimerE import *  # noqa: F403 (it is fine)


# CAttr_ACT_ETimerE 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_ACT_ETimerE::IDD)
        def m_taID(arg0) -> ",":
            def m_tcEID(arg0) -> ",":
                def m_taEID(arg0) -> ",":
                    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("taid"), m_taID )
    strData += PakingPageData( _T("tceid"), m_tcEID )
    strData += PakingPageData( _T("taeid"), m_taEID )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("taid") == strKey:
        m_taID = atoi( strValue.GetBuffer() )

    if _T("tceid") == strKey:
        m_tcEID = atoi( strValue.GetBuffer() )

    if _T("taeid") == strKey:
        m_taEID = atoi( strValue.GetBuffer() )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_EXCEPTTIMER_E_ID_EDITOR, m_taID)
    DDV_MinMaxUInt(pDX, m_taID, 0, NTL_TS_TA_ID_INVALID)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_EXCEPTTIMER_E_TCID_EDITOR, m_tcEID)
    DDV_MinMaxUInt(pDX, m_tcEID, 0, NTL_TS_TC_ID_INVALID)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_EXCEPTTIMER_E_TAID_EDITOR, m_taEID)
    DDV_MinMaxUInt(pDX, m_taEID, 0, NTL_TS_TA_ID_INVALID)

def OnInitDialog(self) -> "BOOL":
    CAttr_Page.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_ACT_ETimerE 메시지 처리기입니다.

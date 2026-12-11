# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_ACT_ConcCheck.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_ACT_ConcCheck.cpp` (101 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_ACT_ConcCheck.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_ACT_ConcCheck import *  # noqa: F403 (it is fine)


# CAttr_ACT_ConcCheck 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_ACT_ConcCheck::IDD)
        def m_taID(arg0) -> ",":
            def m_nConcCheckCnt() -> ",":
                def m_dwResetTime() -> ",":
                    def m_dwObjIdx(xffffffff) -> ",":
                        def m_dwExcTID(arg0) -> ",":
                            pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    if not UpdateData( True ):
        return CString()

    strData: "CString" = None

    strData += PakingPageData( _T("taid"), m_taID )

    strData += PakingPageData( _T("ccnt"), m_nConcCheckCnt )
    strData += PakingPageData( _T("rtime"), m_dwResetTime )
    strData += PakingPageData( _T("eobjidx"), m_dwObjIdx )
    strData += PakingPageData( _T("etsid"), m_dwExcTID )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("taid") == strKey:
        m_taID = atoi( strValue.GetBuffer() )
    elif _T("ccnt") == strKey:
        m_nConcCheckCnt = atoi( strValue.GetBuffer() )
    elif _T("rtime") == strKey:
        m_dwResetTime = atoi( strValue.GetBuffer() )
    elif _T("eobjidx") == strKey:
        m_dwObjIdx = atoi( strValue.GetBuffer() )
    elif _T("etsid") == strKey:
        m_dwExcTID = atoi( strValue.GetBuffer() )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_CONC_CHECK_ID_EDITOR, m_taID)
    DDV_MinMaxUInt(pDX, m_taID, 0, NTL_TS_TA_ID_INVALID)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_CONC_CHECK_CONCCHECK_CNT_EDITOR, m_nConcCheckCnt)
    DDV_MinMaxUInt(pDX, m_nConcCheckCnt, 1, 10)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_CONC_CHECK_CONCCHECK_RESETTIME_EDITOR, m_dwResetTime)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_CONC_CHECK_CONCCHECK_EXC_OBJIDX_EDITOR, m_dwObjIdx)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_CONC_CHECK_CONCCHECK_EXC_TID_EDITOR, m_dwExcTID)

def OnInitDialog(self) -> "BOOL":
    CAttr_Page.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.

    if m_strData.GetLength() > 0:
        SetPageData( m_strData )

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_ACT_ConcCheck 메시지 처리기입니다.

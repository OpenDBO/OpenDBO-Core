# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_ACT_ETimerS.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_ACT_ETimerS.cpp` (137 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_ACT_ETimerS.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_ACT_ETimerS import *  # noqa: F403 (it is fine)


# CAttr_ACT_ETimerS 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_ACT_ETimerS::IDD)
        def m_taID(arg0) -> ",":
            def m_dwWaitTime(xffffffff) -> ",":
                def m_tgID() -> ",":
                    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("taid"), m_taID )
    strData += PakingPageData( _T("sort"), m_ctrTimerSort.GetItemData( m_ctrTimerSort.GetCurSel() ) )
    strData += PakingPageData( _T("time"), m_dwWaitTime * 1000 )
    strData += PakingPageData( _T("tgid"), m_tgID )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("taid") == strKey:
        m_taID = atoi( strValue.GetBuffer() )
    elif _T("sort") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrTimerSort.GetCount()
        for i in range(0, nCnt):
            if m_ctrTimerSort.GetItemData( i ) == nValue:
                m_ctrTimerSort.SetCurSel( i )
                break
    elif _T("time") == strKey:
        m_dwWaitTime = atoi( strValue.GetBuffer() ) / 1000
    elif _T("tgid") == strKey:
        m_tgID = atoi( strValue.GetBuffer() )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_EXCEPTTIMER_S_ID_EDITOR, m_taID)
    DDV_MinMaxUInt(pDX, m_taID, 0, NTL_TS_TA_ID_INVALID)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_EXCEPTTIMER_TIMERSORT_COMBO, m_ctrTimerSort)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_EXCEPTTIMER_WTIME_EDITOR, m_dwWaitTime)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_EXCEPTTIMER_GROUPID_EDITOR, m_tgID)

    if m_ctrTimerSort.GetSafeHwnd():
        dwData = m_ctrTimerSort.GetItemData( m_ctrTimerSort.GetCurSel() )
        match dwData:
            case eEXCEPT_TIMER_SORT_LIMIT_TIMER:
                DDV_MinMaxUInt(pDX, m_tgID, NTL_TS_EXCEPT_TLIMT_GROUP_ID_BEGIN, NTL_TS_EXCEPT_TLIMT_GROUP_ID_END )
            break
            case eEXCEPT_TIMER_SORT_SERVER_TIMER:
                DDV_MinMaxUInt(pDX, m_tgID, NTL_TS_EXCEPT_SERVER_GROUP_ID_BEGIN, NTL_TS_EXCEPT_SERVER_GROUP_ID_END )
            break
            case eEXCEPT_TIMER_SORT_CLIENT_TIMER:
                DDV_MinMaxUInt(pDX, m_tgID, NTL_TS_EXCEPT_CLIENT_GROUP_ID_BEGIN, NTL_TS_EXCEPT_CLIENT_GROUP_ID_END )
            break
            case _:
                DDV_MinMaxUInt(pDX, m_tgID, 0, NTL_TS_TG_ID_INVALID)
            break
    else:
        DDV_MinMaxUInt(pDX, m_tgID, 0, NTL_TS_TG_ID_INVALID)

def OnInitDialog(self) -> "BOOL":
    CAttr_Page.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.

    m_ctrTimerSort.SetItemData( m_ctrTimerSort.AddString( _T("Server timer") ), eEXCEPT_TIMER_SORT_SERVER_TIMER )
    m_ctrTimerSort.SetItemData( m_ctrTimerSort.AddString( _T("Client timer") ), eEXCEPT_TIMER_SORT_CLIENT_TIMER )
    nIdx = m_ctrTimerSort.AddString( _T("Time limit timer") )
    m_ctrTimerSort.SetItemData( nIdx, eEXCEPT_TIMER_SORT_LIMIT_TIMER )
    m_ctrTimerSort.SetCurSel( nIdx )

    if m_strData.GetLength() > 0:
        SetPageData( m_strData )

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_ACT_ETimerS 메시지 처리기입니다.

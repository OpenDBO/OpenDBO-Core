# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_COND_SToCEvt.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_COND_SToCEvt.cpp` (86 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_COND_SToCEvt.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_COND_SToCEvt import *  # noqa: F403 (it is fine)


# CAttr_COND_SToCEvt 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_COND_SToCEvt::IDD)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("itype"), m_ctrSvrEvtType.GetItemData( m_ctrSvrEvtType.GetCurSel() ) )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("itype") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrSvrEvtType.GetCount()
        for i in range(0, nCnt):
            if m_ctrSvrEvtType.GetItemData( i ) == nValue:
                m_ctrSvrEvtType.SetCurSel( i )
                break

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_TS_COND_ATTR_STOCEVT_EVTTYPE_COMBO, m_ctrSvrEvtType)

def OnInitDialog(self) -> "BOOL":
    CAttr_Page.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.
    nIdx = m_ctrSvrEvtType.AddString( _T("Invalid") )
    m_ctrSvrEvtType.SetItemData( nIdx, eSTOC_EVT_DATA_TYPE_INVALID )
    m_ctrSvrEvtType.SetItemData( m_ctrSvrEvtType.AddString( _T("Mob kill") ), eSTOC_EVT_DATA_TYPE_MOB_KILL_CNT )
    m_ctrSvrEvtType.SetItemData( m_ctrSvrEvtType.AddString( _T("Mob item") ), eSTOC_EVT_DATA_TYPE_MOB_KILL_ITEM_CNT )
    m_ctrSvrEvtType.SetItemData( m_ctrSvrEvtType.AddString( _T("Item delivery") ), eSTOC_EVT_DATA_TYPE_DELIVERY_ITEM )
    m_ctrSvrEvtType.SetItemData( m_ctrSvrEvtType.AddString( _T("Object item") ), eSTOC_EVT_DATA_TYPE_OBJECT_ITEM )
    m_ctrSvrEvtType.SetItemData( m_ctrSvrEvtType.AddString( _T("Public item") ), eSTOC_EVT_DATA_TYPE_PUBLIC_MOB_ITEM_CNT )
    m_ctrSvrEvtType.SetItemData( m_ctrSvrEvtType.AddString( _T("Custom event") ), eSTOC_EVT_DATA_TYPE_CUSTOM_EVT_CNT )
    m_ctrSvrEvtType.SetItemData( m_ctrSvrEvtType.AddString( _T("Visit") ), eSTOC_EVT_DATA_TYPE_VISIT )
    m_ctrSvrEvtType.SetCurSel( nIdx )

    if m_strData.GetLength() > 0:
        SetPageData( m_strData )

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_COND_SToCEvt 메시지 처리기입니다.

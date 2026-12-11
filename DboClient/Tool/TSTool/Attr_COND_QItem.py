# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_COND_QItem.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_COND_QItem.cpp` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_COND_QItem.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_COND_QItem import *  # noqa: F403 (it is fine)


# CAttr_COND_QItem 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_COND_QItem::IDD)
        def m_dwItemIdx(xffffffff) -> ",":
            def m_nItemCnt() -> ",":
                pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("ct"), m_ctrlCheckType.GetItemData( m_ctrlCheckType.GetCurSel() ) )
    strData += PakingPageData( _T("iidx"), m_dwItemIdx )
    strData += PakingPageData( _T("icnt"), m_nItemCnt )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("ct") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrlCheckType.GetCount()
        for i in range(0, nCnt):
            if m_ctrlCheckType.GetItemData( i ) == nValue:
                m_ctrlCheckType.SetCurSel( i )
                break
    elif _T("iidx") == strKey:
        m_dwItemIdx = atoi( strValue.GetBuffer() )
    elif _T("icnt") == strKey:
        m_nItemCnt = atoi( strValue.GetBuffer() )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_TS_COND_ATTR_QITEM_CHECK_TYPE_COMBO, m_ctrlCheckType)
    DDX_Text(pDX, IDC_TS_COND_ATTR_QITEM_ITEMIDX_EDITOR, m_dwItemIdx)
    DDX_Text(pDX, IDC_TS_COND_ATTR_QITEM_ITEMCNT_EDITOR, m_nItemCnt)

def OnInitDialog(self) -> "BOOL":
    CAttr_Page.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.

    m_ctrlCheckType.SetItemData( m_ctrlCheckType.AddString( _T("Equal") ), eQUEST_ITEM_CHECK_TYPE_EQUAL )
    m_ctrlCheckType.SetItemData( m_ctrlCheckType.AddString( _T("Less") ), eQUEST_ITEM_CHECK_TYPE_LESS )
    nIdx = m_ctrlCheckType.AddString( _T("More") )
    m_ctrlCheckType.SetItemData( nIdx, eQUEST_ITEM_CHECK_TYPE_MORE )
    m_ctrlCheckType.SetCurSel( nIdx )

    if m_strData.GetLength() > 0:
        SetPageData( m_strData )

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_COND_QItem 메시지 처리기입니다.

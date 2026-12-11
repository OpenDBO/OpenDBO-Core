# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_EVT_RB.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_EVT_RB.cpp` (90 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_EVT_RB.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_EVT_RB import *  # noqa: F403 (it is fine)


# CAttr_EVT_RB 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_EVT_RB::IDD)
        def m_dwRBTblIdx(xffffffff) -> ",":
            pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("idx"), m_dwRBTblIdx )

    m_dwRBCondition = eRB_COND_FLAG_INVALID
    if m_ctrPrivateEnter.GetCheck() == BST_CHECKED:
        m_dwRBCondition |= eRB_COND_FLAG_PRIVATE_ENTER
    if m_ctrPrivateWin.GetCheck() == BST_CHECKED:
        m_dwRBCondition |= eRB_COND_FLAG_PRIVATE_WIN
    if m_ctrPartyEnter.GetCheck() == BST_CHECKED:
        m_dwRBCondition |= eRB_COND_FLAG_PARTY_ENTER
    if m_ctrPartyWin.GetCheck() == BST_CHECKED:
        m_dwRBCondition |= eRB_COND_FLAG_PARTY_WIN

    strData += PakingPageData( _T("cond"), m_dwRBCondition )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("idx") == strKey:
        m_dwRBTblIdx = atoi( strValue.GetBuffer() )

    if _T("cond") == strKey:
        dwRBCondition = atoi( strValue.GetBuffer() )

        if dwRBCondition & eRB_COND_FLAG_PRIVATE_ENTER:
            m_ctrPrivateEnter.SetCheck( BST_CHECKED )
        if dwRBCondition & eRB_COND_FLAG_PRIVATE_WIN:
            m_ctrPrivateWin.SetCheck( BST_CHECKED )
        if dwRBCondition & eRB_COND_FLAG_PARTY_ENTER:
            m_ctrPartyEnter.SetCheck( BST_CHECKED )
        if dwRBCondition & eRB_COND_FLAG_PARTY_WIN:
            m_ctrPartyWin.SetCheck( BST_CHECKED )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_EVT_ATTR_RB_TBL_IDX_EDITOR, m_dwRBTblIdx)

    DDX_Control(pDX, IDC_TS_EVT_ATTR_RB_PRIVATE_ENTER_CHECK, m_ctrPrivateEnter )
    DDX_Control(pDX, IDC_TS_EVT_ATTR_RB_PRIVATE_WIN_CHECK, m_ctrPrivateWin )
    DDX_Control(pDX, IDC_TS_EVT_ATTR_RB_PARTY_ENTER_CHECK, m_ctrPartyEnter )
    DDX_Control(pDX, IDC_TS_EVT_ATTR_RB_PARTY_WIN_CHECK, m_ctrPartyWin )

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


        # CAttr_EVT_RB 메시지 처리기입니다.

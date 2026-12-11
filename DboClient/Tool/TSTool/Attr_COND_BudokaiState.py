# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_COND_BudokaiState.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_COND_BudokaiState.cpp` (107 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_COND_BudokaiState.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_COND_BudokaiState import *  # noqa: F403 (it is fine)
from NtlBudokai import *  # noqa: F403 (it is fine)


# CAttr_COND_BudokaiState 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_COND_BudokaiState::IDD)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("st"), m_ctrState.GetItemData( m_ctrState.GetCurSel() ) )
    strData += PakingPageData( _T("md"), m_ctrMode.GetItemData( m_ctrMode.GetCurSel() ) )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("st") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrState.GetCount()
        for i in range(0, nCnt):
            if m_ctrState.GetItemData( i ) == nValue:
                m_ctrState.SetCurSel( i )
                break
    elif _T("md") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrMode.GetCount()
        for i in range(0, nCnt):
            if m_ctrMode.GetItemData( i ) == nValue:
                m_ctrMode.SetCurSel( i )
                break

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_TS_COND_ATTR_MAIN_STATE_COMBO, m_ctrState)
    DDX_Control(pDX, IDC_TS_COND_ATTR_MODE_COMBO, m_ctrMode)


def OnInitDialog(self) -> "BOOL":
    CAttr_Page.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.

    nIdx: "int" = None

    m_ctrState.SetItemData( m_ctrState.AddString( _T("Budokai closed") ), eTS_BUDOKAI_STATE_CLOSE )
    nIdx = m_ctrState.AddString( _T("Budokai open") )
    m_ctrState.SetItemData( nIdx, eTS_BUDOKAI_STATE_OPEN )
    m_ctrState.SetCurSel( nIdx )

    m_ctrMode.SetItemData( m_ctrMode.AddString( _T("Adult") ), eTS_BUDOKAI_MODE_ADULT )
    m_ctrMode.SetItemData( m_ctrMode.AddString( _T("Junior") ), eTS_BUDOKAI_MODE_CHILD )
    nIdx = m_ctrMode.AddString( _T("All") )
    m_ctrMode.SetItemData( nIdx, eTS_BUDOKAI_MODE_ALL )
    m_ctrMode.SetCurSel( nIdx )

    if m_strData.GetLength() > 0:
        SetPageData( m_strData )

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_COND_BudokaiState 메시지 처리기입니다.

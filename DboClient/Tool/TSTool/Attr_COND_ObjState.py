# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_COND_ObjState.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_COND_ObjState.cpp` (126 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_COND_ObjState.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_COND_ObjState import *  # noqa: F403 (it is fine)


# CAttr_COND_ObjState 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_COND_ObjState::IDD)
        def m_dwWorldIdx(xffffffff) -> ",":
            def m_dwObjectIdx(xffffffff) -> ",":
                pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("widx"), m_dwWorldIdx )
    strData += PakingPageData( _T("oidx"), m_dwObjectIdx )
    strData += PakingPageData( _T("mstate"), m_ctrMainState.GetItemData( m_ctrMainState.GetCurSel() ) )
    strData += PakingPageData( _T("osh"), m_ctrObjShowHide.GetItemData( m_ctrObjShowHide.GetCurSel() ) )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("widx") == strKey:
        m_dwWorldIdx = atoi( strValue.GetBuffer() )
    elif _T("oidx") == strKey:
        m_dwObjectIdx = atoi( strValue.GetBuffer() )
    elif _T("mstate") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrMainState.GetCount()
        for i in range(0, nCnt):
            if m_ctrMainState.GetItemData( i ) == nValue:
                m_ctrMainState.SetCurSel( i )
                break
    elif _T("osh") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrObjShowHide.GetCount()
        for i in range(0, nCnt):
            if m_ctrObjShowHide.GetItemData( i ) == nValue:
                m_ctrObjShowHide.SetCurSel( i )
                break

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_COND_ATTR_OBJSTATE_WORLD_ID_EDITOR, m_dwWorldIdx)
    DDX_Text(pDX, IDC_TS_COND_ATTR_OBJSTATE_OBJECT_ID_EDITOR, m_dwObjectIdx)
    DDX_Control(pDX, IDC_TS_COND_ATTR_OBJSTATE_MAIN_STATE_COMBO, m_ctrMainState)
    DDX_Control(pDX, IDC_TS_COND_ATTR_OBJSTATE_OBJECT_SHOW_HIDE_COMBO, m_ctrObjShowHide)

def OnInitDialog(self) -> "BOOL":
    CAttr_Page.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.

    nIdx = m_ctrMainState.AddString( _T("Ignore") )
    m_ctrMainState.SetItemData( nIdx, CDboTSCheckObjState.eMAIN_STATE_IGNORE )
    m_ctrMainState.SetItemData( m_ctrMainState.AddString( _T("0") ), CDboTSCheckObjState.eMAIN_STATE_0 )
    m_ctrMainState.SetItemData( m_ctrMainState.AddString( _T("1") ), CDboTSCheckObjState.eMAIN_STATE_1 )
    m_ctrMainState.SetItemData( m_ctrMainState.AddString( _T("2") ), CDboTSCheckObjState.eMAIN_STATE_2 )
    m_ctrMainState.SetItemData( m_ctrMainState.AddString( _T("3") ), CDboTSCheckObjState.eMAIN_STATE_3 )
    m_ctrMainState.SetItemData( m_ctrMainState.AddString( _T("4") ), CDboTSCheckObjState.eMAIN_STATE_4 )
    m_ctrMainState.SetItemData( m_ctrMainState.AddString( _T("5") ), CDboTSCheckObjState.eMAIN_STATE_5 )
    m_ctrMainState.SetItemData( m_ctrMainState.AddString( _T("6") ), CDboTSCheckObjState.eMAIN_STATE_6 )
    m_ctrMainState.SetItemData( m_ctrMainState.AddString( _T("7") ), CDboTSCheckObjState.eMAIN_STATE_7 )
    m_ctrMainState.SetItemData( m_ctrMainState.AddString( _T("8") ), CDboTSCheckObjState.eMAIN_STATE_8 )
    m_ctrMainState.SetItemData( m_ctrMainState.AddString( _T("9") ), CDboTSCheckObjState.eMAIN_STATE_9 )
    m_ctrMainState.SetCurSel( nIdx )

    nIdx = m_ctrObjShowHide.AddString( _T("Ignore") )
    m_ctrObjShowHide.SetItemData( nIdx, CDboTSCheckObjState.SUB_STATE_OBJECT_IGNORE )
    m_ctrObjShowHide.SetItemData( m_ctrObjShowHide.AddString( _T("Hide") ), CDboTSCheckObjState.SUB_STATE_OBJECT_HIDE )
    m_ctrObjShowHide.SetItemData( m_ctrObjShowHide.AddString( _T("Show") ), CDboTSCheckObjState.SUB_STATE_OBJECT_SHOW )
    m_ctrObjShowHide.SetCurSel( nIdx )

    if m_strData.GetLength() > 0:
        SetPageData( m_strData )

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_COND_ObjState 메시지 처리기입니다.

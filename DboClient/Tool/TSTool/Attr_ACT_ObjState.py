# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_ACT_ObjState.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_ACT_ObjState.cpp` (156 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_ACT_ObjState.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_ACT_ObjState import *  # noqa: F403 (it is fine)


# CAttr_ACT_ObjState 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_ACT_ObjState::IDD)
        def m_taID(arg0) -> ",":
            def m_dwWorldIdx(xffffffff) -> ",":
                def m_dwObjectIdx(xffffffff) -> ",":
                    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("taid"), m_taID )
    strData += PakingPageData( _T("widx"), m_dwWorldIdx )
    strData += PakingPageData( _T("oidx"), m_dwObjectIdx )
    strData += PakingPageData( _T("mstate"), m_ctrMainState.GetItemData( m_ctrMainState.GetCurSel() ) )
    strData += PakingPageData( _T("osh_sh"), m_ctrObjShowHide.GetItemData( m_ctrObjShowHide.GetCurSel() ) )
    strData += PakingPageData( _T("osh_uc"), m_ctrObjCheckUncheck.GetItemData( m_ctrObjCheckUncheck.GetCurSel() ) )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("taid") == strKey:
        m_taID = atoi( strValue.GetBuffer() )
    elif _T("widx") == strKey:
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
    elif _T("osh_sh") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrObjShowHide.GetCount()
        for i in range(0, nCnt):
            if m_ctrObjShowHide.GetItemData( i ) == nValue:
                m_ctrObjShowHide.SetCurSel( i )
                break
    elif _T("osh_uc") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrObjCheckUncheck.GetCount()
        for i in range(0, nCnt):
            if m_ctrObjCheckUncheck.GetItemData( i ) == nValue:
                m_ctrObjCheckUncheck.SetCurSel( i )
                break

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_OBJSTATE_ID_EDITOR, m_taID)
    DDV_MinMaxUInt(pDX, m_taID, 0, NTL_TS_TA_ID_INVALID)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_OBJSTATE_WORLD_ID_EDITOR, m_dwWorldIdx)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_OBJSTATE_OBJECT_ID_EDITOR, m_dwObjectIdx)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_OBJSTATE_MAIN_STATE_COMBO, m_ctrMainState)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_OBJSTATE_OBJECT_SHOW_HIDE_COMBO, m_ctrObjShowHide)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_OBJSTATE_OBJECT_CHECK_UNCHECK_COMBO, m_ctrObjCheckUncheck)

def OnInitDialog(self) -> "BOOL":
    CAttr_Page.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.

    nIdx = m_ctrMainState.AddString( _T("Ignore") )
    m_ctrMainState.SetItemData( nIdx, CDboTSActObjState.eMAIN_STATE_IGNORE )
    m_ctrMainState.SetItemData( m_ctrMainState.AddString( _T("0") ), CDboTSActObjState.eMAIN_STATE_0 )
    m_ctrMainState.SetItemData( m_ctrMainState.AddString( _T("1") ), CDboTSActObjState.eMAIN_STATE_1 )
    m_ctrMainState.SetItemData( m_ctrMainState.AddString( _T("2") ), CDboTSActObjState.eMAIN_STATE_2 )
    m_ctrMainState.SetItemData( m_ctrMainState.AddString( _T("3") ), CDboTSActObjState.eMAIN_STATE_3 )
    m_ctrMainState.SetItemData( m_ctrMainState.AddString( _T("4") ), CDboTSActObjState.eMAIN_STATE_4 )
    m_ctrMainState.SetItemData( m_ctrMainState.AddString( _T("5") ), CDboTSActObjState.eMAIN_STATE_5 )
    m_ctrMainState.SetItemData( m_ctrMainState.AddString( _T("6") ), CDboTSActObjState.eMAIN_STATE_6 )
    m_ctrMainState.SetItemData( m_ctrMainState.AddString( _T("7") ), CDboTSActObjState.eMAIN_STATE_7 )
    m_ctrMainState.SetItemData( m_ctrMainState.AddString( _T("8") ), CDboTSActObjState.eMAIN_STATE_8 )
    m_ctrMainState.SetItemData( m_ctrMainState.AddString( _T("9") ), CDboTSActObjState.eMAIN_STATE_9 )
    m_ctrMainState.SetCurSel( nIdx )

    m_ctrObjShowHide.SetItemData( m_ctrObjShowHide.AddString( _T("Hide") ), CDboTSActObjState.SUB_STATE_OBJECT_SH_HIDE )
    m_ctrObjShowHide.SetItemData( m_ctrObjShowHide.AddString( _T("Show") ), CDboTSActObjState.SUB_STATE_OBJECT_SH_SHOW )
    nIdx = m_ctrObjShowHide.AddString( _T("Ignore") )
    m_ctrObjShowHide.SetItemData( nIdx, CDboTSActObjState.SUB_STATE_OBJECT_SH_IGNORE )
    m_ctrObjShowHide.SetCurSel( nIdx )

    m_ctrObjCheckUncheck.SetItemData( m_ctrObjCheckUncheck.AddString( _T("Check") ), CDboTSActObjState.eSUB_STATE_OBJECT_UC_CHECK )
    m_ctrObjCheckUncheck.SetItemData( m_ctrObjCheckUncheck.AddString( _T("Uncheck") ), CDboTSActObjState.eSUB_STATE_OBJECT_UC_UNCHECK )
    nIdx = m_ctrObjCheckUncheck.AddString( _T("Ignore") )
    m_ctrObjCheckUncheck.SetItemData( nIdx, CDboTSActObjState.eSUB_STATE_OBJECT_UC_IGNORE )
    m_ctrObjCheckUncheck.SetCurSel( nIdx )

    if m_strData.GetLength() > 0:
        SetPageData( m_strData )

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_ACT_ObjState 메시지 처리기입니다.

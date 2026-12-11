# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_ACT_OpenWindow.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_ACT_OpenWindow.cpp` (194 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# CAttr_ACT_OpenWindow.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_ACT_OpenWindow import *  # noqa: F403 (it is fine)


# CAttr_ACT_OpenWindow 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_ACT_OpenWindow::IDD)
        def m_nCurSelIndex() -> ",":
            def m_taID(arg0) -> ",":
                def m_dwTblIdx(xffffffff) -> ",":
                    m_defMapList[eWINDOW_TYPE_INVALID].push_back( IDC_TS_ACT_ATTR_OPENWINDOW_TBLIDX_STATIC )
                    m_defMapList[eWINDOW_TYPE_INVALID].push_back( IDC_TS_ACT_ATTR_OPENWINDOW_TBLIDX_EDITOR )

                    m_defMapList[eWINDOW_TYPE_TUTORIALHINT].push_back( IDC_TS_ACT_ATTR_OPENWINDOW_TBLIDX_STATIC )
                    m_defMapList[eWINDOW_TYPE_TUTORIALHINT].push_back( IDC_TS_ACT_ATTR_OPENWINDOW_TBLIDX_EDITOR )

                    #m_defMapList[eWINDOW_TYPE_HELP].push_back( IDC_TS_ACT_ATTR_OPENWINDOW_TBLIDX_STATIC );
                    #m_defMapList[eWINDOW_TYPE_HELP].push_back( IDC_TS_ACT_ATTR_OPENWINDOW_TBLIDX_EDITOR );

                    #m_defMapList[eWINDOW_TYPE_INVENTORY].push_back( IDC_TS_ACT_ATTR_OPENWINDOW_TBLIDX_STATIC );
                    #m_defMapList[eWINDOW_TYPE_INVENTORY].push_back( IDC_TS_ACT_ATTR_OPENWINDOW_TBLIDX_EDITOR );

                    #m_defMapList[eWINDOW_TYPE_SKILL].push_back( IDC_TS_ACT_ATTR_OPENWINDOW_TBLIDX_STATIC );
                    #m_defMapList[eWINDOW_TYPE_SKILL].push_back( IDC_TS_ACT_ATTR_OPENWINDOW_TBLIDX_EDITOR );

                    #m_defMapList[eWINDOW_TYPE_CHARINFO].push_back( IDC_TS_ACT_ATTR_OPENWINDOW_TBLIDX_STATIC );
                    #m_defMapList[eWINDOW_TYPE_CHARINFO].push_back( IDC_TS_ACT_ATTR_OPENWINDOW_TBLIDX_EDITOR );

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("taid"), m_taID )

    if m_ctrShowBtn.GetCheck() == BST_CHECKED:
        strData += PakingPageData( _T("show"), 1 )
    else:
        strData += PakingPageData( _T("show"), 0 )

    strData += PakingPageData( _T("wtype"), m_ctrWindowTypeCombo.GetItemData( m_ctrWindowTypeCombo.GetCurSel() ) )

    strData += PakingPageData( _T("tblidx"), m_dwTblIdx )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("taid") == strKey:
        m_taID = atoi( strValue.GetBuffer() )
    elif _T("show") == strKey:
        bShow = atoi( strValue.GetBuffer() )

        if bShow:
            m_ctrShowBtn.SetCheck( BST_CHECKED )
        else:
            m_ctrShowBtn.SetCheck( BST_UNCHECKED )
    elif _T("wtype") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrWindowTypeCombo.GetCount()
        for i in range(0, nCnt):
            if m_ctrWindowTypeCombo.GetItemData( i ) == nValue:
                m_ctrWindowTypeCombo.SetCurSel( i )
                break
    elif _T("tblidx") == strKey:
        m_dwTblIdx = atoi( strValue.GetBuffer() )

def InitData(self) -> None:
    m_dwTblIdx = 0xffffffff

    UpdateData( False )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_OPENWINDOW_ID_EDITOR, m_taID)
    DDV_MinMaxUInt(pDX, m_taID, 0, NTL_TS_TA_ID_INVALID)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_OPENWINDOW_SHOW_CHECKBOX, m_ctrShowBtn)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_OPENWINDOW_WINDOW_TYPE_COMBO, m_ctrWindowTypeCombo)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_OPENWINDOW_TBLIDX_EDITOR, m_dwTblIdx)

def OnInitDialog(self) -> "BOOL":
    CAttr_Page.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.

    m_ctrShowBtn.SetCheck( BST_CHECKED )

    m_ctrWindowTypeCombo.SetItemData( m_ctrWindowTypeCombo.AddString( _T("Tutorial hint window") ), eWINDOW_TYPE_TUTORIALHINT )
    m_ctrWindowTypeCombo.SetItemData( m_ctrWindowTypeCombo.AddString( _T("Help window") ), eWINDOW_TYPE_HELP )
    m_ctrWindowTypeCombo.SetItemData( m_ctrWindowTypeCombo.AddString( _T("Inventory window") ), eWINDOW_TYPE_INVENTORY )
    m_ctrWindowTypeCombo.SetItemData( m_ctrWindowTypeCombo.AddString( _T("Skill window") ), eWINDOW_TYPE_SKILL )
    nIdx = m_ctrWindowTypeCombo.AddString( _T("Character info window") )
    m_ctrWindowTypeCombo.SetItemData( nIdx, eWINDOW_TYPE_CHARINFO )
    m_ctrWindowTypeCombo.SetCurSel( nIdx )

    it = m_defMapList[eWINDOW_TYPE_INVALID].begin()
    while True:  # was: for(; it != m_defMapList[eWINDOW_TYPE_INVALID].end(); ++it)  TODO(snake): figure out what this loop does
        GetDlgItem( *it ).ShowWindow( SW_HIDE )

    if m_strData.GetLength() > 0:
        SetPageData( m_strData )

    OnCbnSelchangeTsActAttrOpenWindowCombo()

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeTsActAttrOpenWindowCombo):
        def END_MESSAGE_MAP():


            # CAttr_ACT_OpenWindow 메시지 처리기입니다.
            def OnCbnSelchangeTsActAttrOpenWindowCombo(self) -> None:
                if -1 != m_nCurSelIndex:
                    dwData = m_ctrWindowTypeCombo.GetItemData( m_nCurSelIndex )

                    if m_defMapList.end() != m_defMapList.find( dwData ):
                        it = m_defMapList[dwData].begin()
                        while True:  # was: for(; it != m_defMapList[dwData].end(); ++it)  TODO(snake): figure out what this loop does
                            GetDlgItem( *it ).ShowWindow( SW_HIDE )

                    InitData()

                m_nCurSelIndex = m_ctrWindowTypeCombo.GetCurSel()
                if CB_ERR != m_nCurSelIndex:
                    dwData = m_ctrWindowTypeCombo.GetItemData( m_nCurSelIndex )

                    if m_defMapList.end() != m_defMapList.find( dwData ):
                        it = m_defMapList[dwData].begin()
                        while True:  # was: for(; it != m_defMapList[dwData].end(); ++it)  TODO(snake): figure out what this loop does
                            GetDlgItem( *it ).ShowWindow( SW_SHOW )
                    else:
                        m_nCurSelIndex = -1
                else:
                    m_nCurSelIndex = -1

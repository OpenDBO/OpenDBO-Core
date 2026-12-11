# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_COND_SSM.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_COND_SSM.cpp` (120 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_COND_SSM.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_COND_SSM import *  # noqa: F403 (it is fine)


# CAttr_COND_SSM 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_COND_SSM::IDD)
        def m_dwValue(xffffffff) -> ",":
            pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("op"), m_ctrOPType.GetItemData( m_ctrOPType.GetCurSel() ) )
    strData += PakingPageData( _T("ssmid"), m_ctrSSMId.GetItemData( m_ctrSSMId.GetCurSel() ) )
    strData += PakingPageData( _T("var"), m_dwValue )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("op") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrOPType.GetCount()
        for i in range(0, nCnt):
            if m_ctrOPType.GetItemData( i ) == nValue:
                m_ctrOPType.SetCurSel( i )
                break
    elif _T("ssmid") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrSSMId.GetCount()
        for i in range(0, nCnt):
            if m_ctrSSMId.GetItemData( i ) == nValue:
                m_ctrSSMId.SetCurSel( i )
                break
    elif _T("var") == strKey:
        m_dwValue = atoi( strValue.GetBuffer() )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_TS_COND_ATTR_SSM_OPTYPE_COMBO, m_ctrOPType)
    DDX_Control(pDX, IDC_TS_COND_ATTR_SSM_SLOTID_COMBO, m_ctrSSMId)
    DDX_Text(pDX, IDC_TS_COND_ATTR_SSM_VARIABLE_EDITOR, m_dwValue)

def OnInitDialog(self) -> "BOOL":
    CAttr_Page.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.
    m_ctrOPType.SetItemData( m_ctrOPType.AddString( _T("Equal") ), eSSM_OP_TYPE_EQUAL )
    m_ctrOPType.SetItemData( m_ctrOPType.AddString( _T("Not equal") ), eSSM_OP_TYPE_NOT_EQUAL )
    m_ctrOPType.SetItemData( m_ctrOPType.AddString( _T("Less") ), eSSM_OP_TYPE_LESS )
    m_ctrOPType.SetItemData( m_ctrOPType.AddString( _T("Less equal") ), eSSM_OP_TYPE_LESS_EQUAL )
    m_ctrOPType.SetItemData( m_ctrOPType.AddString( _T("More") ), eSSM_OP_TYPE_MORE )
    m_ctrOPType.SetItemData( m_ctrOPType.AddString( _T("More equal") ), eSSM_OP_TYPE_MORE_EQUAL )
    nIdx = m_ctrOPType.AddString( _T("Invalid") )
    m_ctrOPType.SetItemData( nIdx, eSSM_ID_INVALID )
    m_ctrOPType.SetCurSel( nIdx )

    m_ctrSSMId.SetItemData( m_ctrSSMId.AddString( _T("Slot 0") ), eSSM_ID_0 )
    m_ctrSSMId.SetItemData( m_ctrSSMId.AddString( _T("Slot 1") ), eSSM_ID_1 )
    m_ctrSSMId.SetItemData( m_ctrSSMId.AddString( _T("Slot 2") ), eSSM_ID_2 )
    m_ctrSSMId.SetItemData( m_ctrSSMId.AddString( _T("Slot 3") ), eSSM_ID_3 )
    m_ctrSSMId.SetItemData( m_ctrSSMId.AddString( _T("Slot 4") ), eSSM_ID_4 )
    m_ctrSSMId.SetItemData( m_ctrSSMId.AddString( _T("Slot 5") ), eSSM_ID_5 )
    m_ctrSSMId.SetItemData( m_ctrSSMId.AddString( _T("Slot 6") ), eSSM_ID_6 )
    m_ctrSSMId.SetItemData( m_ctrSSMId.AddString( _T("Slot 7") ), eSSM_ID_7 )
    nIdx = m_ctrSSMId.AddString( _T("Invalid") )
    m_ctrSSMId.SetItemData( nIdx, eSSM_ID_INVALID )
    m_ctrSSMId.SetCurSel( nIdx )

    if m_strData.GetLength() > 0:
        SetPageData( m_strData )

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_COND_SSM 메시지 처리기입니다.

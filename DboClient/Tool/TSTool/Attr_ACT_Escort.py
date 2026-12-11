# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_ACT_Escort.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_ACT_Escort.cpp` (141 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_ACT_Escort.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_ACT_Escort import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlDirection import *  # noqa: F403 (it is fine)


# CAttr_ACT_Escort 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_ACT_Escort::IDD)
        def m_taID(arg0) -> ",":
            def m_dwNPCTblIdx(xffffffff) -> ",":
                pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("taid"), m_taID )
    strData += PakingPageData( _T("start"), m_ctrStartType.GetItemData( m_ctrStartType.GetCurSel() ) )
    strData += PakingPageData( _T("etype"), m_ctrEscortType.GetItemData( m_ctrEscortType.GetCurSel() ) )
    strData += PakingPageData( _T("tsshare"), m_ctrShareType.GetItemData( m_ctrShareType.GetCurSel() ) )
    strData += PakingPageData( _T("tblidx"), m_dwNPCTblIdx )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("taid") == strKey:
        m_taID = atoi( strValue.GetBuffer() )
    elif _T("start") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrStartType.GetCount()
        for i in range(0, nCnt):
            if m_ctrStartType.GetItemData( i ) == nValue:
                m_ctrStartType.SetCurSel( i )
                break
    elif _T("etype") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrEscortType.GetCount()
        for i in range(0, nCnt):
            if m_ctrEscortType.GetItemData( i ) == nValue:
                m_ctrEscortType.SetCurSel( i )
                break
    elif _T("tsshare") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrShareType.GetCount()
        for i in range(0, nCnt):
            if m_ctrShareType.GetItemData( i ) == nValue:
                m_ctrShareType.SetCurSel( i )
                break
    elif _T("tblidx") == strKey:
        m_dwNPCTblIdx = atoi( strValue.GetBuffer() )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_ESCORT_ID_EDITOR, m_taID)
    DDV_MinMaxUInt(pDX, m_taID, 0, NTL_TS_TA_ID_INVALID)

    DDX_Control(pDX, IDC_TS_ACT_ATTR_ESCORT_START_COMBO, m_ctrStartType)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_ESCORT_TYPE_COMBO, m_ctrEscortType)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_ESCORT_SHARETYPE_COMBO, m_ctrShareType)

    DDX_Text(pDX, IDC_TS_ACT_ATTR_ESCORT_NPCTBLIDX_EDITOR, m_dwNPCTblIdx)

def OnInitDialog(self) -> "BOOL":
    CAttr_Page.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.
    m_ctrStartType.SetItemData( m_ctrStartType.AddString( _T("End") ), 0 )
    nIdx = m_ctrStartType.AddString( _T("Start") )
    m_ctrStartType.SetItemData( nIdx, 1 )
    m_ctrStartType.SetCurSel( nIdx )

    m_ctrEscortType.SetItemData( m_ctrEscortType.AddString( _T("Follow") ), ESCORT_TYPE_TARGET_FOLLOW )
    nIdx = m_ctrEscortType.AddString( _T("Under escort") )
    m_ctrEscortType.SetItemData( nIdx, ESCORT_TYPE_UNDER_ESCORT )
    m_ctrEscortType.SetCurSel( nIdx )

    m_ctrShareType.SetItemData( m_ctrShareType.AddString( _T("Personal only") ), SHARE_INDIVISUAL )
    nIdx = m_ctrShareType.AddString( _T("Party shared") )
    m_ctrShareType.SetItemData( nIdx, SHARE_PARTY )
    m_ctrShareType.SetCurSel( nIdx )

    if m_strData.GetLength() > 0:
        SetPageData( m_strData )

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_ACT_Escort 메시지 처리기입니다.

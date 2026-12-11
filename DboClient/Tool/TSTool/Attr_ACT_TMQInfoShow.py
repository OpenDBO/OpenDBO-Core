# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_ACT_TMQInfoShow.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_ACT_TMQInfoShow.cpp` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_ACT_TMQInfoShow.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_ACT_TMQInfoShow import *  # noqa: F403 (it is fine)
from NtlTimeQuest import *  # noqa: F403 (it is fine)


# CAttr_ACT_TMQInfoShow 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_ACT_TMQInfoShow::IDD)
        def m_taID(arg0) -> ",":
            pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("taid"), m_taID )
    strData += PakingPageData( _T("itype"), m_ctrInfoType.GetItemData( m_ctrInfoType.GetCurSel() ) )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("taid") == strKey:
        m_taID = atoi( strValue.GetBuffer() )
    elif _T("itype") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrInfoType.GetCount()
        for i in range(0, nCnt):
            if m_ctrInfoType.GetItemData( i ) == nValue:
                m_ctrInfoType.SetCurSel( i )
                break

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)

    DDX_Text(pDX, IDC_TS_ACT_ATTR_TMQINFOSHOW_ID_EDITOR, m_taID)
    DDV_MinMaxUInt(pDX, m_taID, 0, NTL_TS_TA_ID_INVALID)

    DDX_Control(pDX, IDC_TS_ACT_ATTR_TMQINFOSHOW_INFOTYPE_COMBO, m_ctrInfoType)

def OnInitDialog(self) -> "BOOL":
    CAttr_Page.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.
    m_ctrInfoType.SetItemData( m_ctrInfoType.AddString( _T("Scenario") ), TIMEQUEST_INFORMATION_TYPE_SCENARIO )
    m_ctrInfoType.SetItemData( m_ctrInfoType.AddString( _T("Stage") ), TIMEQUEST_INFORMATION_TYPE_STAGE )
    nIdx = m_ctrInfoType.AddString( _T("Invalid") )
    m_ctrInfoType.SetItemData( nIdx, INVALID_TIMEQUEST_INFORMATION_TYPE )
    m_ctrInfoType.SetCurSel( nIdx )

    if m_strData.GetLength() > 0:
        SetPageData( m_strData )

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_ACT_TMQInfoShow 메시지 처리기입니다.

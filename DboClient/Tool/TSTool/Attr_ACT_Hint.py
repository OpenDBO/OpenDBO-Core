# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_ACT_Hint.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_ACT_Hint.cpp` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_ACT_Hint.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_ACT_Hint import *  # noqa: F403 (it is fine)


# CAttr_ACT_Hint 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_ACT_Hint::IDD)
        def m_taID(arg0) -> ",":
            def m_dwHintIdx(xffffffff) -> ",":
                pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("taid"), m_taID )
    strData += PakingPageData( _T("type"), m_ctrHintType.GetItemData( m_ctrHintType.GetCurSel() ) )
    strData += PakingPageData( _T("idx"), m_dwHintIdx )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("taid") == strKey:
        m_taID = atoi( strValue.GetBuffer() )
    elif _T("type") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrHintType.GetCount()
        for i in range(0, nCnt):
            if m_ctrHintType.GetItemData( i ) == nValue:
                m_ctrHintType.SetCurSel( i )
                break
    elif _T("idx") == strKey:
        m_dwHintIdx = atoi( strValue.GetBuffer() )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_HINT_ID_EDITOR, m_taID)
    DDV_MinMaxUInt(pDX, m_taID, 0, NTL_TS_TA_ID_INVALID)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_HINT_HINT_TYPE_COMBO, m_ctrHintType)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_HINT_HINT_IDX_EDITOR, m_dwHintIdx)

def OnInitDialog(self) -> "BOOL":
    CAttr_Page.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.

    m_ctrHintType.SetItemData( m_ctrHintType.AddString( _T("Guide") ), 1/*HINTICON_GUIDE*/ )
    m_ctrHintType.SetItemData( m_ctrHintType.AddString( _T("Help") ), 0/*HINTICON_HELP*/ )
    m_ctrHintType.SetCurSel( 0 )

    if m_strData.GetLength() > 0:
        SetPageData( m_strData )

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_ACT_Hint 메시지 처리기입니다.

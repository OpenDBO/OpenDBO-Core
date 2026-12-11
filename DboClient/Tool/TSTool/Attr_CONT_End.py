# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_CONT_End.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_CONT_End.cpp` (88 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_CONT_End.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_CONT_End import *  # noqa: F403 (it is fine)


# CAttr_CONT_End 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_CONT_End::IDD)
        def m_tcID(arg0) -> ",":
            pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("cid"), m_tcID )
    strData += PakingPageData( _T("type"), m_ctlEndType.GetItemData( m_ctlEndType.GetCurSel() ) )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("cid") == strKey:
        m_tcID = atoi( strValue.GetBuffer() )
    elif _T("type") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctlEndType.GetCount()
        for i in range(0, nCnt):
            if m_ctlEndType.GetItemData( i ) == nValue:
                m_ctlEndType.SetCurSel( i )
                break

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_CONT_ATTR_END_ID_EDITOR, m_tcID)
    DDV_MinMaxUInt(pDX, m_tcID, 0, NTL_TS_TC_ID_INVALID)
    DDX_Control(pDX, IDC_TS_CONT_ATTR_END_ENDTYPE_COMBO, m_ctlEndType)

def OnInitDialog(self) -> "BOOL":
    CAttr_Page.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.
    m_ctlEndType.SetItemData( m_ctlEndType.AddString( _T("Complete") ), eEND_TYPE_COMPLETE )
    nSel = m_ctlEndType.AddString( _T("Not progress") )
    m_ctlEndType.SetItemData( nSel, eEND_TYPE_NOT_PROGRESS )
    m_ctlEndType.SetCurSel( nSel )

    if m_strData.GetLength() > 0:
        SetPageData( m_strData )

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_CONT_End 메시지 처리기입니다.

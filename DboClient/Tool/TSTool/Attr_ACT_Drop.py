# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_ACT_Drop.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_ACT_Drop.cpp` (97 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_ACT_Drop.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_ACT_Drop import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlDirection import *  # noqa: F403 (it is fine)


# CAttr_ACT_Drop 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_ACT_Drop::IDD)
        def m_taID(arg0) -> ",":
            def m_dwProbTblIdx(xffffffff) -> ",":
                pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("taid"), m_taID )
    strData += PakingPageData( _T("ptype"), m_ctrPermissionTypeCtrl.GetItemData( m_ctrPermissionTypeCtrl.GetCurSel() ) )
    strData += PakingPageData( _T("tblidx"), m_dwProbTblIdx )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("taid") == strKey:
        m_taID = atoi( strValue.GetBuffer() )
    elif _T("ptype") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrPermissionTypeCtrl.GetCount()
        for i in range(0, nCnt):
            if m_ctrPermissionTypeCtrl.GetItemData( i ) == nValue:
                m_ctrPermissionTypeCtrl.SetCurSel( i )
                break
    elif _T("tblidx") == strKey:
        m_dwProbTblIdx = atoi( strValue.GetBuffer() )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_DROP_ID_EDITOR, m_taID)
    DDV_MinMaxUInt(pDX, m_taID, 0, NTL_TS_TA_ID_INVALID)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_DROP_PERMISSION_TYPE_COMBO, m_ctrPermissionTypeCtrl)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_DROP_PROBTBLIDX_EDITOR, m_dwProbTblIdx)

def OnInitDialog(self) -> "BOOL":
    CAttr_Page.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.
    m_ctrPermissionTypeCtrl.SetItemData( m_ctrPermissionTypeCtrl.AddString( _T("Personal") ), eQUEST_DROP_PERMISSION_TYPE_PERSONAL )
    nIdx = m_ctrPermissionTypeCtrl.AddString( _T("Party") )
    m_ctrPermissionTypeCtrl.SetItemData( nIdx, eQUEST_DROP_PERMISSION_TYPE_PARTY )
    m_ctrPermissionTypeCtrl.SetCurSel( nIdx )

    if m_strData.GetLength() > 0:
        SetPageData( m_strData )

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_ACT_Drop 메시지 처리기입니다.

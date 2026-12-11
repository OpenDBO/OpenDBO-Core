# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_EVT_ScoutUse.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_EVT_ScoutUse.cpp` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_EVT_ScoutUse.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_EVT_ScoutUse import *  # noqa: F403 (it is fine)


# CAttr_EVT_ScoutUse 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_EVT_ScoutUse::IDD)
        def m_dwItemIdx(xffffffff) -> ",":
            def m_dwTargetIdx(xffffffff) -> ",":
                pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("idx"), m_dwItemIdx )
    strData += PakingPageData( _T("tt"), m_ctrTargetTypeCombo.GetItemData( m_ctrTargetTypeCombo.GetCurSel() ) )
    strData += PakingPageData( _T("tidx"), m_dwTargetIdx )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("idx") == strKey:
        m_dwItemIdx = atoi( strValue.GetBuffer() )
    elif _T("tt") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrTargetTypeCombo.GetCount()
        for i in range(0, nCnt):
            if m_ctrTargetTypeCombo.GetItemData( i ) == nValue:
                m_ctrTargetTypeCombo.SetCurSel( i )
                break
    elif _T("tidx") == strKey:
        m_dwTargetIdx = atoi( strValue.GetBuffer() )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_EVT_ATTR_SCOUTER_USE_EDITOR, m_dwItemIdx)
    DDX_Control(pDX, IDC_TS_EVT_ATTR_SCOUTER_USE_TARGET_TYPE_COMBO, m_ctrTargetTypeCombo )
    DDX_Text(pDX, IDC_TS_EVT_ATTR_SCOUTER_USE_TARGET_IDX_EDITOR, m_dwTargetIdx)

def OnInitDialog(self) -> "BOOL":
    CAttr_Page.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.
    m_ctrTargetTypeCombo.SetItemData( m_ctrTargetTypeCombo.AddString( _T("Mob") ), eEVENT_SCOUTER_TARGET_TYPE_MOB )
    m_ctrTargetTypeCombo.SetItemData( m_ctrTargetTypeCombo.AddString( _T("NPC") ), eEVENT_SCOUTER_TARGET_TYPE_NPC )
    m_ctrTargetTypeCombo.SetItemData( m_ctrTargetTypeCombo.AddString( _T("Avatar") ), eEVENT_SCOUTER_TARGET_TYPE_AVATAR )
    nIdx = m_ctrTargetTypeCombo.AddString( _T("All") )
    m_ctrTargetTypeCombo.SetItemData( nIdx, eEVENT_SCOUTER_TARGET_TYPE_ALL )
    m_ctrTargetTypeCombo.SetCurSel( nIdx )

    if m_strData.GetLength() > 0:
        SetPageData( m_strData )

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_EVT_ScoutUse 메시지 처리기입니다.

# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_ACT_Dir.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_ACT_Dir.cpp` (109 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_ACT_Dir.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_ACT_Dir import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlDirection import *  # noqa: F403 (it is fine)


# CAttr_ACT_Dir 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_ACT_Dir::IDD)
        def m_taID(arg0) -> ",":
            def m_dwRange() -> ",":
                def m_TblIdx(xffffffff) -> ",":
                    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("taid"), m_taID )
    strData += PakingPageData( _T("rng"), m_dwRange )
    strData += PakingPageData( _T("type"), m_ctrType.GetItemData( m_ctrType.GetCurSel() ) )
    strData += PakingPageData( _T("idx"), m_TblIdx )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("taid") == strKey:
        m_taID = atoi( strValue.GetBuffer() )
    elif _T("rng") == strKey:
        m_dwRange = atoi( strValue.GetBuffer() )
    elif _T("type") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrType.GetCount()
        for i in range(0, nCnt):
            if m_ctrType.GetItemData( i ) == nValue:
                m_ctrType.SetCurSel( i )
                break
    elif _T("idx") == strKey:
        m_TblIdx = atof( strValue.GetBuffer() )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_DIR_ID_EDITOR, m_taID)
    DDV_MinMaxUInt(pDX, m_taID, 0, NTL_TS_TA_ID_INVALID)

    DDX_Text(pDX, IDC_TS_ACT_ATTR_DIR_RANGE_EDITOR, m_dwRange)

    DDX_Control(pDX, IDC_TS_ACT_ATTR_DIR_DIRTYPE_COMBO, m_ctrType)

    DDX_Text(pDX, IDC_TS_ACT_ATTR_DIR_DIRTBLIDX_EDITOR, m_TblIdx)

def OnInitDialog(self) -> "BOOL":
    CAttr_Page.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.
    m_ctrType.SetItemData( m_ctrType.AddString( _T("Flash") ), DIRECTION_FLASH )
    m_ctrType.SetItemData( m_ctrType.AddString( _T("Cinematic") ), DIRECTION_CINEMATIC )
    m_ctrType.SetItemData( m_ctrType.AddString( _T("Play") ), DIRECTION_PLAY )
    nIdx = m_ctrType.AddString( _T("Invalid") )
    m_ctrType.SetItemData( nIdx, INVALID_DIRECTION_TYPE )
    m_ctrType.SetCurSel( nIdx )

    if m_strData.GetLength() > 0:
        SetPageData( m_strData )

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_ACT_Dir 메시지 처리기입니다.

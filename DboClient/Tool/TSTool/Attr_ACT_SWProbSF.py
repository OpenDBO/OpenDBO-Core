# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_ACT_SWProbSF.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_ACT_SWProbSF.cpp` (90 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_ACT_SWProbSF.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_ACT_SWProbSF import *  # noqa: F403 (it is fine)


# CAttr_ACT_SWProbSF 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_ACT_SWProbSF::IDD)
        def m_taID(arg0) -> ",":
            def m_fProb(f) -> ",":
                def m_dwSuccessBID(xffffffff) -> ",":
                    def m_dwFailBID(xffffffff) -> ",":
                        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("taid"), m_taID )
    strData += PakingPageData( _T("prob"), m_fProb )
    strData += PakingPageData( _T("sbi"), m_dwSuccessBID )
    strData += PakingPageData( _T("fbi"), m_dwFailBID )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("taid") == strKey:
        m_taID = atoi( strValue.GetBuffer() )
    elif _T("prob") == strKey:
        m_fProb = atof( strValue.GetBuffer() )
    elif _T("sbi") == strKey:
        m_dwSuccessBID = atoi( strValue.GetBuffer() )
    elif _T("fbi") == strKey:
        m_dwFailBID = atoi( strValue.GetBuffer() )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_SWPROBSF_ID_EDITOR, m_taID)
    DDV_MinMaxUInt(pDX, m_taID, 0, NTL_TS_TA_ID_INVALID)

    DDX_Text(pDX, IDC_TS_ACT_ATTR_SWPROBSF_PROB_EDITOR, m_fProb)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_SWPROBSF_SUCCESS_EDITOR, m_dwSuccessBID)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_SWPROBSF_FAIL_EDITOR, m_dwFailBID)

def OnInitDialog(self) -> "BOOL":
    CAttr_Page.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.

    if m_strData.GetLength() > 0:
        SetPageData( m_strData )

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_ACT_SWProbSF 메시지 처리기입니다.

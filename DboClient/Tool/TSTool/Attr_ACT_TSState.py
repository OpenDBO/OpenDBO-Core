# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_ACT_TSState.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_ACT_TSState.cpp` (123 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_ACT_Cin.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_ACT_TSState import *  # noqa: F403 (it is fine)


# CAttr_ACT_TSState 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_ACT_TSState::IDD)
        def m_taID(arg0) -> ",":
            pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("taid"), m_taID )

    if m_ctrTypeAddBtn.GetCheck() == BST_CHECKED:
        strData += PakingPageData( _T("type"), eTSSTATE_TYPE_ADD )
    else:
        strData += PakingPageData( _T("type"), eTSSTATE_TYPE_REMOVE )

    dwState = 0
    dwState |= (m_ctrTSFailed.GetCheck() == BST_CHECKED) ? eTS_SVR_STATE_FAILED : 0
    strData += PakingPageData( _T("state"), dwState )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("taid") == strKey:
        m_taID = atoi( strValue.GetBuffer() )

    if _T("type") == strKey:
        dwType = atoi( strValue.GetBuffer() )

        if eTSSTATE_TYPE_ADD == dwType:
            m_ctrTypeAddBtn.SetCheck( BST_CHECKED )
            m_ctrTypeRemoveBtn.SetCheck( BST_UNCHECKED )
        else:
            m_ctrTypeAddBtn.SetCheck( BST_UNCHECKED )
            m_ctrTypeRemoveBtn.SetCheck( BST_CHECKED )

    if _T("state") == strKey:
        dwState = atoi( strValue.GetBuffer() )

        if dwState & eTS_SVR_STATE_FAILED:
            m_ctrTSFailed.SetCheck( BST_CHECKED )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_TSSTATE_ID_EDITOR, m_taID)
    DDV_MinMaxUInt(pDX, m_taID, 0, NTL_TS_TA_ID_INVALID)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_TSSTATE_TYPE_ADD_CHECK, m_ctrTypeAddBtn)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_TSSTATE_TYPE_REMOVE_CHECK, m_ctrTypeRemoveBtn)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_TSSTATE_FAILED_CHECK, m_ctrTSFailed)

def OnInitDialog(self) -> "BOOL":
    CAttr_Page.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.
    m_ctrTypeAddBtn.SetCheck( BST_CHECKED )
    m_ctrTypeRemoveBtn.SetCheck( BST_UNCHECKED )

    m_ctrTSFailed.SetCheck( BST_UNCHECKED )

    if m_strData.GetLength() > 0:
        SetPageData( m_strData )

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedTsActAttrTsstateTypeAddCheck):
        def ON_BN_CLICKED(arg0, OnBnClickedTsActAttrTsstateTypeRemoveCheck):
            def END_MESSAGE_MAP():


                # CAttr_ACT_TSState 메시지 처리기입니다.

                def OnBnClickedTsActAttrTsstateTypeAddCheck(self) -> None:
                    if m_ctrTypeAddBtn.GetCheck() == BST_CHECKED:
                        m_ctrTypeRemoveBtn.SetCheck( BST_UNCHECKED )

def OnBnClickedTsActAttrTsstateTypeRemoveCheck(self) -> None:
    if m_ctrTypeRemoveBtn.GetCheck() == BST_CHECKED:
        m_ctrTypeAddBtn.SetCheck( BST_UNCHECKED )

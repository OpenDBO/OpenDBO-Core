# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_ACT_QItem.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_ACT_QItem.cpp` (224 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_ACT_QItem.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_ACT_QItem import *  # noqa: F403 (it is fine)


# CAttr_ACT_QItem 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_ACT_QItem::IDD)
        def m_taID(arg0) -> ",":
            def m_dwItemIdx0(xffffffff) -> ",":
                def m_nItemCnt0() -> ",":
                    def m_fItemProb0(f) -> ",":
                        def m_dwItemIdx1(xffffffff) -> ",":
                            def m_nItemCnt1() -> ",":
                                def m_fItemProb1(f) -> ",":
                                    def m_dwItemIdx2(xffffffff) -> ",":
                                        def m_nItemCnt2() -> ",":
                                            def m_fItemProb2(f) -> ",":
                                                pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("taid"), m_taID )

    if m_ctrCreateBtn.GetCheck() == BST_CHECKED:
        strData += PakingPageData( _T("type"), eQITEM_TYPE_CREATE )
    elif m_ctrDeleteBtn.GetCheck() == BST_CHECKED:
        strData += PakingPageData( _T("type"), eQITEM_TYPE_DELETE )

    if 0xffffffff != m_dwItemIdx0:
        strData += PakingPageData( _T("iidx0"), m_dwItemIdx0 )
        strData += PakingPageData( _T("icnt0"), m_nItemCnt0 )
        strData += PakingPageData( _T("iprob0"), m_fItemProb0 )
    if 0xffffffff != m_dwItemIdx1:
        strData += PakingPageData( _T("iidx1"), m_dwItemIdx1 )
        strData += PakingPageData( _T("icnt1"), m_nItemCnt1 )
        strData += PakingPageData( _T("iprob1"), m_fItemProb1 )
    if 0xffffffff != m_dwItemIdx2:
        strData += PakingPageData( _T("iidx2"), m_dwItemIdx2 )
        strData += PakingPageData( _T("icnt2"), m_nItemCnt2 )
        strData += PakingPageData( _T("iprob2"), m_fItemProb2 )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("taid") == strKey:
        m_taID = atoi( strValue.GetBuffer() )
    elif _T("type") == strKey:
        eType = atoi( strValue.GetBuffer() )

        if eQITEM_TYPE_CREATE == eType:
            m_ctrCreateBtn.SetCheck( BST_CHECKED )
            m_ctrDeleteBtn.SetCheck( BST_UNCHECKED )
        elif eQITEM_TYPE_DELETE == eType:
            m_ctrCreateBtn.SetCheck( BST_UNCHECKED )
            m_ctrDeleteBtn.SetCheck( BST_CHECKED )
    elif _T("iidx0") == strKey:
        m_dwItemIdx0 = atoi( strValue.GetBuffer() )
    elif _T("icnt0") == strKey:
        m_nItemCnt0 = atoi( strValue.GetBuffer() )
    elif _T("iprob0") == strKey:
        m_fItemProb0 = atof( strValue.GetBuffer() )
    elif _T("iidx1") == strKey:
        m_dwItemIdx1 = atoi( strValue.GetBuffer() )
    elif _T("icnt1") == strKey:
        m_nItemCnt1 = atoi( strValue.GetBuffer() )
    elif _T("iprob1") == strKey:
        m_fItemProb1 = atof( strValue.GetBuffer() )
    elif _T("iidx2") == strKey:
        m_dwItemIdx2 = atoi( strValue.GetBuffer() )
    elif _T("icnt2") == strKey:
        m_nItemCnt2 = atoi( strValue.GetBuffer() )
    elif _T("iprob2") == strKey:
        m_fItemProb2 = atof( strValue.GetBuffer() )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_QITEM_ID_EDITOR, m_taID)
    DDV_MinMaxUInt(pDX, m_taID, 0, NTL_TS_TA_ID_INVALID)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_QITEM_CREATE_CHECK, m_ctrCreateBtn)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_QITEM_DELETE_CHECK, m_ctrDeleteBtn)

    DDX_Text(pDX, IDC_TS_ACT_ATTR_QITEM_0_ITEMIDX_EDITOR, m_dwItemIdx0)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_QITEM_0_ITEMCNT_EDITOR, m_nItemCnt0)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_QITEM_0_ITEMPROB_EDITOR, m_fItemProb0)
    DDV_MinMaxFloat( pDX, m_fItemProb0, 0., 1.)

    DDX_Text(pDX, IDC_TS_ACT_ATTR_QITEM_1_ITEMIDX_EDITOR, m_dwItemIdx1)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_QITEM_1_ITEMCNT_EDITOR, m_nItemCnt1)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_QITEM_1_ITEMPROB_EDITOR, m_fItemProb1)
    DDV_MinMaxFloat( pDX, m_fItemProb1, 0., 1.)

    DDX_Text(pDX, IDC_TS_ACT_ATTR_QITEM_2_ITEMIDX_EDITOR, m_dwItemIdx2)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_QITEM_2_ITEMCNT_EDITOR, m_nItemCnt2)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_QITEM_2_ITEMPROB_EDITOR, m_fItemProb2)
    DDV_MinMaxFloat( pDX, m_fItemProb2, 0., 1.)

    DDX_Control(pDX, IDC_TS_ACT_ATTR_QITEM_DELETE_ALL_BTN, m_ctrDelAllBtn)

def OnInitDialog(self) -> "BOOL":
    CAttr_Page.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.
    m_ctrCreateBtn.SetCheck( BST_CHECKED )
    m_ctrDeleteBtn.SetCheck( BST_UNCHECKED )

    m_ctrDelAllBtn.ShowWindow( SW_HIDE )

    if m_strData.GetLength() > 0:
        SetPageData( m_strData )

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedTsActAttrQitemCreateCheck):
        def ON_BN_CLICKED(arg0, OnBnClickedTsActAttrQitemDeleteCheck):
            def ON_BN_CLICKED(arg0, OnBnClickedTsActAttrQitemDeleteAllBtn):
                def END_MESSAGE_MAP():


                    # CAttr_ACT_QItem 메시지 처리기입니다.

                    def OnBnClickedTsActAttrQitemCreateCheck(self) -> None:
                        # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
                        if BST_CHECKED == m_ctrCreateBtn.GetCheck():
                            m_ctrDelAllBtn.ShowWindow( SW_HIDE )

                            m_ctrDeleteBtn.SetCheck( BST_UNCHECKED )
                        else:
                            m_ctrDelAllBtn.ShowWindow( SW_SHOW )

                            m_ctrDeleteBtn.SetCheck( BST_CHECKED )

def OnBnClickedTsActAttrQitemDeleteCheck(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    if BST_CHECKED == m_ctrDeleteBtn.GetCheck():
        m_ctrDelAllBtn.ShowWindow( SW_SHOW )

        m_ctrCreateBtn.SetCheck( BST_UNCHECKED )
    else:
        m_ctrDelAllBtn.ShowWindow( SW_HIDE )

        m_ctrCreateBtn.SetCheck( BST_CHECKED )

def OnBnClickedTsActAttrQitemDeleteAllBtn(self) -> None:
    m_nItemCnt0 = 255
    m_fItemProb0 = 1.

    m_nItemCnt1 = 255
    m_fItemProb1 = 1.

    m_nItemCnt2 = 255
    m_fItemProb2 = 1.

    UpdateData( False )

# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_ACT_Item.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_ACT_Item.cpp` (213 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_ACT_Item.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_ACT_Item import *  # noqa: F403 (it is fine)


# CAttr_ACT_Item 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_ACT_Item::IDD)
        def m_taID(arg0) -> ",":
            def m_dwItemIdx0(xffffffff) -> ",":
                def m_dwItemIdx1(xffffffff) -> ",":
                    def m_dwItemIdx2(xffffffff) -> ",":
                        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("taid"), m_taID )

    if m_ctrCreateBtn.GetCheck() == BST_CHECKED:
        strData += PakingPageData( _T("type"), eTSITEM_TYPE_CREATE )
    elif m_ctrDeleteBtn.GetCheck() == BST_CHECKED:
        strData += PakingPageData( _T("type"), eTSITEM_TYPE_DELETE )

    if 0xffffffff != m_dwItemIdx0:
        strData += PakingPageData( _T("stype0"), m_ctrSType0.GetItemData( m_ctrSType0.GetCurSel() ) )
        strData += PakingPageData( _T("iidx0"), m_dwItemIdx0 )
    if 0xffffffff != m_dwItemIdx1:
        strData += PakingPageData( _T("stype1"), m_ctrSType1.GetItemData( m_ctrSType1.GetCurSel() ) )
        strData += PakingPageData( _T("iidx1"), m_dwItemIdx1 )
    if 0xffffffff != m_dwItemIdx2:
        strData += PakingPageData( _T("stype2"), m_ctrSType2.GetItemData( m_ctrSType2.GetCurSel() ) )
        strData += PakingPageData( _T("iidx2"), m_dwItemIdx2 )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("taid") == strKey:
        m_taID = atoi( strValue.GetBuffer() )
    elif _T("type") == strKey:
        eType = atoi( strValue.GetBuffer() )

        if eTSITEM_TYPE_CREATE == eType:
            m_ctrCreateBtn.SetCheck( BST_CHECKED )
            m_ctrDeleteBtn.SetCheck( BST_UNCHECKED )
        elif eTSITEM_TYPE_DELETE == eType:
            m_ctrCreateBtn.SetCheck( BST_UNCHECKED )
            m_ctrDeleteBtn.SetCheck( BST_CHECKED )
    elif _T("stype0") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrSType0.GetCount()
        for i in range(0, nCnt):
            if m_ctrSType0.GetItemData( i ) == nValue:
                m_ctrSType0.SetCurSel( i )
                break
    elif _T("iidx0") == strKey:
        m_dwItemIdx0 = atoi( strValue.GetBuffer() )
    elif _T("stype1") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrSType1.GetCount()
        for i in range(0, nCnt):
            if m_ctrSType1.GetItemData( i ) == nValue:
                m_ctrSType1.SetCurSel( i )
                break
    elif _T("iidx1") == strKey:
        m_dwItemIdx1 = atoi( strValue.GetBuffer() )
    elif _T("stype2") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrSType2.GetCount()
        for i in range(0, nCnt):
            if m_ctrSType2.GetItemData( i ) == nValue:
                m_ctrSType2.SetCurSel( i )
                break
    elif _T("iidx2") == strKey:
        m_dwItemIdx2 = atoi( strValue.GetBuffer() )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_ITEM_ID_EDITOR, m_taID)
    DDV_MinMaxUInt(pDX, m_taID, 0, NTL_TS_TA_ID_INVALID)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_ITEM_CREATE_CHECK, m_ctrCreateBtn)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_ITEM_DELETE_CHECK, m_ctrDeleteBtn)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_ITEM_0_ITEMSLOTTYPE_COMBO, m_ctrSType0)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_ITEM_0_ITEMIDX_EDITOR, m_dwItemIdx0)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_ITEM_1_ITEMSLOTTYPE_COMBO, m_ctrSType1)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_ITEM_1_ITEMIDX_EDITOR, m_dwItemIdx1)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_ITEM_2_ITEMSLOTTYPE_COMBO, m_ctrSType2)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_ITEM_2_ITEMIDX_EDITOR, m_dwItemIdx2)

def OnInitDialog(self) -> "BOOL":
    CAttr_Page.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.
    m_ctrCreateBtn.SetCheck( BST_CHECKED )
    m_ctrDeleteBtn.SetCheck( BST_UNCHECKED )

    nIdx: "int" = None

    m_ctrSType0.SetItemData( m_ctrSType0.AddString( _T("Equip") ), eTSITEM_SLOT_TYPE_EQUIP )
    m_ctrSType0.SetItemData( m_ctrSType0.AddString( _T("Parts") ), eTSITEM_SLOT_TYPE_PARTS )
    nIdx = m_ctrSType0.AddString( _T("Bag") ); m_ctrSType0.SetItemData( nIdx, eTSITEM_SLOT_TYPE_BAG )
    m_ctrSType0.SetCurSel( nIdx )

    m_ctrSType1.SetItemData( m_ctrSType1.AddString( _T("Equip") ), eTSITEM_SLOT_TYPE_EQUIP )
    m_ctrSType1.SetItemData( m_ctrSType1.AddString( _T("Parts") ), eTSITEM_SLOT_TYPE_PARTS )
    nIdx = m_ctrSType1.AddString( _T("Bag") ); m_ctrSType1.SetItemData( nIdx, eTSITEM_SLOT_TYPE_BAG )
    m_ctrSType1.SetCurSel( nIdx )

    m_ctrSType2.SetItemData( m_ctrSType2.AddString( _T("Equip") ), eTSITEM_SLOT_TYPE_EQUIP )
    m_ctrSType2.SetItemData( m_ctrSType2.AddString( _T("Parts") ), eTSITEM_SLOT_TYPE_PARTS )
    nIdx = m_ctrSType2.AddString( _T("Bag") ); m_ctrSType2.SetItemData( nIdx, eTSITEM_SLOT_TYPE_BAG )
    m_ctrSType2.SetCurSel( nIdx )

    if m_strData.GetLength() > 0:
        SetPageData( m_strData )

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedTsActAttrItemCreateCheck):
        def ON_BN_CLICKED(arg0, OnBnClickedTsActAttrItemDeleteCheck):
            def END_MESSAGE_MAP():


                # CAttr_ACT_Item 메시지 처리기입니다.

                def OnBnClickedTsActAttrItemCreateCheck(self) -> None:
                    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
                    if BST_CHECKED == m_ctrCreateBtn.GetCheck():
                        m_ctrDeleteBtn.SetCheck( BST_UNCHECKED )
                    else:
                        m_ctrDeleteBtn.SetCheck( BST_CHECKED )

def OnBnClickedTsActAttrItemDeleteCheck(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    if BST_CHECKED == m_ctrDeleteBtn.GetCheck():
        m_ctrCreateBtn.SetCheck( BST_UNCHECKED )
    else:
        m_ctrCreateBtn.SetCheck( BST_CHECKED )

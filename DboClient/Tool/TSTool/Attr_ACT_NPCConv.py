# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_ACT_NPCConv.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_ACT_NPCConv.cpp` (104 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_ACT_NPCConv.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_ACT_NPCConv import *  # noqa: F403 (it is fine)


# CAttr_ACT_NPCConv 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_ACT_NPCConv::IDD)
        def m_taID(arg0) -> ",":
            def m_dwNPCIdx(xffffffff) -> ",":
                def m_uiConv(xffffffff) -> ",":
                    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("taid"), m_taID )
    strData += PakingPageData( _T("ctype"), m_ctrConvType.GetItemData( m_ctrConvType.GetCurSel() ) )
    strData += PakingPageData( _T("idx"), m_dwNPCIdx )
    strData += PakingPageData( _T("conv"), m_uiConv )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("taid") == strKey:
        m_taID = atoi( strValue.GetBuffer() )
    elif _T("ctype") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrConvType.GetCount()
        for i in range(0, nCnt):
            if m_ctrConvType.GetItemData( i ) == nValue:
                m_ctrConvType.SetCurSel( i )
                break
    elif _T("idx") == strKey:
        m_dwNPCIdx = atoi( strValue.GetBuffer() )
    elif _T("conv") == strKey:
        m_uiConv = atoi( strValue.GetBuffer() )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_NPCCONV_ID_EDITOR, m_taID)
    DDV_MinMaxUInt(pDX, m_taID, 0, NTL_TS_TA_ID_INVALID)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_NPCCONV_NPCCONV_TYPE_COMBO, m_ctrConvType)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_NPCCONV_INDEX_EDITOR, m_dwNPCIdx)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_NPCCONV_CONV_EDITOR, m_uiConv)
    DDV_MinMaxUInt(pDX, m_uiConv, 0, 0xffffffff)

def OnInitDialog(self) -> "BOOL":
    CAttr_Page.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.
    m_ctrConvType.SetItemData( m_ctrConvType.AddString( _T("Dialog") ), eNPCCONV_TYPE_DIALOGBOX )
    m_ctrConvType.SetItemData( m_ctrConvType.AddString( _T("Tool tip") ), eNPCCONV_TYPE_TOOLTIP )
    nIdx = m_ctrConvType.AddString( _T("Invalid") )
    m_ctrConvType.SetItemData( nIdx, eNPCCONV_TYPE_INVALID )
    m_ctrConvType.SetCurSel( nIdx )

    if m_strData.GetLength() > 0:
        SetPageData( m_strData )

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_ACT_NPCConv 메시지 처리기입니다.

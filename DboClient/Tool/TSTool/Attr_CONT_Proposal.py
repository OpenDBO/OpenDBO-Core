# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_CONT_Proposal.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_CONT_Proposal.cpp` (165 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_CONT_Proposal.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_CONT_Proposal import *  # noqa: F403 (it is fine)


# CAttr_CONT_Proposal 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_CONT_Proposal::IDD)
        def m_tcID(arg0) -> ",":
            def m_uiTitle(xffffffff) -> ",":
                def m_uiArea(xffffffff) -> ",":
                    def m_uiGoal(xffffffff) -> ",":
                        def m_uiGrade(xffffffff) -> ",":
                            def m_uiSort(xffffffff) -> ",":
                                def m_uiContents(xffffffff) -> ",":
                                    def m_tcRewardID(arg0) -> ",":
                                        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("cid"), m_tcID )
    if m_ctrDisplaySummary.GetCheck() == BST_CHECKED:
        strData += PakingPageData( _T("ds"), 1 )
    else:
        strData += PakingPageData( _T("ds"), 0 )
    strData += PakingPageData( _T("title"), m_uiTitle )
    strData += PakingPageData( _T("area"), m_uiArea )
    strData += PakingPageData( _T("goal"), m_uiGoal )
    strData += PakingPageData( _T("grade"), m_uiGrade )
    strData += PakingPageData( _T("gtype"), m_ctrGradeType.GetItemData( m_ctrGradeType.GetCurSel() ) )
    strData += PakingPageData( _T("sort"), m_uiSort )
    strData += PakingPageData( _T("cont"), m_uiContents )
    strData += PakingPageData( _T("rwd"), m_tcRewardID )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("cid") == strKey:
        m_tcID = atoi( strValue.GetBuffer() )
    elif _T("ds") == strKey:
        if atoi( strValue.GetBuffer() ) == 0:
            m_ctrDisplaySummary.SetCheck( BST_UNCHECKED )
        else:
            m_ctrDisplaySummary.SetCheck( BST_CHECKED )
    elif _T("title") == strKey:
        m_uiTitle = atoi( strValue.GetBuffer() )
    elif _T("area") == strKey:
        m_uiArea = atoi( strValue.GetBuffer() )
    elif _T("goal") == strKey:
        m_uiGoal = atoi( strValue.GetBuffer() )
    elif _T("grade") == strKey:
        m_uiGrade = atoi( strValue.GetBuffer() )
    elif _T("gtype") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrGradeType.GetCount()
        for i in range(0, nCnt):
            if m_ctrGradeType.GetItemData( i ) == nValue:
                m_ctrGradeType.SetCurSel( i )
                break
    elif _T("sort") == strKey:
        m_uiSort = atoi( strValue.GetBuffer() )
    elif _T("cont") == strKey:
        m_uiContents = atoi( strValue.GetBuffer() )
    elif _T("rwd") == strKey:
        m_tcRewardID = atoi( strValue.GetBuffer() )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_TS_CONT_ATTR_PROPOSAL_DISPLAY_SUMMARY_CHECK, m_ctrDisplaySummary)
    DDX_Text(pDX, IDC_TS_CONT_ATTR_PROPOSAL_ID_EDITOR, m_tcID)
    DDV_MinMaxUInt(pDX, m_tcID, 0, NTL_TS_TC_ID_INVALID)
    DDX_Text(pDX, IDC_TS_CONT_ATTR_PROPOSAL_TITLE_EDITOR, m_uiTitle)
    DDV_MinMaxUInt(pDX, m_uiTitle, 0, 0xffffffff)
    DDX_Text(pDX, IDC_TS_CONT_ATTR_PROPOSAL_AREA_EDITOR, m_uiArea)
    DDV_MinMaxUInt(pDX, m_uiArea, 0, 0xffffffff)
    DDX_Text(pDX, IDC_TS_CONT_ATTR_PROPOSAL_GOAL_EDITOR, m_uiGoal)
    DDV_MinMaxUInt(pDX, m_uiGoal, 0, 0xffffffff)
    DDX_Text(pDX, IDC_TS_CONT_ATTR_PROPOSAL_GRADE_EDITOR, m_uiGrade)
    DDV_MinMaxUInt(pDX, m_uiGrade, 0, 0xffffffff)
    DDX_Control(pDX, IDC_TS_CONT_ATTR_PROPOSAL_GRADE_COMBO, m_ctrGradeType)
    DDX_Text(pDX, IDC_TS_CONT_ATTR_PROPOSAL_SORT_EDITOR, m_uiSort)
    DDV_MinMaxUInt(pDX, m_uiSort, 0, 0xffffffff)
    DDX_Text(pDX, IDC_TS_CONT_ATTR_PROPOSAL_CONTENTS_EDITOR, m_uiContents)
    DDV_MinMaxUInt(pDX, m_uiContents, 0, 0xffffffff)
    DDX_Text(pDX, IDC_TS_CONT_ATTR_PROPOSAL_REWARD_ID_EDITOR, m_tcRewardID)
    DDV_MinMaxUInt(pDX, m_tcRewardID, 0, NTL_TS_TC_ID_INVALID)


def OnInitDialog(self) -> "BOOL":
    CAttr_Page.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.
    m_ctrDisplaySummary.SetCheck( BST_CHECKED )

    m_ctrGradeType.SetItemData( m_ctrGradeType.AddString( _T("Very easy") ), eGRADE_TYPE_VERY_EASY )
    m_ctrGradeType.SetItemData( m_ctrGradeType.AddString( _T("Easy") ), eGRADE_TYPE_EASY )
    m_ctrGradeType.SetItemData( m_ctrGradeType.AddString( _T("Normal") ), eGRADE_TYPE_NORMAL )
    m_ctrGradeType.SetItemData( m_ctrGradeType.AddString( _T("Hard") ), eGRADE_TYPE_HARD )
    m_ctrGradeType.SetItemData( m_ctrGradeType.AddString( _T("Very hard") ), eGRADE_TYPE_VERY_HARD )
    m_ctrGradeType.SetItemData( m_ctrGradeType.AddString( _T("Impossible") ), eGRADE_TYPE_IMPOSSIBLE )
    nIdx = m_ctrGradeType.AddString( _T("Invalid") )
    m_ctrGradeType.SetItemData( nIdx, eGRADE_TYPE_INVALID )
    m_ctrGradeType.SetCurSel( nIdx )

    if m_strData.GetLength() > 0:
        SetPageData( m_strData )

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_CONT_Proposal 메시지 처리기입니다.

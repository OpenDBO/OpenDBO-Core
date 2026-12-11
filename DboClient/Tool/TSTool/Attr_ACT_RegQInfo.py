# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_ACT_RegQInfo.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_ACT_RegQInfo.cpp` (381 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_ACT_RegQInfo.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_ACT_RegQInfo import *  # noqa: F403 (it is fine)


# CAttr_ACT_RegQInfo 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_ACT_RegQInfo::IDD)
        def m_taID(arg0) -> ",":
            def m_uiTitle(xffffffff) -> ",":
                def m_uiArea(xffffffff) -> ",":
                    def m_uiGoal(xffffffff) -> ",":
                        def m_uiContents(xffffffff) -> ",":
                            def m_uiGrade(xffffffff) -> ",":
                                def m_uiSort(xffffffff) -> ",":
                                    def m_tcRewardID(arg0) -> ",":
                                        def m_dwWId0(xffffffff) -> ",":
                                            def m_dwTTip0(xffffffff) -> ",":
                                                def m_fX0(f) -> ",":
                                                    def m_fY0(f) -> ",":
                                                        def m_fZ0(f) -> ",":
                                                            def m_dwWId1(xffffffff) -> ",":
                                                                def m_dwTTip1(xffffffff) -> ",":
                                                                    def m_fX1(f) -> ",":
                                                                        def m_fY1(f) -> ",":
                                                                            def m_fZ1(f) -> ",":
                                                                                def m_dwWId2(xffffffff) -> ",":
                                                                                    def m_dwTTip2(xffffffff) -> ",":
                                                                                        def m_fX2(f) -> ",":
                                                                                            def m_fY2(f) -> ",":
                                                                                                def m_fZ2(f) -> ",":
                                                                                                    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("taid"), m_taID )
    strData += PakingPageData( _T("title"), m_uiTitle )
    strData += PakingPageData( _T("area"), m_uiArea )
    strData += PakingPageData( _T("goal"), m_uiGoal )
    strData += PakingPageData( _T("grade"), m_uiGrade )
    strData += PakingPageData( _T("gtype"), m_ctrGradeType.GetItemData( m_ctrGradeType.GetCurSel() ) )

    dwVal = 0
    dwVal |= (m_ctrTaskBtn.GetCheck() == BST_CHECKED) ? (1<<eQUEST_SORT_TYPE_TASK) : 0
    dwVal |= (m_ctrScenBtn.GetCheck() == BST_CHECKED) ? (1<<eQUEST_SORT_TYPE_SCENARIO) : 0
    dwVal |= (m_ctrTimeMachineBtn.GetCheck() == BST_CHECKED) ? (1<<eQUEST_SORT_TYPE_TIMEMACHINE) : 0
    dwVal |= (m_ctrChangJobBtn.GetCheck() == BST_CHECKED) ? (1<<eQUEST_SORT_TYPE_CHANGEJOB) : 0
    dwVal |= (m_ctrDragonBallBtn.GetCheck() == BST_CHECKED) ? (1<<eQUEST_SORT_TYPE_DRAGONBALL) : 0
    dwVal |= (m_ctrTLQBtn.GetCheck() == BST_CHECKED) ? (1<<eQUEST_SORT_TYPE_TIMELEAPQUEST) : 0
    strData += PakingPageData( _T("stype"), dwVal )

    nCnt = 0
    for i in range(eQUEST_SORT_TYPE_BEGIN, eQUEST_SORT_TYPE_END):
        if dwVal & (1<<i):
            nCnt += 1
    if nCnt > 1:
        AfxMessageBox( CString( _T("Only one quest type can be selected in the quest registration info. Please select just one") ) )

    strData += PakingPageData( _T("sort"), m_uiSort )
    strData += PakingPageData( _T("cont"), m_uiContents )
    strData += PakingPageData( _T("rwd"), m_tcRewardID )

    strData += PakingPageData( _T("m0widx"), m_dwWId0 )
    strData += PakingPageData( _T("m0ttip"), m_dwTTip0 )
    strData += PakingPageData( _T("m0fx"), m_fX0 )
    strData += PakingPageData( _T("m0fy"), m_fY0 )
    strData += PakingPageData( _T("m0fz"), m_fZ0 )

    strData += PakingPageData( _T("m1widx"), m_dwWId1 )
    strData += PakingPageData( _T("m1ttip"), m_dwTTip1 )
    strData += PakingPageData( _T("m1fx"), m_fX1 )
    strData += PakingPageData( _T("m1fy"), m_fY1 )
    strData += PakingPageData( _T("m1fz"), m_fZ1 )

    strData += PakingPageData( _T("m2widx"), m_dwWId2 )
    strData += PakingPageData( _T("m2ttip"), m_dwTTip2 )
    strData += PakingPageData( _T("m2fx"), m_fX2 )
    strData += PakingPageData( _T("m2fy"), m_fY2 )
    strData += PakingPageData( _T("m2fz"), m_fZ2 )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("taid") == strKey:
        m_taID = atoi( strValue.GetBuffer() )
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
    elif _T("stype") == strKey:
        dwVal = atoi( strValue.GetString() )
        if dwVal & (1<<eQUEST_SORT_TYPE_TASK):
            m_ctrTaskBtn.SetCheck( BST_CHECKED )
        if dwVal & (1<<eQUEST_SORT_TYPE_SCENARIO):
            m_ctrScenBtn.SetCheck( BST_CHECKED )
        if dwVal & (1<<eQUEST_SORT_TYPE_TIMEMACHINE):
            m_ctrTimeMachineBtn.SetCheck( BST_CHECKED )
        if dwVal & (1<<eQUEST_SORT_TYPE_CHANGEJOB):
            m_ctrChangJobBtn.SetCheck( BST_CHECKED )
        if dwVal & (1<<eQUEST_SORT_TYPE_DRAGONBALL):
            m_ctrDragonBallBtn.SetCheck( BST_CHECKED )
        if dwVal & (1<<eQUEST_SORT_TYPE_TIMELEAPQUEST):
            m_ctrTLQBtn.SetCheck( BST_CHECKED )

        nCnt = 0
        for i in range(eQUEST_SORT_TYPE_BEGIN, eQUEST_SORT_TYPE_END):
            if dwVal & (1<<i):
                nCnt += 1
        if nCnt > 1:
            AfxMessageBox( CString( _T("Only one quest type can be selected in the quest registration info. Please select just one") ) )
    elif _T("sort") == strKey:
        m_uiSort = atoi( strValue.GetBuffer() )
    elif _T("cont") == strKey:
        m_uiContents = atoi( strValue.GetBuffer() )
    elif _T("rwd") == strKey:
        m_tcRewardID = atoi( strValue.GetBuffer() )

    elif _T("m0widx") == strKey:
        m_dwWId0 = atoi( strValue.GetBuffer() )
    elif _T("m0ttip") == strKey:
        m_dwTTip0 = atoi( strValue.GetBuffer() )
    elif _T("m0fx") == strKey:
        m_fX0 = atof( strValue.GetBuffer() )
    elif _T("m0fy") == strKey:
        m_fY0 = atof( strValue.GetBuffer() )
    elif _T("m0fz") == strKey:
        m_fZ0 = atof( strValue.GetBuffer() )

    elif _T("m1widx") == strKey:
        m_dwWId1 = atoi( strValue.GetBuffer() )
    elif _T("m1ttip") == strKey:
        m_dwTTip1 = atoi( strValue.GetBuffer() )
    elif _T("m1fx") == strKey:
        m_fX1 = atof( strValue.GetBuffer() )
    elif _T("m1fy") == strKey:
        m_fY1 = atof( strValue.GetBuffer() )
    elif _T("m1fz") == strKey:
        m_fZ1 = atof( strValue.GetBuffer() )

    elif _T("m2widx") == strKey:
        m_dwWId2 = atoi( strValue.GetBuffer() )
    elif _T("m2ttip") == strKey:
        m_dwTTip2 = atoi( strValue.GetBuffer() )
    elif _T("m2fx") == strKey:
        m_fX2 = atof( strValue.GetBuffer() )
    elif _T("m2fy") == strKey:
        m_fY2 = atof( strValue.GetBuffer() )
    elif _T("m2fz") == strKey:
        m_fZ2 = atof( strValue.GetBuffer() )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_REGQINFO_ID_EDITOR, m_taID)
    DDV_MinMaxUInt(pDX, m_taID, 0, NTL_TS_TA_ID_INVALID)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_REGQINFO_TITLE_EDITOR, m_uiTitle)
    DDV_MinMaxUInt(pDX, m_uiTitle, 0, 0xffffffff)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_REGQINFO_AREA_EDITOR, m_uiArea)
    DDV_MinMaxUInt(pDX, m_uiArea, 0, 0xffffffff)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_REGQINFO_GOAL_EDITOR, m_uiGoal)
    DDV_MinMaxUInt(pDX, m_uiGoal, 0, 0xffffffff)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_REGQINFO_GRADE_EDITOR, m_uiGrade)
    DDV_MinMaxUInt(pDX, m_uiGrade, 0, 0xffffffff)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_REGQINFO_GRADE_COMBO, m_ctrGradeType)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_REGQINFO_SORT_EDITOR, m_uiSort)
    DDV_MinMaxUInt(pDX, m_uiSort, 0, 0xffffffff)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_REGQINFO_CONTENTS_EDITOR, m_uiContents)
    DDV_MinMaxUInt(pDX, m_uiContents, 0, 0xffffffff)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_REGQINFO_REWARD_EDITOR, m_tcRewardID)
    DDV_MinMaxUInt(pDX, m_tcRewardID, 0, NTL_TS_TC_ID_INVALID)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_REGQINFO_ST_TASK_CHECK, m_ctrTaskBtn)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_REGQINFO_ST_SCENARIO_CHECK, m_ctrScenBtn)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_REGQINFO_ST_TIMEMACHINE_CHECK, m_ctrTimeMachineBtn)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_REGQINFO_ST_CHANGEJOP_CHECK, m_ctrChangJobBtn)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_REGQINFO_ST_DRAGONBALL_CHECK, m_ctrDragonBallBtn)

    DDX_Text(pDX, IDC_TS_ACT_ATTR_REGQINFO_QMWID0_EDITOR, m_dwWId0)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_REGQINFO_QMTTIP0_EDITOR, m_dwTTip0)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_REGQINFO_FX0_EDITOR, m_fX0)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_REGQINFO_FY0_EDITOR, m_fY0)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_REGQINFO_FZ0_EDITOR, m_fZ0)

    DDX_Text(pDX, IDC_TS_ACT_ATTR_REGQINFO_QMWID1_EDITOR, m_dwWId1)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_REGQINFO_QMTTIP1_EDITOR, m_dwTTip1)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_REGQINFO_FX1_EDITOR, m_fX1)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_REGQINFO_FY1_EDITOR, m_fY1)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_REGQINFO_FZ1_EDITOR, m_fZ1)

    DDX_Text(pDX, IDC_TS_ACT_ATTR_REGQINFO_QMWID2_EDITOR, m_dwWId2)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_REGQINFO_QMTTIP2_EDITOR, m_dwTTip2)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_REGQINFO_FX2_EDITOR, m_fX2)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_REGQINFO_FY2_EDITOR, m_fY2)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_REGQINFO_FZ2_EDITOR, m_fZ2)
    DDX_Control(pDX, IDC_TS_ACT_ATTR_REGQINFO_ST_TLQ_CHECK, m_ctrTLQBtn)

def OnInitDialog(self) -> "BOOL":
    CAttr_Page.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.
    m_ctrGradeType.SetItemData( m_ctrGradeType.AddString( _T("Very easy") ), eGRADE_TYPE_VERY_EASY )
    m_ctrGradeType.SetItemData( m_ctrGradeType.AddString( _T("Easy") ), eGRADE_TYPE_EASY )
    m_ctrGradeType.SetItemData( m_ctrGradeType.AddString( _T("Normal") ), eGRADE_TYPE_NORMAL )
    m_ctrGradeType.SetItemData( m_ctrGradeType.AddString( _T("Hard") ), eGRADE_TYPE_HARD )
    m_ctrGradeType.SetItemData( m_ctrGradeType.AddString( _T("Very hard") ), eGRADE_TYPE_VERY_HARD )
    m_ctrGradeType.SetItemData( m_ctrGradeType.AddString( _T("Impossible") ), eGRADE_TYPE_IMPOSSIBLE )
    nIdx = m_ctrGradeType.AddString( _T("Invalid") )
    m_ctrGradeType.SetItemData( nIdx, eGRADE_TYPE_INVALID )
    m_ctrGradeType.SetCurSel( nIdx )

    m_ctrTaskBtn.SetCheck( BST_UNCHECKED )
    m_ctrScenBtn.SetCheck( BST_UNCHECKED )
    m_ctrTimeMachineBtn.SetCheck( BST_UNCHECKED )
    m_ctrChangJobBtn.SetCheck( BST_UNCHECKED )
    m_ctrDragonBallBtn.SetCheck( BST_UNCHECKED )

    if m_strData.GetLength() > 0:
        SetPageData( m_strData )

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedTsActAttrRegqinfoStTaskCheck):
        def ON_BN_CLICKED(arg0, OnBnClickedTsActAttrRegqinfoStScenarioCheck):
            def ON_BN_CLICKED(arg0, OnBnClickedTsActAttrRegqinfoStTimemachineCheck):
                def ON_BN_CLICKED(arg0, OnBnClickedTsActAttrRegqinfoStDragonballCheck):
                    def ON_BN_CLICKED(arg0, OnBnClickedTsActAttrRegqinfoStChangejopCheck):
                        def END_MESSAGE_MAP():


                            # CAttr_ACT_RegQInfo 메시지 처리기입니다.

                            def OnBnClickedTsActAttrRegqinfoStTaskCheck(self) -> None:
                                if (GetDlgItem( IDC_TS_ACT_ATTR_REGQINFO_ST_TASK_CHECK )).GetCheck() == BST_CHECKED:
                                    (GetDlgItem( IDC_TS_ACT_ATTR_REGQINFO_ST_SCENARIO_CHECK )).SetCheck( BST_UNCHECKED )
                                    (GetDlgItem( IDC_TS_ACT_ATTR_REGQINFO_ST_TIMEMACHINE_CHECK )).SetCheck( BST_UNCHECKED )
                                    (GetDlgItem( IDC_TS_ACT_ATTR_REGQINFO_ST_DRAGONBALL_CHECK )).SetCheck( BST_UNCHECKED )
                                    (GetDlgItem( IDC_TS_ACT_ATTR_REGQINFO_ST_CHANGEJOP_CHECK )).SetCheck( BST_UNCHECKED )

def OnBnClickedTsActAttrRegqinfoStScenarioCheck(self) -> None:
    if (GetDlgItem( IDC_TS_ACT_ATTR_REGQINFO_ST_SCENARIO_CHECK )).GetCheck() == BST_CHECKED:
        (GetDlgItem( IDC_TS_ACT_ATTR_REGQINFO_ST_TASK_CHECK )).SetCheck( BST_UNCHECKED )
        (GetDlgItem( IDC_TS_ACT_ATTR_REGQINFO_ST_TIMEMACHINE_CHECK )).SetCheck( BST_UNCHECKED )
        (GetDlgItem( IDC_TS_ACT_ATTR_REGQINFO_ST_DRAGONBALL_CHECK )).SetCheck( BST_UNCHECKED )
        (GetDlgItem( IDC_TS_ACT_ATTR_REGQINFO_ST_CHANGEJOP_CHECK )).SetCheck( BST_UNCHECKED )

def OnBnClickedTsActAttrRegqinfoStTimemachineCheck(self) -> None:
    if (GetDlgItem( IDC_TS_ACT_ATTR_REGQINFO_ST_TIMEMACHINE_CHECK )).GetCheck() == BST_CHECKED:
        (GetDlgItem( IDC_TS_ACT_ATTR_REGQINFO_ST_SCENARIO_CHECK )).SetCheck( BST_UNCHECKED )
        (GetDlgItem( IDC_TS_ACT_ATTR_REGQINFO_ST_TASK_CHECK )).SetCheck( BST_UNCHECKED )
        (GetDlgItem( IDC_TS_ACT_ATTR_REGQINFO_ST_DRAGONBALL_CHECK )).SetCheck( BST_UNCHECKED )
        (GetDlgItem( IDC_TS_ACT_ATTR_REGQINFO_ST_CHANGEJOP_CHECK )).SetCheck( BST_UNCHECKED )

def OnBnClickedTsActAttrRegqinfoStDragonballCheck(self) -> None:
    if (GetDlgItem( IDC_TS_ACT_ATTR_REGQINFO_ST_DRAGONBALL_CHECK )).GetCheck() == BST_CHECKED:
        (GetDlgItem( IDC_TS_ACT_ATTR_REGQINFO_ST_SCENARIO_CHECK )).SetCheck( BST_UNCHECKED )
        (GetDlgItem( IDC_TS_ACT_ATTR_REGQINFO_ST_TIMEMACHINE_CHECK )).SetCheck( BST_UNCHECKED )
        (GetDlgItem( IDC_TS_ACT_ATTR_REGQINFO_ST_TASK_CHECK )).SetCheck( BST_UNCHECKED )
        (GetDlgItem( IDC_TS_ACT_ATTR_REGQINFO_ST_CHANGEJOP_CHECK )).SetCheck( BST_UNCHECKED )

def OnBnClickedTsActAttrRegqinfoStChangejopCheck(self) -> None:
    if (GetDlgItem( IDC_TS_ACT_ATTR_REGQINFO_ST_CHANGEJOP_CHECK )).GetCheck() == BST_CHECKED:
        (GetDlgItem( IDC_TS_ACT_ATTR_REGQINFO_ST_SCENARIO_CHECK )).SetCheck( BST_UNCHECKED )
        (GetDlgItem( IDC_TS_ACT_ATTR_REGQINFO_ST_TIMEMACHINE_CHECK )).SetCheck( BST_UNCHECKED )
        (GetDlgItem( IDC_TS_ACT_ATTR_REGQINFO_ST_DRAGONBALL_CHECK )).SetCheck( BST_UNCHECKED )
        (GetDlgItem( IDC_TS_ACT_ATTR_REGQINFO_ST_TASK_CHECK )).SetCheck( BST_UNCHECKED )

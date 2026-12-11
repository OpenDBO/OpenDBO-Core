# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_ACT_BroadMsg.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_ACT_BroadMsg.cpp` (359 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_ACT_BroadMsg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_ACT_BroadMsg import *  # noqa: F403 (it is fine)


# CAttr_ACT_BroadMsg 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_ACT_BroadMsg::IDD)
        def m_nCurSelIndex() -> ",":
            def m_taID(arg0) -> ",":
                def m_dwOwnerTblIdx(xffffffff) -> ",":
                    def m_dwSpeechTblIdx(xffffffff) -> ",":
                        def m_dwDisplayTime(xffffffff) -> ",":
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_INVALID].push_back( IDD_TS_ACT_BROADMSG_UI_DIR_TYPE_STATIC )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_INVALID].push_back( IDD_TS_ACT_BROADMSG_UI_DIR_TYPE_COMBO )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_INVALID].push_back( IDD_TS_ACT_BROADMSG_UI_SHOW_HIDE_DIR_TYPE_STATIC )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_INVALID].push_back( IDD_TS_ACT_BROADMSG_UI_SHOW_HIDE_DIR_TYPE_COMBO )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_INVALID].push_back( IDD_TS_ACT_BROADMSG_UI_BALLOON_SHAPE_TYPE_STATIC )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_INVALID].push_back( IDD_TS_ACT_BROADMSG_UI_BALLOON_SHAPE_TYPE_COMBO )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_INVALID].push_back( IDD_TS_ACT_BROADMSG_UI_SPEECH_DIR_TYPE_STATIC )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_INVALID].push_back( IDD_TS_ACT_BROADMSG_UI_SPEECH_DIR_TYPE_COMBO )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_INVALID].push_back( IDD_TS_ACT_BROADMSG_OWNER_CONDITION_TYPE_STATIC )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_INVALID].push_back( IDD_TS_ACT_BROADMSG_OWNER_CONDITION_TYPE_COMBO )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_INVALID].push_back( IDD_TS_ACT_BROADMSG_OWNER_TYPE_STATIC )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_INVALID].push_back( IDD_TS_ACT_BROADMSG_OWNER_TYPE_COMBO )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_INVALID].push_back( IDD_TS_ACT_BROADMSG_OWNER_TBL_IDX_STATIC )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_INVALID].push_back( IDD_TS_ACT_BROADMSG_OWNER_TBL_IDX_EDITOR )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_INVALID].push_back( IDD_TS_ACT_BROADMSG_SPEECH_TBL_IDX_STATIC )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_INVALID].push_back( IDD_TS_ACT_BROADMSG_SPEECH_TBL_IDX_EDITOR )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_INVALID].push_back( IDD_TS_ACT_BROADMSG_DISPLAY_TIME_STATIC )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_INVALID].push_back( IDD_TS_ACT_BROADMSG_DISPLAY_TIME_EDITOR )

                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_START].push_back( IDD_TS_ACT_BROADMSG_UI_DIR_TYPE_STATIC )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_START].push_back( IDD_TS_ACT_BROADMSG_UI_DIR_TYPE_COMBO )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_START].push_back( IDD_TS_ACT_BROADMSG_UI_SHOW_HIDE_DIR_TYPE_STATIC )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_START].push_back( IDD_TS_ACT_BROADMSG_UI_SHOW_HIDE_DIR_TYPE_COMBO )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_START].push_back( IDD_TS_ACT_BROADMSG_UI_BALLOON_SHAPE_TYPE_STATIC )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_START].push_back( IDD_TS_ACT_BROADMSG_UI_BALLOON_SHAPE_TYPE_COMBO )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_START].push_back( IDD_TS_ACT_BROADMSG_UI_SPEECH_DIR_TYPE_STATIC )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_START].push_back( IDD_TS_ACT_BROADMSG_UI_SPEECH_DIR_TYPE_COMBO )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_START].push_back( IDD_TS_ACT_BROADMSG_OWNER_CONDITION_TYPE_STATIC )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_START].push_back( IDD_TS_ACT_BROADMSG_OWNER_CONDITION_TYPE_COMBO )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_START].push_back( IDD_TS_ACT_BROADMSG_OWNER_TYPE_STATIC )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_START].push_back( IDD_TS_ACT_BROADMSG_OWNER_TYPE_COMBO )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_START].push_back( IDD_TS_ACT_BROADMSG_OWNER_TBL_IDX_STATIC )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_START].push_back( IDD_TS_ACT_BROADMSG_OWNER_TBL_IDX_EDITOR )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_START].push_back( IDD_TS_ACT_BROADMSG_SPEECH_TBL_IDX_STATIC )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_START].push_back( IDD_TS_ACT_BROADMSG_SPEECH_TBL_IDX_EDITOR )

                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_TIME].push_back( IDD_TS_ACT_BROADMSG_UI_DIR_TYPE_STATIC )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_TIME].push_back( IDD_TS_ACT_BROADMSG_UI_DIR_TYPE_COMBO )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_TIME].push_back( IDD_TS_ACT_BROADMSG_UI_SHOW_HIDE_DIR_TYPE_STATIC )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_TIME].push_back( IDD_TS_ACT_BROADMSG_UI_SHOW_HIDE_DIR_TYPE_COMBO )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_TIME].push_back( IDD_TS_ACT_BROADMSG_UI_BALLOON_SHAPE_TYPE_STATIC )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_TIME].push_back( IDD_TS_ACT_BROADMSG_UI_BALLOON_SHAPE_TYPE_COMBO )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_TIME].push_back( IDD_TS_ACT_BROADMSG_UI_SPEECH_DIR_TYPE_STATIC )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_TIME].push_back( IDD_TS_ACT_BROADMSG_UI_SPEECH_DIR_TYPE_COMBO )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_TIME].push_back( IDD_TS_ACT_BROADMSG_OWNER_CONDITION_TYPE_STATIC )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_TIME].push_back( IDD_TS_ACT_BROADMSG_OWNER_CONDITION_TYPE_COMBO )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_TIME].push_back( IDD_TS_ACT_BROADMSG_OWNER_TYPE_STATIC )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_TIME].push_back( IDD_TS_ACT_BROADMSG_OWNER_TYPE_COMBO )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_TIME].push_back( IDD_TS_ACT_BROADMSG_OWNER_TBL_IDX_STATIC )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_TIME].push_back( IDD_TS_ACT_BROADMSG_OWNER_TBL_IDX_EDITOR )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_TIME].push_back( IDD_TS_ACT_BROADMSG_SPEECH_TBL_IDX_STATIC )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_TIME].push_back( IDD_TS_ACT_BROADMSG_SPEECH_TBL_IDX_EDITOR )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_TIME].push_back( IDD_TS_ACT_BROADMSG_DISPLAY_TIME_STATIC )
                            m_defMapList[eBROAD_MSG_EXCUTION_TYPE_TIME].push_back( IDD_TS_ACT_BROADMSG_DISPLAY_TIME_EDITOR )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def InitData(self) -> None:
    m_nCurSelIndex = -1
    m_dwOwnerTblIdx = 0xffffffff
    m_dwSpeechTblIdx = 0xffffffff
    m_dwDisplayTime = 0xffffffff

    UpdateData( False )

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("taid"), m_taID )
    strData += PakingPageData( _T("et"), m_ctrExcutionType.GetItemData( m_ctrExcutionType.GetCurSel() ) )
    strData += PakingPageData( _T("uidt"), m_ctrUIDirType.GetItemData( m_ctrUIDirType.GetCurSel() ) )
    strData += PakingPageData( _T("uisht"), m_ctrUIShowHideDirType.GetItemData( m_ctrUIShowHideDirType.GetCurSel() ) )
    strData += PakingPageData( _T("uibst"), m_ctrUIBalloonShapeType.GetItemData( m_ctrUIBalloonShapeType.GetCurSel() ) )
    strData += PakingPageData( _T("uisdt"), m_ctrUISpeechDirType.GetItemData( m_ctrUISpeechDirType.GetCurSel() ) )
    strData += PakingPageData( _T("oc"), m_ctrOwnerCondType.GetItemData( m_ctrOwnerCondType.GetCurSel() ) )
    strData += PakingPageData( _T("ot"), m_ctrOwnerType.GetItemData( m_ctrOwnerType.GetCurSel() ) )
    strData += PakingPageData( _T("oidx"), m_dwOwnerTblIdx )
    strData += PakingPageData( _T("oqtidx"), m_dwSpeechTblIdx )
    strData += PakingPageData( _T("dt"), m_dwDisplayTime )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("taid") == strKey:
        m_taID = atoi( strValue.GetBuffer() )
    elif _T("et") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrExcutionType.GetCount()
        for i in range(0, nCnt):
            if m_ctrExcutionType.GetItemData( i ) == nValue:
                m_ctrExcutionType.SetCurSel( i )
                break
    elif _T("uidt") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrUIDirType.GetCount()
        for i in range(0, nCnt):
            if m_ctrUIDirType.GetItemData( i ) == nValue:
                m_ctrUIDirType.SetCurSel( i )
                break
    elif _T("uisht") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrUIShowHideDirType.GetCount()
        for i in range(0, nCnt):
            if m_ctrUIShowHideDirType.GetItemData( i ) == nValue:
                m_ctrUIShowHideDirType.SetCurSel( i )
                break
    elif _T("uibst") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrUIBalloonShapeType.GetCount()
        for i in range(0, nCnt):
            if m_ctrUIBalloonShapeType.GetItemData( i ) == nValue:
                m_ctrUIBalloonShapeType.SetCurSel( i )
                break
    elif _T("uisdt") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrUISpeechDirType.GetCount()
        for i in range(0, nCnt):
            if m_ctrUISpeechDirType.GetItemData( i ) == nValue:
                m_ctrUISpeechDirType.SetCurSel( i )
                break
    elif _T("oc") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrOwnerCondType.GetCount()
        for i in range(0, nCnt):
            if m_ctrOwnerCondType.GetItemData( i ) == nValue:
                m_ctrOwnerCondType.SetCurSel( i )
                break
    elif _T("ot") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrOwnerType.GetCount()
        for i in range(0, nCnt):
            if m_ctrOwnerType.GetItemData( i ) == nValue:
                m_ctrOwnerType.SetCurSel( i )
                break
    elif _T("oidx") == strKey:
        m_dwOwnerTblIdx = atoi( strValue.GetBuffer() )
    elif _T("oqtidx") == strKey:
        m_dwSpeechTblIdx = atoi( strValue.GetBuffer() )
    elif _T("dt") == strKey:
        m_dwDisplayTime = atoi( strValue.GetBuffer() )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_ACT_ATTR_BROADMSG_ID_EDITOR, m_taID)
    DDV_MinMaxUInt(pDX, m_taID, 0, NTL_TS_TA_ID_INVALID)

    DDX_Control(pDX, IDD_TS_ACT_BROADMSG_EXCUTION_TYPE_COMBO, m_ctrExcutionType)
    DDX_Control(pDX, IDD_TS_ACT_BROADMSG_UI_DIR_TYPE_COMBO, m_ctrUIDirType)
    DDX_Control(pDX, IDD_TS_ACT_BROADMSG_UI_SHOW_HIDE_DIR_TYPE_COMBO, m_ctrUIShowHideDirType)
    DDX_Control(pDX, IDD_TS_ACT_BROADMSG_UI_BALLOON_SHAPE_TYPE_COMBO, m_ctrUIBalloonShapeType)
    DDX_Control(pDX, IDD_TS_ACT_BROADMSG_UI_SPEECH_DIR_TYPE_COMBO, m_ctrUISpeechDirType)
    DDX_Control(pDX, IDD_TS_ACT_BROADMSG_OWNER_CONDITION_TYPE_COMBO, m_ctrOwnerCondType)
    DDX_Control(pDX, IDD_TS_ACT_BROADMSG_OWNER_TYPE_COMBO, m_ctrOwnerType)
    DDX_Text(pDX, IDD_TS_ACT_BROADMSG_OWNER_TBL_IDX_EDITOR, m_dwOwnerTblIdx)
    DDX_Text(pDX, IDD_TS_ACT_BROADMSG_SPEECH_TBL_IDX_EDITOR, m_dwSpeechTblIdx)
    DDX_Text(pDX, IDD_TS_ACT_BROADMSG_DISPLAY_TIME_EDITOR, m_dwDisplayTime)

def OnInitDialog(self) -> "BOOL":
    CAttr_Page.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.
    m_ctrExcutionType.SetItemData( m_ctrExcutionType.AddString( _T("Start") ), eBROAD_MSG_EXCUTION_TYPE_START )
    m_ctrExcutionType.SetItemData( m_ctrExcutionType.AddString( _T("End") ), eBROAD_MSG_EXCUTION_TYPE_END )
    nIdx = m_ctrExcutionType.AddString( _T("Time") )
    m_ctrExcutionType.SetItemData( nIdx, eBROAD_MSG_EXCUTION_TYPE_TIME )
    m_ctrExcutionType.SetCurSel( nIdx )

    m_ctrUIDirType.SetItemData( m_ctrUIDirType.AddString( _T("Warning") ), eBROAD_MSG_UI_DIR_TYPE_WARNING )
    m_ctrUIDirType.SetItemData( m_ctrUIDirType.AddString( _T("Danger") ), eBROAD_MSG_UI_DIR_TYPE_DANGER )
    nIdx = m_ctrUIDirType.AddString( _T("Normal") )
    m_ctrUIDirType.SetItemData( nIdx, eBROAD_MSG_UI_DIR_TYPE_NORMAL )
    m_ctrUIDirType.SetCurSel( nIdx )

    m_ctrUIShowHideDirType.SetItemData( m_ctrUIShowHideDirType.AddString( _T("Fade") ), eBROAD_MSG_UI_SHOWHIDE_DIR_TYPE_FADE )
    m_ctrUIShowHideDirType.SetItemData( m_ctrUIShowHideDirType.AddString( _T("Slide") ), eBROAD_MSG_UI_SHOWHIDE_DIR_TYPE_SLIDE )
    m_ctrUIShowHideDirType.SetItemData( m_ctrUIShowHideDirType.AddString( _T("Fade Slide") ), eBROAD_MSG_UI_SHOWHIDE_DIR_TYPE_FADE_SLIDE )
    nIdx = m_ctrUIShowHideDirType.AddString( _T("Normal") )
    m_ctrUIShowHideDirType.SetItemData( nIdx, eBROAD_MSG_UI_SHOWHIDE_DIR_TYPE_NORMAL )
    m_ctrUIShowHideDirType.SetCurSel( nIdx )

    m_ctrUIBalloonShapeType.SetItemData( m_ctrUIBalloonShapeType.AddString( _T("Star") ), eBROAD_MSG_UI_BALLOON_SHAPE_TYPE_BC_STAR )
    m_ctrUIBalloonShapeType.SetItemData( m_ctrUIBalloonShapeType.AddString( _T("Think") ), eBROAD_MSG_UI_BALLOON_SHAPE_TYPE_BC_THINK )
    nIdx = m_ctrUIBalloonShapeType.AddString( _T("Normal") )
    m_ctrUIBalloonShapeType.SetItemData( nIdx, eBROAD_MSG_UI_BALLOON_SHAPE_TYPE_BC_NORMAL )
    m_ctrUIBalloonShapeType.SetCurSel( nIdx )

    m_ctrUISpeechDirType.SetItemData( m_ctrUISpeechDirType.AddString( _T("Blend") ), eBROAD_MSG_UI_SPEECH_DIR_TYPE_BLENDING )
    m_ctrUISpeechDirType.SetItemData( m_ctrUISpeechDirType.AddString( _T("Line") ), eBROAD_MSG_UI_SPEECH_DIR_TYPE_LINE )
    nIdx = m_ctrUISpeechDirType.AddString( _T("Normal") )
    m_ctrUISpeechDirType.SetItemData( nIdx, eBROAD_MSG_UI_SPEECH_DIR_TYPE_NORMAL )
    m_ctrUISpeechDirType.SetCurSel( nIdx )

    m_ctrOwnerCondType.SetItemData( m_ctrOwnerCondType.AddString( _T("Cond2") ), eBROAD_MSG_OWNER_CONDITION_2 )
    m_ctrOwnerCondType.SetItemData( m_ctrOwnerCondType.AddString( _T("Cond3") ), eBROAD_MSG_OWNER_CONDITION_3 )
    m_ctrOwnerCondType.SetItemData( m_ctrOwnerCondType.AddString( _T("Cond4") ), eBROAD_MSG_OWNER_CONDITION_4 )
    nIdx = m_ctrOwnerCondType.AddString( _T("Cond1") )
    m_ctrOwnerCondType.SetItemData( nIdx, eBROAD_MSG_OWNER_CONDITION_1 )
    m_ctrOwnerCondType.SetCurSel( nIdx )

    m_ctrOwnerType.SetItemData( m_ctrOwnerType.AddString( _T("Mob") ), eBROAD_MSG_OWNER_TYPE_MOB )
    nIdx = m_ctrOwnerType.AddString( _T("NPC") )
    m_ctrOwnerType.SetItemData( nIdx, eBROAD_MSG_OWNER_TYPE_NPC )
    m_ctrOwnerType.SetCurSel( nIdx )

    it = m_defMapList[eTSTELECAST_TYPE_INVALID].begin()
    while True:  # was: for(; it != m_defMapList[eTSTELECAST_TYPE_INVALID].end(); ++it)  TODO(snake): figure out what this loop does
        GetDlgItem( *it ).ShowWindow( SW_HIDE )

    if m_strData.GetLength() > 0:
        SetPageData( m_strData )

    OnCbnSelchangeTsActAttrBroadmsgExcutionTypeCombo()

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeTsActAttrBroadmsgExcutionTypeCombo):
        def END_MESSAGE_MAP():


            # CAttr_ACT_BroadMsg 메시지 처리기입니다.

            def OnCbnSelchangeTsActAttrBroadmsgExcutionTypeCombo(self) -> None:
                if -1 != m_nCurSelIndex:
                    dwData = m_ctrExcutionType.GetItemData( m_nCurSelIndex )

                    if m_defMapList.end() != m_defMapList.find( dwData ):
                        it = m_defMapList[dwData].begin()
                        while True:  # was: for(; it != m_defMapList[dwData].end(); ++it)  TODO(snake): figure out what this loop does
                            GetDlgItem( *it ).ShowWindow( SW_HIDE )

                    InitData()

                m_nCurSelIndex = m_ctrExcutionType.GetCurSel()
                if CB_ERR != m_nCurSelIndex:
                    dwData = m_ctrExcutionType.GetItemData( m_nCurSelIndex )

                    if m_defMapList.end() != m_defMapList.find( dwData ):
                        it = m_defMapList[dwData].begin()
                        while True:  # was: for(; it != m_defMapList[dwData].end(); ++it)  TODO(snake): figure out what this loop does
                            GetDlgItem( *it ).ShowWindow( SW_SHOW )
                    else:
                        m_nCurSelIndex = -1
                else:
                    m_nCurSelIndex = -1

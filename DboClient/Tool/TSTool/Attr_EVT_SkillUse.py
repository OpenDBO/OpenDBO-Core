# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_EVT_SkillUse.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_EVT_SkillUse.cpp` (249 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_EVT_SkillUse.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_EVT_SkillUse import *  # noqa: F403 (it is fine)


# CAttr_EVT_SkillUse 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_EVT_SkillUse::IDD)
        def m_nCurSelIndex() -> ",":
            def m_dwSkillTblIdx(xffffffff) -> ",":
                def m_dwSkillTargetIdx(xffffffff) -> ",":
                    def m_dwSkillRPFlags() -> ",":
                        m_defMapList[eEVENT_SKILL_TYPE_INVALID].push_back( IDC_TS_EVT_ATTR_SKILLUSE_SKILLTBLIDX_STATIC )
                        m_defMapList[eEVENT_SKILL_TYPE_INVALID].push_back( IDC_TS_EVT_ATTR_SKILLUSE_SKILLTBLIDX_EDITOR )
                        m_defMapList[eEVENT_SKILL_TYPE_INVALID].push_back( IDC_TS_EVT_ATTR_SKILLUSE_SKILLTARGETTYPE_STATIC )
                        m_defMapList[eEVENT_SKILL_TYPE_INVALID].push_back( IDC_TS_EVT_ATTR_SKILLUSE_SKILLTARGETTYPE_COMBO )
                        m_defMapList[eEVENT_SKILL_TYPE_INVALID].push_back( IDC_TS_EVT_ATTR_SKILLUSE_SKILLTARGETIDX_STATIC )
                        m_defMapList[eEVENT_SKILL_TYPE_INVALID].push_back( IDC_TS_EVT_ATTR_SKILLUSE_SKILLTARGETIDX_EDITOR )

                        m_defMapList[eEVENT_SKILL_TYPE_SKILLIDX].push_back( IDC_TS_EVT_ATTR_SKILLUSE_SKILLTBLIDX_STATIC )
                        m_defMapList[eEVENT_SKILL_TYPE_SKILLIDX].push_back( IDC_TS_EVT_ATTR_SKILLUSE_SKILLTBLIDX_EDITOR )
                        m_defMapList[eEVENT_SKILL_TYPE_SKILLIDX].push_back( IDC_TS_EVT_ATTR_SKILLUSE_SKILLTARGETTYPE_STATIC )
                        m_defMapList[eEVENT_SKILL_TYPE_SKILLIDX].push_back( IDC_TS_EVT_ATTR_SKILLUSE_SKILLTARGETTYPE_COMBO )
                        m_defMapList[eEVENT_SKILL_TYPE_SKILLIDX].push_back( IDC_TS_EVT_ATTR_SKILLUSE_SKILLTARGETIDX_STATIC )
                        m_defMapList[eEVENT_SKILL_TYPE_SKILLIDX].push_back( IDC_TS_EVT_ATTR_SKILLUSE_SKILLTARGETIDX_EDITOR )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def InitData(self) -> None:
    m_nCurSelIndex = -1
    m_dwSkillTblIdx = 0xffffffff

    UpdateData( False )

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("stype"), m_ctrSkillTypeCombo.GetItemData( m_ctrSkillTypeCombo.GetCurSel() ) )
    strData += PakingPageData( _T("idx"), m_dwSkillTblIdx )
    strData += PakingPageData( _T("ttype"), m_ctrSkillTargetTypeCombo.GetItemData( m_ctrSkillTargetTypeCombo.GetCurSel() ) )
    strData += PakingPageData( _T("tidx"), m_dwSkillTargetIdx )

    dwSkillRpFlags = 0
    if m_crtRPKnockDown.GetCheck() == BST_CHECKED:
        dwSkillRpFlags |= (1<<eEVENT_SKILL_RP_KNOCKDOWN)
    if m_crtRPPower.GetCheck() == BST_CHECKED:
        dwSkillRpFlags |= (1<<eEVENT_SKILL_RP_POWER)
    if m_crtRPEP.GetCheck() == BST_CHECKED:
        dwSkillRpFlags |= (1<<eEVENT_SKILL_RP_EP_MINUS)
    if m_crtRPKeepTime.GetCheck() == BST_CHECKED:
        dwSkillRpFlags |= (1<<eEVENT_SKILL_RP_KEEP_TIME_PLUS)
    if m_crtRPCastingTime.GetCheck() == BST_CHECKED:
        dwSkillRpFlags |= (1<<eEVENT_SKILL_RP_CASTING_TIME_MINUS)
    if m_crtRPCoolTime.GetCheck() == BST_CHECKED:
        dwSkillRpFlags |= (1<<eEVENT_SKILL_RP_COOL_TIME_NINUS)
    if m_crtRPGameGuard.GetCheck() == BST_CHECKED:
        dwSkillRpFlags |= (1<<eEVENT_SKILL_RP_GUARD_CRASH)

    strData += PakingPageData( _T("rp"), dwSkillRpFlags )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("stype") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrSkillTypeCombo.GetCount()
        for i in range(0, nCnt):
            if m_ctrSkillTypeCombo.GetItemData( i ) == nValue:
                m_ctrSkillTypeCombo.SetCurSel( i )
                break
    elif _T("idx") == strKey:
        m_dwSkillTblIdx = atoi( strValue.GetBuffer() )
    elif _T("ttype") == strKey:
        nValue = atoi( strValue.GetBuffer() )

        nCnt = m_ctrSkillTargetTypeCombo.GetCount()
        for i in range(0, nCnt):
            if m_ctrSkillTargetTypeCombo.GetItemData( i ) == nValue:
                m_ctrSkillTargetTypeCombo.SetCurSel( i )
                break
    elif _T("tidx") == strKey:
        m_dwSkillTargetIdx = atoi( strValue.GetBuffer() )
    elif _T("rp") == strKey:
        m_dwSkillRPFlags = atoi( strValue.GetBuffer() )

        if m_dwSkillRPFlags & (1<<eEVENT_SKILL_RP_KNOCKDOWN):
            m_crtRPKnockDown.SetCheck( BST_CHECKED )
        else:
            m_crtRPKnockDown.SetCheck( BST_UNCHECKED )

        if m_dwSkillRPFlags & (1<<eEVENT_SKILL_RP_POWER):
            m_crtRPPower.SetCheck( BST_CHECKED )
        else:
            m_crtRPPower.SetCheck( BST_UNCHECKED )

        if m_dwSkillRPFlags & (1<<eEVENT_SKILL_RP_EP_MINUS):
            m_crtRPEP.SetCheck( BST_CHECKED )
        else:
            m_crtRPEP.SetCheck( BST_UNCHECKED )

        if m_dwSkillRPFlags & (1<<eEVENT_SKILL_RP_KEEP_TIME_PLUS):
            m_crtRPKeepTime.SetCheck( BST_CHECKED )
        else:
            m_crtRPKeepTime.SetCheck( BST_UNCHECKED )

        if m_dwSkillRPFlags & (1<<eEVENT_SKILL_RP_CASTING_TIME_MINUS):
            m_crtRPCastingTime.SetCheck( BST_CHECKED )
        else:
            m_crtRPCastingTime.SetCheck( BST_UNCHECKED )

        if m_dwSkillRPFlags & (1<<eEVENT_SKILL_RP_COOL_TIME_NINUS):
            m_crtRPCoolTime.SetCheck( BST_CHECKED )
        else:
            m_crtRPCoolTime.SetCheck( BST_UNCHECKED )

        if m_dwSkillRPFlags & (1<<eEVENT_SKILL_RP_GUARD_CRASH):
            m_crtRPGameGuard.SetCheck( BST_CHECKED )
        else:
            m_crtRPGameGuard.SetCheck( BST_UNCHECKED )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_TS_EVT_ATTR_SKILLUSE_SKILLTYPE_COMBO, m_ctrSkillTypeCombo )
    DDX_Text(pDX, IDC_TS_EVT_ATTR_SKILLUSE_SKILLTBLIDX_EDITOR, m_dwSkillTblIdx)
    DDX_Control(pDX, IDC_TS_EVT_ATTR_SKILLUSE_SKILLTARGETTYPE_COMBO, m_ctrSkillTargetTypeCombo )
    DDX_Text(pDX, IDC_TS_EVT_ATTR_SKILLUSE_SKILLTARGETIDX_EDITOR, m_dwSkillTargetIdx)
    DDX_Control(pDX, IDC_TS_EVT_ATTR_SKILLUSE_RP_KNOCKDOWN_CHECK, m_crtRPKnockDown)
    DDX_Control(pDX, IDC_TS_EVT_ATTR_SKILLUSE_RP_POWER_CHECK, m_crtRPPower)
    DDX_Control(pDX, IDC_TS_EVT_ATTR_SKILLUSE_RP_EP_CHECK, m_crtRPEP)
    DDX_Control(pDX, IDC_TS_EVT_ATTR_SKILLUSE_RP_KEEPTIME_CHECK, m_crtRPKeepTime)
    DDX_Control(pDX, IDC_TS_EVT_ATTR_SKILLUSE_RP_CASTINGTIME_CHECK, m_crtRPCastingTime)
    DDX_Control(pDX, IDC_TS_EVT_ATTR_SKILLUSE_RP_COOLTIME_CHECK, m_crtRPCoolTime)
    DDX_Control(pDX, IDC_TS_EVT_ATTR_SKILLUSE_RP_GUARD_CRASH_CHECK, m_crtRPGameGuard)

def OnInitDialog(self) -> "BOOL":
    CAttr_Page.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.
    m_ctrSkillTypeCombo.SetItemData( m_ctrSkillTypeCombo.AddString( _T("Dash") ), eEVENT_SKILL_TYPE_DASH )
    m_ctrSkillTypeCombo.SetItemData( m_ctrSkillTypeCombo.AddString( _T("Guard") ), eEVENT_SKILL_TYPE_GUARD )
    m_ctrSkillTypeCombo.SetItemData( m_ctrSkillTypeCombo.AddString( _T("Charging") ), eEVENT_SKILL_TYPE_CHARGING )
    m_ctrSkillTypeCombo.SetItemData( m_ctrSkillTypeCombo.AddString( _T("Air Jump") ), eEVENT_SKILL_TYPE_AIR_JUMP )
    m_ctrSkillTypeCombo.SetItemData( m_ctrSkillTypeCombo.AddString( _T("Air Dash") ), eEVENT_SKILL_TYPE_AIR_DASH )
    m_ctrSkillTypeCombo.SetItemData( m_ctrSkillTypeCombo.AddString( _T("Air Accel") ), eEVENT_SKILL_TYPE_AIR_ACCEL )
    nIdx = m_ctrSkillTypeCombo.AddString( _T("Skill Index") )
    m_ctrSkillTypeCombo.SetItemData( nIdx, eEVENT_SKILL_TYPE_SKILLIDX )
    m_ctrSkillTypeCombo.SetCurSel( nIdx )

    m_ctrSkillTargetTypeCombo.SetItemData( m_ctrSkillTargetTypeCombo.AddString( _T("Mob") ), eEVENT_SKILL_TARGET_TYPE_MOB )
    m_ctrSkillTargetTypeCombo.SetItemData( m_ctrSkillTargetTypeCombo.AddString( _T("NPC") ), eEVENT_SKILL_TARGET_TYPE_NPC )
    nIdx = m_ctrSkillTargetTypeCombo.AddString( _T("All") )
    m_ctrSkillTargetTypeCombo.SetItemData( nIdx, eEVENT_SKILL_TARGET_TYPE_ALL )
    m_ctrSkillTargetTypeCombo.SetCurSel( nIdx )

    it = m_defMapList[eEVENT_SKILL_TYPE_INVALID].begin()
    while True:  # was: for(; it != m_defMapList[eEVENT_SKILL_TYPE_INVALID].end(); ++it)  TODO(snake): figure out what this loop does
        GetDlgItem( *it ).ShowWindow( SW_HIDE )

    if m_strData.GetLength() > 0:
        SetPageData( m_strData )

    OnCbnSelchangeTsEvtAttrSkilluseSkilltypeCombo()

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedTsEvtAttrSkilluseRpAllBtn):
        def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeTsEvtAttrSkilluseSkilltypeCombo):
            def END_MESSAGE_MAP():


                # CAttr_EVT_SkillUse 메시지 처리기입니다.

                def OnBnClickedTsEvtAttrSkilluseRpAllBtn(self) -> None:
                    m_crtRPKnockDown.SetCheck( BST_CHECKED )
                    m_crtRPPower.SetCheck( BST_CHECKED )
                    m_crtRPEP.SetCheck( BST_CHECKED )
                    m_crtRPKeepTime.SetCheck( BST_CHECKED )
                    m_crtRPCastingTime.SetCheck( BST_CHECKED )
                    m_crtRPCoolTime.SetCheck( BST_CHECKED )
                    m_crtRPGameGuard.SetCheck( BST_CHECKED )

def OnCbnSelchangeTsEvtAttrSkilluseSkilltypeCombo(self) -> None:
    if -1 != m_nCurSelIndex:
        dwData = m_ctrSkillTypeCombo.GetItemData( m_nCurSelIndex )

        if m_defMapList.end() != m_defMapList.find( dwData ):
            it = m_defMapList[dwData].begin()
            while True:  # was: for(; it != m_defMapList[dwData].end(); ++it)  TODO(snake): figure out what this loop does
                GetDlgItem( *it ).ShowWindow( SW_HIDE )

        InitData()

    m_nCurSelIndex = m_ctrSkillTypeCombo.GetCurSel()
    if CB_ERR != m_nCurSelIndex:
        dwData = m_ctrSkillTypeCombo.GetItemData( m_nCurSelIndex )

        if m_defMapList.end() != m_defMapList.find( dwData ):
            it = m_defMapList[dwData].begin()
            while True:  # was: for(; it != m_defMapList[dwData].end(); ++it)  TODO(snake): figure out what this loop does
                GetDlgItem( *it ).ShowWindow( SW_SHOW )
        else:
            m_nCurSelIndex = -1
    else:
        m_nCurSelIndex = -1

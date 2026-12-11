# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_COND_PCCls.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_COND_PCCls.cpp` (244 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_COND_PCCls.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_COND_PCCls import *  # noqa: F403 (it is fine)


# CAttr_COND_PCCls 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_COND_PCCls::IDD)
        m_ButtonMap.SetAt( PC_CLASS_HUMAN_FIGHTER, m_ctrHumanFighter )
        m_ButtonMap.SetAt( PC_CLASS_HUMAN_MYSTIC, m_ctrHumanMystic )
        m_ButtonMap.SetAt( PC_CLASS_HUMAN_ENGINEER, m_ctrEngineer )
        m_ButtonMap.SetAt( PC_CLASS_NAMEK_FIGHTER, m_ctrNamekFighter )
        m_ButtonMap.SetAt( PC_CLASS_NAMEK_MYSTIC, m_ctrNamekMystic )
        m_ButtonMap.SetAt( PC_CLASS_MIGHTY_MAJIN, m_ctrMainMighty )
        m_ButtonMap.SetAt( PC_CLASS_WONDER_MAJIN, m_ctrMainWonder )
        m_ButtonMap.SetAt( PC_CLASS_STREET_FIGHTER, m_ctrStreetFighter )
        m_ButtonMap.SetAt( PC_CLASS_SWORD_MASTER, m_ctrSwordMaster )
        m_ButtonMap.SetAt( PC_CLASS_CRANE_ROSHI, m_ctrCraneRoshi )
        m_ButtonMap.SetAt( PC_CLASS_TURTLE_ROSHI, m_ctrTurtleRoshi )
        m_ButtonMap.SetAt( PC_CLASS_GUN_MANIA, m_ctrGunMania )
        m_ButtonMap.SetAt( PC_CLASS_MECH_MANIA, m_ctrMechMania )
        m_ButtonMap.SetAt( PC_CLASS_DARK_WARRIOR, m_ctrDarkWarrior )
        m_ButtonMap.SetAt( PC_CLASS_SHADOW_KNIGHT, m_ctrShadowWarrior )
        m_ButtonMap.SetAt( PC_CLASS_DENDEN_HEALER, m_ctrDenDenHealer )
        m_ButtonMap.SetAt( PC_CLASS_POCO_SUMMONER, m_ctrPocoSummoner )
        m_ButtonMap.SetAt( PC_CLASS_GRAND_MA, m_ctrGrandMa )
        m_ButtonMap.SetAt( PC_CLASS_ULTI_MA, m_ctrUltiMa )
        m_ButtonMap.SetAt( PC_CLASS_PLAS_MA, m_ctrPlasMa )
        m_ButtonMap.SetAt( PC_CLASS_KAR_MA, m_ctrKarMa )

def __del__(self):
    m_ButtonMap.RemoveAll()

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    dwCheckFlag = 0
    for i in range(PC_CLASS_FIRST, PC_CLASS_LAST + 1):
        dwCheckFlag |= (BST_CHECKED == m_ButtonMap[i].GetCheck()) ? (1<<i) : 0

    strData += PakingPageData( _T("clsflg"), dwCheckFlag )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("clsflg") == strKey:
        dwCheckFlag = atoi( strValue.GetBuffer() )

        for i in range(PC_CLASS_FIRST, PC_CLASS_LAST + 1):
            if dwCheckFlag & (1<<i):
                m_ButtonMap[i].SetCheck( BST_CHECKED )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_TS_COND_ATTR_PCCLASS_ALL_CHECK, m_ctrAll)
    DDX_Control(pDX, IDC_TS_COND_ATTR_PCCLASS_HUMAN_FIGHTER_CHECK, m_ctrHumanFighter)
    DDX_Control(pDX, IDC_TS_COND_ATTR_PCCLASS_HUMAN_MYSTIC_CHECK, m_ctrHumanMystic)
    DDX_Control(pDX, IDC_TS_COND_ATTR_PCCLASS_ENGINEER_CHECK, m_ctrEngineer)
    DDX_Control(pDX, IDC_TS_COND_ATTR_PCCLASS_NAMEK_FIGHTER_CHECK, m_ctrNamekFighter)
    DDX_Control(pDX, IDC_TS_COND_ATTR_PCCLASS_NAMEK_MYSTIC_CHECK, m_ctrNamekMystic)
    DDX_Control(pDX, IDC_TS_COND_ATTR_PCCLASS_MIGHTY_MAIN_CHECK, m_ctrMainMighty)
    DDX_Control(pDX, IDC_TS_COND_ATTR_PCCLASS_WONDER_MAIN_CHECK, m_ctrMainWonder)
    DDX_Control(pDX, IDC_TS_COND_ATTR_PCCLASS_STREET_FIGHTER_CHECK, m_ctrStreetFighter)
    DDX_Control(pDX, IDC_TS_COND_ATTR_PCCLASS_SWORD_MASTER_CHECK, m_ctrSwordMaster)
    DDX_Control(pDX, IDC_TS_COND_ATTR_PCCLASS_CRANE_ROSHI_CHECK, m_ctrCraneRoshi)
    DDX_Control(pDX, IDC_TS_COND_ATTR_PCCLASS_TURTLE_ROSHI_CHECK, m_ctrTurtleRoshi)
    DDX_Control(pDX, IDC_TS_COND_ATTR_PCCLASS_GUN_MANIA_CHECK, m_ctrGunMania)
    DDX_Control(pDX, IDC_TS_COND_ATTR_PCCLASS_MECH_MANIA_CHECK, m_ctrMechMania)
    DDX_Control(pDX, IDC_TS_COND_ATTR_PCCLASS_DARK_WARRIOR_CHECK, m_ctrDarkWarrior)
    DDX_Control(pDX, IDC_TS_COND_ATTR_PCCLASS_SHADOW_WARRIOR_CHECK, m_ctrShadowWarrior)
    DDX_Control(pDX, IDC_TS_COND_ATTR_PCCLASS_DENDEN_HEALER_CHECK, m_ctrDenDenHealer)
    DDX_Control(pDX, IDC_TS_COND_ATTR_PCCLASS_POCO_SUMMONER_CHECK, m_ctrPocoSummoner)
    DDX_Control(pDX, IDC_TS_COND_ATTR_PCCLASS_GRAND_MA_CHECK, m_ctrGrandMa)
    DDX_Control(pDX, IDC_TS_COND_ATTR_PCCLASS_ULTI_MA_CHECK, m_ctrUltiMa)
    DDX_Control(pDX, IDC_TS_COND_ATTR_PCCLASS_PLAS_MA_CHECK, m_ctrPlasMa)
    DDX_Control(pDX, IDC_TS_COND_ATTR_PCCLASS_KAR_MA_CHECK, m_ctrKarMa)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedTsCondAttrPcclassAllCheck):
        def ON_BN_CLICKED(arg0, OnBnClickedTsCondAttrPcclassHumanFighterCheck):
            def ON_BN_CLICKED(arg0, OnBnClickedTsCondAttrPcclassHumanMysticCheck):
                def ON_BN_CLICKED(arg0, OnBnClickedTsCondAttrPcclassEngineerCheck):
                    def ON_BN_CLICKED(arg0, OnBnClickedTsCondAttrPcclassNamekFighterCheck):
                        def ON_BN_CLICKED(arg0, OnBnClickedTsCondAttrPcclassNamekMysticCheck):
                            def ON_BN_CLICKED(arg0, OnBnClickedTsCondAttrPcclassMightyMainCheck):
                                def ON_BN_CLICKED(arg0, OnBnClickedTsCondAttrPcclassWonderMainCheck):
                                    def ON_BN_CLICKED(arg0, OnBnClickedTsCondAttrPcclassStreetFighterCheck):
                                        def ON_BN_CLICKED(arg0, OnBnClickedTsCondAttrPcclassSwordMasterCheck):
                                            def ON_BN_CLICKED(arg0, OnBnClickedTsCondAttrPcclassCraneRoshiCheck):
                                                def ON_BN_CLICKED(arg0, OnBnClickedTsCondAttrPcclassTurtleRoshiCheck):
                                                    def ON_BN_CLICKED(arg0, OnBnClickedTsCondAttrPcclassGunManiaCheck):
                                                        def ON_BN_CLICKED(arg0, OnBnClickedTsCondAttrPcclassMechManiaCheck):
                                                            def ON_BN_CLICKED(arg0, OnBnClickedTsCondAttrPcclassDarkWarriorCheck):
                                                                def ON_BN_CLICKED(arg0, OnBnClickedTsCondAttrPcclassShadowWarriorCheck):
                                                                    def ON_BN_CLICKED(arg0, OnBnClickedTsCondAttrPcclassDendenHealerCheck):
                                                                        def ON_BN_CLICKED(arg0, OnBnClickedTsCondAttrPcclassPocoSummonerCheck):
                                                                            def ON_BN_CLICKED(arg0, OnBnClickedTsCondAttrPcclassGrandMaCheck):
                                                                                def ON_BN_CLICKED(arg0, OnBnClickedTsCondAttrPcclassUltiMaCheck):
                                                                                    def ON_BN_CLICKED(arg0, OnBnClickedTsCondAttrPcclassPlasMaCheck):
                                                                                        def ON_BN_CLICKED(arg0, OnBnClickedTsCondAttrPcclassKarMaCheck):
                                                                                            def END_MESSAGE_MAP():


                                                                                                # CAttr_COND_PCCls 메시지 처리기입니다.

                                                                                                def OnBnClickedTsCondAttrPcclassAllCheck(self) -> None:
                                                                                                    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
                                                                                                    nRet = m_ctrAll.GetCheck()
                                                                                                    for i in range(PC_CLASS_FIRST, PC_CLASS_LAST + 1):
                                                                                                        m_ButtonMap[i].SetCheck( nRet )

def OnBnClickedTsCondAttrPcclassHumanFighterCheck(self) -> None:
    if m_ctrHumanFighter.GetCheck() == BST_UNCHECKED:
        m_ctrAll.SetCheck( BST_UNCHECKED )

def OnBnClickedTsCondAttrPcclassHumanMysticCheck(self) -> None:
    if m_ctrHumanMystic.GetCheck() == BST_UNCHECKED:
        m_ctrAll.SetCheck( BST_UNCHECKED )

def OnBnClickedTsCondAttrPcclassEngineerCheck(self) -> None:
    if m_ctrEngineer.GetCheck() == BST_UNCHECKED:
        m_ctrAll.SetCheck( BST_UNCHECKED )

def OnBnClickedTsCondAttrPcclassNamekFighterCheck(self) -> None:
    if m_ctrNamekFighter.GetCheck() == BST_UNCHECKED:
        m_ctrAll.SetCheck( BST_UNCHECKED )

def OnBnClickedTsCondAttrPcclassNamekMysticCheck(self) -> None:
    if m_ctrNamekMystic.GetCheck() == BST_UNCHECKED:
        m_ctrAll.SetCheck( BST_UNCHECKED )

def OnBnClickedTsCondAttrPcclassMightyMainCheck(self) -> None:
    if m_ctrMainMighty.GetCheck() == BST_UNCHECKED:
        m_ctrAll.SetCheck( BST_UNCHECKED )

def OnBnClickedTsCondAttrPcclassWonderMainCheck(self) -> None:
    if m_ctrMainWonder.GetCheck() == BST_UNCHECKED:
        m_ctrAll.SetCheck( BST_UNCHECKED )

def OnBnClickedTsCondAttrPcclassStreetFighterCheck(self) -> None:
    if m_ctrStreetFighter.GetCheck() == BST_UNCHECKED:
        m_ctrAll.SetCheck( BST_UNCHECKED )

def OnBnClickedTsCondAttrPcclassSwordMasterCheck(self) -> None:
    if m_ctrSwordMaster.GetCheck() == BST_UNCHECKED:
        m_ctrAll.SetCheck( BST_UNCHECKED )

def OnBnClickedTsCondAttrPcclassCraneRoshiCheck(self) -> None:
    if m_ctrCraneRoshi.GetCheck() == BST_UNCHECKED:
        m_ctrAll.SetCheck( BST_UNCHECKED )

def OnBnClickedTsCondAttrPcclassTurtleRoshiCheck(self) -> None:
    if m_ctrTurtleRoshi.GetCheck() == BST_UNCHECKED:
        m_ctrAll.SetCheck( BST_UNCHECKED )

def OnBnClickedTsCondAttrPcclassGunManiaCheck(self) -> None:
    if m_ctrGunMania.GetCheck() == BST_UNCHECKED:
        m_ctrAll.SetCheck( BST_UNCHECKED )

def OnBnClickedTsCondAttrPcclassMechManiaCheck(self) -> None:
    if m_ctrMechMania.GetCheck() == BST_UNCHECKED:
        m_ctrAll.SetCheck( BST_UNCHECKED )

def OnBnClickedTsCondAttrPcclassDarkWarriorCheck(self) -> None:
    if m_ctrDarkWarrior.GetCheck() == BST_UNCHECKED:
        m_ctrAll.SetCheck( BST_UNCHECKED )

def OnBnClickedTsCondAttrPcclassShadowWarriorCheck(self) -> None:
    if m_ctrShadowWarrior.GetCheck() == BST_UNCHECKED:
        m_ctrAll.SetCheck( BST_UNCHECKED )

def OnBnClickedTsCondAttrPcclassDendenHealerCheck(self) -> None:
    if m_ctrDenDenHealer.GetCheck() == BST_UNCHECKED:
        m_ctrAll.SetCheck( BST_UNCHECKED )

def OnBnClickedTsCondAttrPcclassPocoSummonerCheck(self) -> None:
    if m_ctrPocoSummoner.GetCheck() == BST_UNCHECKED:
        m_ctrAll.SetCheck( BST_UNCHECKED )

def OnBnClickedTsCondAttrPcclassGrandMaCheck(self) -> None:
    if m_ctrGrandMa.GetCheck() == BST_UNCHECKED:
        m_ctrAll.SetCheck( BST_UNCHECKED )

def OnBnClickedTsCondAttrPcclassUltiMaCheck(self) -> None:
    if m_ctrUltiMa.GetCheck() == BST_UNCHECKED:
        m_ctrAll.SetCheck( BST_UNCHECKED )

def OnBnClickedTsCondAttrPcclassPlasMaCheck(self) -> None:
    if m_ctrPlasMa.GetCheck() == BST_UNCHECKED:
        m_ctrAll.SetCheck( BST_UNCHECKED )

def OnBnClickedTsCondAttrPcclassKarMaCheck(self) -> None:
    if m_ctrKarMa.GetCheck() == BST_UNCHECKED:
        m_ctrAll.SetCheck( BST_UNCHECKED )

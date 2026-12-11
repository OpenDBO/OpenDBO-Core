# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_COND_PCCls.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/Attr_COND_PCCls.h` (78 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Attr_Page import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)


# CAttr_COND_PCCls 대화 상자입니다.

class CAttr_COND_PCCls(CAttr_Page):
    def DECLARE_SERIAL(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum7593(IntEnum):
        IDD = IDD_TS_COND_PCCLS_ATTR_DIAG

    def GetPageData(self) -> "CString": ...
    def UnPakingPageData(self, strKey, strValue) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_ctrAll: "CButton" = None
    self.m_ctrHumanFighter: "CButton" = None
    self.m_ctrHumanMystic: "CButton" = None
    self.m_ctrEngineer: "CButton" = None
    self.m_ctrNamekFighter: "CButton" = None
    self.m_ctrNamekMystic: "CButton" = None
    self.m_ctrMainMighty: "CButton" = None
    self.m_ctrMainWonder: "CButton" = None
    self.m_ctrStreetFighter: "CButton" = None
    self.m_ctrSwordMaster: "CButton" = None
    self.m_ctrCraneRoshi: "CButton" = None
    self.m_ctrTurtleRoshi: "CButton" = None
    self.m_ctrGunMania: "CButton" = None
    self.m_ctrMechMania: "CButton" = None
    self.m_ctrDarkWarrior: "CButton" = None
    self.m_ctrShadowWarrior: "CButton" = None
    self.m_ctrDenDenHealer: "CButton" = None
    self.m_ctrPocoSummoner: "CButton" = None
    self.m_ctrGrandMa: "CButton" = None
    self.m_ctrUltiMa: "CButton" = None
    self.m_ctrPlasMa: "CButton" = None
    self.m_ctrKarMa: "CButton" = None
    CMap<int, const int&, CButton*, CButton*> m_ButtonMap

    # public:  (we are all consenting adults here)
    def OnBnClickedTsCondAttrPcclassAllCheck(self) -> "afx_msg void": ...
    def OnBnClickedTsCondAttrPcclassHumanFighterCheck(self) -> "afx_msg void": ...
    def OnBnClickedTsCondAttrPcclassHumanMysticCheck(self) -> "afx_msg void": ...
    def OnBnClickedTsCondAttrPcclassEngineerCheck(self) -> "afx_msg void": ...
    def OnBnClickedTsCondAttrPcclassNamekFighterCheck(self) -> "afx_msg void": ...
    def OnBnClickedTsCondAttrPcclassNamekMysticCheck(self) -> "afx_msg void": ...
    def OnBnClickedTsCondAttrPcclassMightyMainCheck(self) -> "afx_msg void": ...
    def OnBnClickedTsCondAttrPcclassWonderMainCheck(self) -> "afx_msg void": ...
    def OnBnClickedTsCondAttrPcclassStreetFighterCheck(self) -> "afx_msg void": ...
    def OnBnClickedTsCondAttrPcclassSwordMasterCheck(self) -> "afx_msg void": ...
    def OnBnClickedTsCondAttrPcclassCraneRoshiCheck(self) -> "afx_msg void": ...
    def OnBnClickedTsCondAttrPcclassTurtleRoshiCheck(self) -> "afx_msg void": ...
    def OnBnClickedTsCondAttrPcclassGunManiaCheck(self) -> "afx_msg void": ...
    def OnBnClickedTsCondAttrPcclassMechManiaCheck(self) -> "afx_msg void": ...
    def OnBnClickedTsCondAttrPcclassDarkWarriorCheck(self) -> "afx_msg void": ...
    def OnBnClickedTsCondAttrPcclassShadowWarriorCheck(self) -> "afx_msg void": ...
    def OnBnClickedTsCondAttrPcclassDendenHealerCheck(self) -> "afx_msg void": ...
    def OnBnClickedTsCondAttrPcclassPocoSummonerCheck(self) -> "afx_msg void": ...
    def OnBnClickedTsCondAttrPcclassGrandMaCheck(self) -> "afx_msg void": ...
    def OnBnClickedTsCondAttrPcclassUltiMaCheck(self) -> "afx_msg void": ...
    def OnBnClickedTsCondAttrPcclassPlasMaCheck(self) -> "afx_msg void": ...
    def OnBnClickedTsCondAttrPcclassKarMaCheck(self) -> "afx_msg void": ...

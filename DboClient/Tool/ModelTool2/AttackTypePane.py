# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/AttackTypePane.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/AttackTypePane.cpp` (316 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# AttackTypePane.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool2 import *  # noqa: F403 (it is fine)
from PropertyPane import *  # noqa: F403 (it is fine)
from AttackTypePane import *  # noqa: F403 (it is fine)


CAttackTypePane* CAttackTypePane.m_pInstance = None

# CAttackTypePane

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CResizeFormView(CAttackTypePane::IDD)
        m_pInstance = self

        for i in range(0, MAX_HIT_EVENT_COUNT):
            m_vEventAnimHit[i] = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CResizeFormView.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_RA_PHYSICAL, m_raPhysical)
    DDX_Control(pDX, IDC_RA_ENERGY, m_raEnergy)
    DDX_Control(pDX, IDC_ED_DAMAGE00, m_edDamage[0])
    DDX_Control(pDX, IDC_ED_DAMAGE01, m_edDamage[1])
    DDX_Control(pDX, IDC_ED_DAMAGE02, m_edDamage[2])
    DDX_Control(pDX, IDC_ED_DAMAGE03, m_edDamage[3])
    DDX_Control(pDX, IDC_ED_DAMAGE04, m_edDamage[4])
    DDX_Control(pDX, IDC_ED_DAMAGE05, m_edDamage[5])
    DDX_Control(pDX, IDC_ED_DAMAGE06, m_edDamage[6])
    DDX_Control(pDX, IDC_ED_DAMAGE07, m_edDamage[7])
    DDX_Control(pDX, IDC_ED_DAMAGE08, m_edDamage[8])
    DDX_Control(pDX, IDC_ED_DAMAGE09, m_edDamage[9])
    DDX_Control(pDX, IDC_ED_DAMAGE10, m_edDamage[10])
    DDX_Control(pDX, IDC_ED_DAMAGE11, m_edDamage[11])
    DDX_Control(pDX, IDC_ED_DAMAGE12, m_edDamage[12])
    DDX_Control(pDX, IDC_ED_DAMAGE13, m_edDamage[13])
    DDX_Control(pDX, IDC_ED_DAMAGE14, m_edDamage[14])
    DDX_Control(pDX, IDC_ED_DAMAGE15, m_edDamage[15])

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedRaPhysical):
        def ON_BN_CLICKED(arg0, OnBnClickedRaEnergy):
            def ON_EN_CHANGE(arg0, OnEnChangeEdDamage00):
                def ON_EN_CHANGE(arg0, OnEnChangeEdDamage01):
                    def ON_EN_CHANGE(arg0, OnEnChangeEdDamage02):
                        def ON_EN_CHANGE(arg0, OnEnChangeEdDamage03):
                            def ON_EN_CHANGE(arg0, OnEnChangeEdDamage04):
                                def ON_EN_CHANGE(arg0, OnEnChangeEdDamage05):
                                    def ON_EN_CHANGE(arg0, OnEnChangeEdDamage06):
                                        def ON_EN_CHANGE(arg0, OnEnChangeEdDamage07):
                                            def ON_EN_CHANGE(arg0, OnEnChangeEdDamage08):
                                                def ON_EN_CHANGE(arg0, OnEnChangeEdDamage09):
                                                    def ON_EN_CHANGE(arg0, OnEnChangeEdDamage10):
                                                        def ON_EN_CHANGE(arg0, OnEnChangeEdDamage11):
                                                            def ON_EN_CHANGE(arg0, OnEnChangeEdDamage12):
                                                                def ON_EN_CHANGE(arg0, OnEnChangeEdDamage13):
                                                                    def ON_EN_CHANGE(arg0, OnEnChangeEdDamage14):
                                                                        def ON_EN_CHANGE(arg0, OnEnChangeEdDamage15):
                                                                            def END_MESSAGE_MAP():


                                                                                # CAttackTypePane diagnostics

                                                                                # #ifdef _DEBUG  (preprocessor? i barely know her)
                                                                                def AssertValid(self) -> None:
                                                                                    CResizeFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CResizeFormView.Dump(dc)
# #endif
# #endif //_DEBUG


# CAttackTypePane message handlers
def SetAnimEventData(self, pAnimData) -> None:
    if not pAnimData:
        SetEnable(False)
    else:
        m_raEnergy.EnableWindow(True)
        m_raPhysical.EnableWindow(True)

        pAnimData.AnimEventSort()

        for i in range(0, MAX_HIT_EVENT_COUNT):
            m_vEventAnimHit[i] = None
            m_edDamage[i].SetWindowText("")
            m_edDamage[i].EnableWindow(False)

        nCount = 0
        for i in range(0, pAnimData.vecAnimEvent.size()):
            if pAnimData.vecAnimEvent[i].eEventID == EVENT_ANIM_HIT and pAnimData.vecAnimEvent[i].fTime > 0.0:
                m_vEventAnimHit[nCount] = pAnimData.vecAnimEvent[i]
                if m_vEventAnimHit[nCount]:
                    sDamage: "CString" = None
                    sDamage.Format("%d", m_vEventAnimHit[nCount].uiDamage)
                    m_edDamage[nCount].SetWindowText(sDamage)
                    m_edDamage[nCount].EnableWindow(True)

                    if m_vEventAnimHit[nCount].eAttackType == ATTACK_TYPE_PHYSICAL:
                        m_raEnergy.SetCheck(False)
                        m_raPhysical.SetCheck(True)

                    else:
                        m_raEnergy.SetCheck(True)
                        m_raPhysical.SetCheck(False)

                nCount += 1


def SetEnable(self, bEnable) -> None:
    m_raEnergy.EnableWindow(bEnable)
    m_raPhysical.EnableWindow(bEnable)
    for i in range(0, MAX_HIT_EVENT_COUNT):
        m_vEventAnimHit[i] = None
        m_edDamage[i].SetWindowText("")
        m_edDamage[i].EnableWindow(bEnable)
def OnBnClickedRaPhysical(self) -> None:
    if m_vEventAnimHit[0]:
        if m_vEventAnimHit[0].eAttackType == ATTACK_TYPE_PHYSICAL:
            return

    for i in range(0, MAX_HIT_EVENT_COUNT):
        if m_vEventAnimHit[i]:
            m_vEventAnimHit[i].eAttackType = ATTACK_TYPE_PHYSICAL


    GetSafeInstance(CPropertyPane).SetAttackType(ATTACK_TYPE_PHYSICAL)

    CModelToolApplication.GetInstance().SetDataChanged()

def OnBnClickedRaEnergy(self) -> None:
    if m_vEventAnimHit[0]:
        if m_vEventAnimHit[0].eAttackType == ATTACK_TYPE_ENERGY:
            return

    for i in range(0, MAX_HIT_EVENT_COUNT):
        if m_vEventAnimHit[i]:
            m_vEventAnimHit[i].eAttackType = ATTACK_TYPE_ENERGY

    GetSafeInstance(CPropertyPane).SetAttackType(ATTACK_TYPE_ENERGY)

    CModelToolApplication.GetInstance().SetDataChanged()

def ChangeDamage(self, nIndex) -> None:
    sDamage: "CString" = None

    if not m_vEventAnimHit[nIndex]:
        return

    # 총합이 100이 넘으면 에러를 출력하고 원래값으로 되돌린다.
    nTotalDamage = 0
    for i in range(0, MAX_HIT_EVENT_COUNT):
        if m_edDamage[i]:
            m_edDamage[i].GetWindowText(sDamage)
            nTotalDamage += atoi(sDamage)

    if nTotalDamage <= 100:
        m_edDamage[nIndex].GetWindowText(sDamage)
        uiDamage = (atoi(sDamage))
        if m_vEventAnimHit[nIndex].uiDamage != uiDamage:
            m_vEventAnimHit[nIndex].uiDamage = uiDamage
            CModelToolApplication.GetInstance().SetDataChanged()
    else:  # 100보다 크면
        #sDamage.Format(L"%d", m_vEventAnimHit[nIndex]->uiDamage);
        #m_edDamage[nIndex].SetWindowText(sDamage);
        MessageBox("Total Damage is Over then 100")

def OnEnChangeEdDamage00(self) -> None:
    ChangeDamage(0)

def OnEnChangeEdDamage01(self) -> None:
    ChangeDamage(1)

def OnEnChangeEdDamage02(self) -> None:
    ChangeDamage(2)

def OnEnChangeEdDamage03(self) -> None:
    ChangeDamage(3)

def OnEnChangeEdDamage04(self) -> None:
    ChangeDamage(4)

def OnEnChangeEdDamage05(self) -> None:
    ChangeDamage(5)

def OnEnChangeEdDamage06(self) -> None:
    ChangeDamage(6)

def OnEnChangeEdDamage07(self) -> None:
    ChangeDamage(7)

def OnEnChangeEdDamage08(self) -> None:
    ChangeDamage(8)

def OnEnChangeEdDamage09(self) -> None:
    ChangeDamage(9)

def OnEnChangeEdDamage10(self) -> None:
    ChangeDamage(10)

def OnEnChangeEdDamage11(self) -> None:
    ChangeDamage(11)

def OnEnChangeEdDamage12(self) -> None:
    ChangeDamage(12)

def OnEnChangeEdDamage13(self) -> None:
    ChangeDamage(13)

def OnEnChangeEdDamage14(self) -> None:
    ChangeDamage(14)

def OnEnChangeEdDamage15(self) -> None:
    ChangeDamage(15)

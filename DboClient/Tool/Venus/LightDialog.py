# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/LightDialog.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/LightDialog.cpp` (377 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# LightDialog.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from LightDialog import *  # noqa: F403 (it is fine)
from ..lightdialog import *  # noqa: F403 (it is fine)

from VenusConfig import *  # noqa: F403 (it is fine)

from VenusFramework import *  # noqa: F403 (it is fine)

# CLightDialog 대화 상자입니다.

g_LightString = [ "rpLIGHTDIRECTIONAL", \
"rpLIGHTPOINT", \
"rpLIGHTSPOT", \
"rpLIGHTSPOTSOFT" }
g_nLightCount = 4

static RwInt32 LightFunctions[g_nLightCount] =
    rpLIGHTDIRECTIONAL,
    rpLIGHTPOINT,
    rpLIGHTSPOT,
    rpLIGHTSPOTSOFT



def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CLightDialog::IDD, pParent)
        def m_strAmbientColorR(_T) -> ",":
            def m_strAmbientColorG(_T) -> ",":
                def m_strAmbientColorB(_T) -> ",":
                    def m_strLightColorR(_T) -> ",":
                        def m_strLightColorG(_T) -> ",":
                            def m_strLightColorB(_T) -> ",":
                                def m_strLightRadius(_T) -> ",":
                                    def m_strLightAngle(_T) -> ",":
                                        def m_strLightColorAll(_T) -> ",":
                                            def m_strAmbientColorAll(_T) -> ",":
                                                m_nAmbientColorAll = 0
                                                m_nLightColorAll = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_ABMIENT_COLOR, m_AmbientColor)
    DDX_Control(pDX, IDC_ABMIENT_COLOR_R, m_AmbientColorR)
    DDX_Control(pDX, IDC_ABMIENT_COLOR_G, m_AmbientColorG)
    DDX_Control(pDX, IDC_ABMIENT_COLOR_B, m_AmbientColorB)
    DDX_Text(pDX, IDC_ABMIENT_EDIT_COLOR_R, m_strAmbientColorR)
    DDX_Text(pDX, IDC_ABMIENT_EDIT_COLOR_G, m_strAmbientColorG)
    DDX_Text(pDX, IDC_ABMIENT_EDIT_COLOR_B, m_strAmbientColorB)
    DDX_Control(pDX, IDC_LIGHT_TYPE, m_LightType)
    DDX_Control(pDX, IDC_LIGHT_COLOR, m_LightColor)
    DDX_Control(pDX, IDC_LIGHT_COLOR_R, m_LightColorR)
    DDX_Control(pDX, IDC_LIGHT_COLOR_G, m_LightColorG)
    DDX_Control(pDX, IDC_LIGHT_COLOR_B, m_LightColorB)
    DDX_Text(pDX, IDC_LIGHT_EDIT_COLOR_R, m_strLightColorR)
    DDX_Text(pDX, IDC_LIGHT_EDIT_COLOR_G, m_strLightColorG)
    DDX_Text(pDX, IDC_LIGHT_EDIT_COLOR_B, m_strLightColorB)
    DDX_Control(pDX, IDC_LIGHT_RADIUS, m_LightRadius)
    DDX_Text(pDX, IDC_LIGHT_EDIT_RADIUS, m_strLightRadius)
    DDX_Control(pDX, IDC_LIGHT_ANGLE, m_LightAngle)
    DDX_Text(pDX, IDC_LIGHT_EDIT_ANGLE, m_strLightAngle)
    DDX_Text(pDX, IDC_LIGHT_EDIT_COLOR_ALL, m_strLightColorAll)
    DDX_Control(pDX, IDC_LIGHT_COLOR_ALL, m_LightColorAll)
    DDX_Control(pDX, IDC_ABMIENT_COLOR_ALL, m_AmbientColorAll)
    DDX_Text(pDX, IDC_ABMIENT_EDIT_COLOR_ALL, m_strAmbientColorAll)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_HSCROLL():
        def ON_CBN_SELCHANGE(arg0, arg1):
            def ON_BN_CLICKED(arg0, arg1):
                def ON_BN_CLICKED(arg0, arg1):
                    def END_MESSAGE_MAP():


                        # CLightDialog 메시지 처리기입니다.
                        def GetInstance(self) -> "CLightDialog":
                            dlg: "CLightDialog" = None
                            return dlg

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.
    rect: "CRect" = None
    GetWindowRect(rect)
    posStart: "CPoint" = None
    posStart.x = GetSystemMetrics(SM_CXSCREEN) / 2 - rect.Width() / 2
    posStart.y = GetSystemMetrics(SM_CYSCREEN) / 2 - rect.Height() / 2

    rect.left += posStart.x
    rect.right += posStart.x
    rect.top += posStart.y
    rect.bottom += posStart.y
    MoveWindow(rect)


    InitSliderButton(m_AmbientColorR, 0, 255, 20, RGB(255, 0, 0))
    InitSliderButton(m_AmbientColorG, 0, 255, 20, RGB(0, 255, 0))
    InitSliderButton(m_AmbientColorB, 0, 255, 20, RGB(0, 0, 255))
    InitSliderButton(m_AmbientColorAll, 0, 255, 20, RGB(255, 255, 255))

    InitSliderButton(m_LightColorR, 0, 255, 20, RGB(255, 0, 0))
    InitSliderButton(m_LightColorG, 0, 255, 20, RGB(0, 255, 0))
    InitSliderButton(m_LightColorB, 0, 255, 20, RGB(0, 0, 255))
    InitSliderButton(m_LightColorAll, 0, 255, 20, RGB(255, 255, 255))

    InitSliderButton(m_LightRadius, 1, 200, 10, RGB(255, 255, 255))
    InitSliderButton(m_LightAngle, 1, 90, 9, RGB(255, 255, 255))

    index: "RwInt32" = None
    for i in range(0, g_nLightCount):
        index = m_LightType.AddString(g_LightString[i])
        m_LightType.SetItemData(index, LightFunctions[i])

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def InitSliderButton(self, pSlider, nStart, nEnd, nTic, color) -> None:
    pSlider.SetRange(nStart, nEnd)
    pSlider.SetTicFreq(nTic)
    pSlider.SetChannelColor(color)

def OnHScroll(self, nSBCode, nPos, pScrollBar) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    match pScrollBar.GetDlgCtrlID():
        case IDC_ABMIENT_COLOR_R:
            CVenusConfig.GetInstance().m_AmbientColor.red = m_AmbientColorR.GetPos() / 255.
        BuildAmbientColor()
        UpdateData(False)
        break
        case IDC_ABMIENT_COLOR_G:
            CVenusConfig.GetInstance().m_AmbientColor.green = m_AmbientColorG.GetPos() / 255.
        BuildAmbientColor()
        UpdateData(False)
        break
        case IDC_ABMIENT_COLOR_B:
            CVenusConfig.GetInstance().m_AmbientColor.blue = m_AmbientColorB.GetPos() / 255.
        BuildAmbientColor()
        UpdateData(False)
        break
        case IDC_ABMIENT_COLOR_ALL:
            m_nAmbientColorAll = m_AmbientColorAll.GetPos()
        CVenusConfig.GetInstance().m_AmbientColor.red = m_nAmbientColorAll / 255.
        CVenusConfig.GetInstance().m_AmbientColor.green = m_nAmbientColorAll / 255.
        CVenusConfig.GetInstance().m_AmbientColor.blue = m_nAmbientColorAll / 255.
        BuildAmbientColor()
        UpdateData(False)
        break

        case IDC_LIGHT_COLOR_R:
            CVenusConfig.GetInstance().m_LightColor.red = m_LightColorR.GetPos() / 255.
        BuildLightColor()
        UpdateData(False)
        break
        case IDC_LIGHT_COLOR_G:
            CVenusConfig.GetInstance().m_LightColor.green = m_LightColorG.GetPos() / 255.
        BuildLightColor()
        UpdateData(False)
        break
        case IDC_LIGHT_COLOR_B:
            CVenusConfig.GetInstance().m_LightColor.blue = m_LightColorB.GetPos() / 255.
        BuildLightColor()
        UpdateData(False)
        break
        case IDC_LIGHT_COLOR_ALL:
            m_nLightColorAll = m_LightColorAll.GetPos()
        CVenusConfig.GetInstance().m_LightColor.red = m_nLightColorAll / 255.
        CVenusConfig.GetInstance().m_LightColor.green = m_nLightColorAll / 255.
        CVenusConfig.GetInstance().m_LightColor.blue = m_nLightColorAll / 255.
        BuildLightColor()
        UpdateData(False)
        break

        case IDC_LIGHT_RADIUS:
            CVenusConfig.GetInstance().m_fLightRadius = m_LightRadius.GetPos()
        BuildLightRadius()
        UpdateData(False)
        break

        case IDC_LIGHT_ANGLE:
            CVenusConfig.GetInstance().m_fLightConeAngle = m_LightAngle.GetPos()
        BuildLightAngle()
        UpdateData(False)
        break


    CDialog.OnHScroll(nSBCode, nPos, pScrollBar)

def BuildData(self) -> None:
    BuildAmbientColor()

    BuildLightType()

    BuildLightColor()

    BuildLightRadius()

    BuildLightAngle()

#---------------------------------------------------------------------------
#Name		: BuildAmbientColor
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def BuildAmbientColor(self) -> None:
    R = (CVenusConfig.GetInstance().m_AmbientColor.red * 255.)
    G = (CVenusConfig.GetInstance().m_AmbientColor.green * 255.)
    B = (CVenusConfig.GetInstance().m_AmbientColor.blue * 255.)

    m_strAmbientColorR.Format("%d", R)
    m_strAmbientColorG.Format("%d", G)
    m_strAmbientColorB.Format("%d", B)
    m_strAmbientColorAll.Format("%d", m_nAmbientColorAll)

    m_AmbientColorR.SetPos(R)
    m_AmbientColorG.SetPos(G)
    m_AmbientColorB.SetPos(B)
    m_AmbientColorAll.SetPos(m_nAmbientColorAll)
    UpdateData(False)

    m_AmbientColor.SetColor(R, G, B)

    Invalidate(False)

    CVenusFramework.GetInstance().UpdateAmbient()

#---------------------------------------------------------------------------
#Name		: BuildLightType
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def BuildLightType(self) -> None:
    for i in range(0, g_nLightCount):
        if LightFunctions[i] == CVenusConfig.GetInstance().m_nLightType:
            m_LightType.SetCurSel(i)
            break

#---------------------------------------------------------------------------
#Name		: BuildLightColor
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def BuildLightColor(self) -> None:
    R = (CVenusConfig.GetInstance().m_LightColor.red * 255.)
    G = (CVenusConfig.GetInstance().m_LightColor.green * 255.)
    B = (CVenusConfig.GetInstance().m_LightColor.blue * 255.)

    m_strLightColorR.Format("%d", R)
    m_strLightColorG.Format("%d", G)
    m_strLightColorB.Format("%d", B)
    m_strLightColorAll.Format("%d", m_nLightColorAll)

    m_LightColorR.SetPos(R)
    m_LightColorG.SetPos(G)
    m_LightColorB.SetPos(B)
    m_LightColorAll.SetPos(m_nLightColorAll)
    UpdateData(False)

    m_LightColor.SetColor(R, G, B)
    Invalidate(False)

    CVenusFramework.GetInstance().UpdateMainLight()

#---------------------------------------------------------------------------
#Name		: BuildLightRadius
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def BuildLightRadius(self) -> None:
    m_strLightRadius.Format("%d", CVenusConfig.GetInstance().m_fLightRadius)

    m_LightRadius.SetPos(CVenusConfig.GetInstance().m_fLightRadius)

    UpdateData(False)
    CVenusFramework.GetInstance().UpdateMainLight()

#---------------------------------------------------------------------------
#Name		: BuildLightAngle
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def BuildLightAngle(self) -> None:
    m_strLightAngle.Format("%d", CVenusConfig.GetInstance().m_fLightConeAngle)

    m_LightAngle.SetPos(CVenusConfig.GetInstance().m_fLightConeAngle)

    UpdateData(False)
    CVenusFramework.GetInstance().UpdateMainLight()
def OnCbnSelchangeLightType(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    CVenusConfig.GetInstance().m_nLightType = m_LightType.GetItemData(m_LightType.GetCurSel())
    CVenusFramework.GetInstance().CreateMainLight()

def OnBnClickedLightColor(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    dlg: "CColorDialog" = None
    if dlg.DoModal() != IDOK:
        return

    colorVertex = dlg.GetColor()
    CVenusConfig.GetInstance().m_LightColor.red = GetRValue(colorVertex) / 255.
    CVenusConfig.GetInstance().m_LightColor.green = GetGValue(colorVertex) / 255.
    CVenusConfig.GetInstance().m_LightColor.blue = GetBValue(colorVertex) / 255.

    BuildLightColor()

def OnBnClickedAbmientColor(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    dlg: "CColorDialog" = None
    if dlg.DoModal() != IDOK:
        return

    colorVertex = dlg.GetColor()
    CVenusConfig.GetInstance().m_AmbientColor.red = GetRValue(colorVertex) / 255.
    CVenusConfig.GetInstance().m_AmbientColor.green = GetGValue(colorVertex) / 255.
    CVenusConfig.GetInstance().m_AmbientColor.blue = GetBValue(colorVertex) / 255.

    BuildAmbientColor()

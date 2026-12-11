# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/PostEffectDialog.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/PostEffectDialog.cpp` (129 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PostEffectDialog.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from PostEffectDialog import *  # noqa: F403 (it is fine)

from VenusCamera import *  # noqa: F403 (it is fine)

# CPostEffectDialog dialog

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPostEffectDialog::IDD, pParent)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_FILTER_ENABLE, m_btnFilterEnable)
    DDX_Control(pDX, IDC_FILTER_SLIDER_POWER_HEIGHT, m_sliderPowerHeight)
    DDX_Control(pDX, IDC_FILTER_SLIDER_SPACE_HEIGHT, m_sliderSpaceHeight)
    DDX_Text(pDX, IDC_FILTER_EDIT_POWER_HEIGHT, m_strPowerHeight)
    DDX_Text(pDX, IDC_FILTER_EDIT_SPACE_HEIGHT, m_strSpaceHeight)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedFilterEnable):
        def ON_WM_HSCROLL():
            def END_MESSAGE_MAP():


                # CPostEffectDialog message handlers

                # CLightDialog 메시지 처리기입니다.
                def GetInstance(self) -> "CPostEffectDialog":
                    dlg: "CPostEffectDialog" = None
                    return dlg
def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    # TODO:  Add extra initialization here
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

    byFilters = CNtlPostEffectCamera.GetPostEffectFilters()
    if byFilters == POST_EFFECT_FILTER_HDR:
        m_btnFilterEnable.SetCheck(True)
    else:
        m_btnFilterEnable.SetCheck(False)


    InitSliderButton(m_sliderPowerHeight, 0, 100, 5, RGB(255, 0, 0))
    m_sliderPowerHeight.SetPos((CNtlPostEffectCamera.GetInstance().m_fMonoPowerHeight))
    m_strPowerHeight.Format("%f", CNtlPostEffectCamera.GetInstance().m_fMonoPowerHeight)

    InitSliderButton(m_sliderSpaceHeight, 0, 100, 5, RGB(0, 255, 0))
    m_sliderSpaceHeight.SetPos((CNtlPostEffectCamera.GetInstance().m_vRGB2Y.y * 20.) + 20)
    m_strSpaceHeight.Format("%f", CNtlPostEffectCamera.GetInstance().m_vRGB2Y.y)

    UpdateData(False)

    return True  # return TRUE unless you set the focus to a control
    # EXCEPTION: OCX Property Pages should return FALSE

def InitSliderButton(self, pSlider, nStart, nEnd, nTic, color) -> None:
    pSlider.SetRange(nStart, nEnd)
    pSlider.SetTicFreq(nTic)
    pSlider.SetChannelColor(color)

def OnBnClickedFilterEnable(self) -> None:
    if m_btnFilterEnable.GetCheck():
        CNtlPostEffectCamera.SetPostEffectFilters(POST_EFFECT_FILTER_HDR)
    else:
        CNtlPostEffectCamera.SetPostEffectFilters(POST_EFFECT_FILTER_NONE)

def OnHScroll(self, nSBCode, nPos, pScrollBar) -> None:
    # TODO: Add your message handler code here and/or call default
    match pScrollBar.GetDlgCtrlID():
        case IDC_FILTER_SLIDER_POWER_HEIGHT:
            CNtlPostEffectCamera.GetInstance().m_fMonoPowerHeight = m_sliderPowerHeight.GetPos()
        m_strPowerHeight.Format("%f", CNtlPostEffectCamera.GetInstance().m_fMonoPowerHeight)
        UpdateData(False)
        break
        case IDC_FILTER_SLIDER_SPACE_HEIGHT:
            CNtlPostEffectCamera.GetInstance().m_vRGB2Y.y = (m_sliderSpaceHeight.GetPos() - 20) / 20.
        m_strSpaceHeight.Format("%f", CNtlPostEffectCamera.GetInstance().m_vRGB2Y.y)
        UpdateData(False)
        break

    CDialog.OnHScroll(nSBCode, nPos, pScrollBar)

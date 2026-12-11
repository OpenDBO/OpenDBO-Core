# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/StatusBarDialog.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/StatusBarDialog.cpp` (183 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# StatusBarDialog.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from StatusBarDialog import *  # noqa: F403 (it is fine)
from ..statusbardialog import *  # noqa: F403 (it is fine)

from ..venusconfig import *  # noqa: F403 (it is fine)
from VenusFramework import *  # noqa: F403 (it is fine)


# CStatusBarDialog 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CStatusBarDialog::IDD, pParent)
        def m_fFps() -> ",":
            def m_strTimeSpeed(_T) -> ",":
                def m_nPolygonCount() -> ",":
                    def m_nEffectCount() -> ",":
                        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_TRACE_LIST, m_TraceList)
    DDX_Text(pDX, IDC_FPS, m_fFps)
    DDX_Control(pDX, IDC_TIME_SPEED, m_TimeSpeedSlider)
    DDX_Text(pDX, IDC_EDIT_TIME_SPEED, m_strTimeSpeed)
    DDX_Control(pDX, IDC_TIME_PAUSE, m_btnTimePause)
    DDX_Text(pDX, IDC_POLYGON_COUNT, m_nPolygonCount)
    DDX_Text(pDX, IDC_EFFECT_COUNT, m_nEffectCount)
    DDX_Control(pDX, IDC_SHOW_GRID, m_ShowGrid)
    DDX_Control(pDX, IDC_SHOW_TERRAIN, m_ShowTerrain)
    DDX_Control(pDX, IDC_SHOW_SKY, m_ShowObject)
    DDX_Control(pDX, IDC_TIME_REPEAT, m_btnTimeRepeat)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def ON_BN_CLICKED(arg0, arg1):
            def ON_WM_HSCROLL():
                def ON_BN_CLICKED(arg0, arg1):
                    def ON_BN_CLICKED(arg0, arg1):
                        def ON_BN_CLICKED(arg0, arg1):
                            def ON_BN_CLICKED(arg0, arg1):
                                def END_MESSAGE_MAP():

                                    def GetInstance(self) -> "CStatusBarDialog":
                                        dlg: "CStatusBarDialog" = None
                                        return dlg

# CStatusBarDialog 메시지 처리기입니다.

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.
    m_TimeSpeedSlider.SetRange(1, 50)
    m_TimeSpeedSlider.SetTic(10)
    m_TimeSpeedSlider.SetTicFreq(5)
    m_TimeSpeedSlider.SetChannelColor(RGB(0, 255, 0))
    m_TimeSpeedSlider.SetPos((CVenusConfig.GetInstance().m_fTimeSpeed * 10.))

    m_strTimeSpeed.Format("%1.1f", CVenusConfig.GetInstance().m_fTimeSpeed)

    UpdateDymmyButton()

    UpdateTimeButton()

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def OnSize(self, nType, cx, cy) -> None:
    CDialog.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

def InsertTrace(self, strTrace) -> None:
    m_TraceList.AddString(strTrace)

def BuildData(self) -> None:
    UpdateDymmyButton()
    UpdateTime()
def UpdateDymmyButton(self) -> None:
    m_ShowGrid.SetCheck(CVenusConfig.GetInstance().m_bShowGrid)
    m_ShowTerrain.SetCheck(CVenusConfig.GetInstance().m_bShowTerrain)
    m_ShowObject.SetCheck(False)

    UpdateData(False)


def UpdateFps(self, fFps) -> None:
    m_fFps = fFps
    UpdateData(False)

def UpdateTime(self) -> None:
    m_strTimeSpeed.Format("%1.1f", CVenusConfig.GetInstance().m_fTimeSpeed)
    m_TimeSpeedSlider.SetPos((CVenusConfig.GetInstance().m_fTimeSpeed * 10.))
    UpdateTimeButton()

def UpdateTimeButton(self) -> None:
    m_btnTimePause.SetCheck(CVenusConfig.GetInstance().m_bTimePause)
    m_btnTimeRepeat.SetCheck(CVenusConfig.GetInstance().m_bTimeRepeat)

def UpdateCount(self, nEffectCount, nPolygonCount) -> None:
    m_nEffectCount = nEffectCount
    m_nPolygonCount = nPolygonCount
    UpdateData(False)

def OnBnClickedTimePause(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    CVenusConfig.GetInstance().m_bTimePause = m_btnTimePause.GetCheck()
def OnBnClickedTimeRepeat(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    CVenusConfig.GetInstance().m_bTimeRepeat = m_btnTimeRepeat.GetCheck()

def OnHScroll(self, nSBCode, nPos, pScrollBar) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    match pScrollBar.GetDlgCtrlID():
        case IDC_TIME_SPEED:
            CVenusConfig.GetInstance().m_fTimeSpeed = m_TimeSpeedSlider.GetPos() / 10.
        m_strTimeSpeed.Format("%1.1f", CVenusConfig.GetInstance().m_fTimeSpeed)
        UpdateData(False)
        break

    CDialog.OnHScroll(nSBCode, nPos, pScrollBar)

def OnBnClickedShowGrid(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    CVenusConfig.GetInstance().m_bShowGrid = m_ShowGrid.GetCheck()

def OnBnClickedShowObject(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    CVenusFramework.GetInstance().ShowObject(m_ShowObject.GetCheck())

def OnBnClickedShowTerrain(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    CVenusConfig.GetInstance().m_bShowTerrain = m_ShowTerrain.GetCheck()
    CVenusFramework.GetInstance().ShowTerrain(CVenusConfig.GetInstance().m_bShowTerrain)

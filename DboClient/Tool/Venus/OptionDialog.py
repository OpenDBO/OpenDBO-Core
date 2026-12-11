# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/OptionDialog.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/OptionDialog.cpp` (263 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# OptionDialog.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from OptionDialog import *  # noqa: F403 (it is fine)
from ..optiondialog import *  # noqa: F403 (it is fine)

from VenusFramework import *  # noqa: F403 (it is fine)

from ..venusconfig import *  # noqa: F403 (it is fine)
from ..venusgrid import *  # noqa: F403 (it is fine)
from ..venuscamera import *  # noqa: F403 (it is fine)

# COptionDialog 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(COptionDialog::IDD, pParent)
        def m_fObjectMoveSpeed() -> ",":
            def m_fObjectRotateSpeed() -> ",":
                def m_fObjectScaleSpeed() -> ",":
                    def m_fCameraMoveSpeed() -> ",":
                        def m_fCameraRotateSpeed() -> ",":
                            def m_fCameraWheelSpeed() -> ",":
                                def m_strGridWidth(_T) -> ",":
                                    def m_strGridCount(_T) -> ",":
                                        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_GRID_WIDTH, m_GridWidthSlider)
    DDX_Control(pDX, IDC_GRID_COUNT, m_GridCountSlider)
    DDX_Text(pDX, IDC_EDIT_OBJECT_MOVE_SPEED, m_fObjectMoveSpeed)
    DDX_Text(pDX, IDC_EDIT_OBJECT_ROTATE_SPEED, m_fObjectRotateSpeed)
    DDX_Text(pDX, IDC_EDIT_OBJECT_SCALE_SPEED, m_fObjectScaleSpeed)
    DDX_Control(pDX, IDC_OBJECT_MOVE_SPEED, m_ObjectMoveSpeedSlider)
    DDX_Control(pDX, IDC_OBJECT_ROTATE_SPEED, m_ObjectRotateSpeedSlider)
    DDX_Control(pDX, IDC_OBJECT_SCALE_SPEED, m_ObjectScaleSpeedSlider)
    DDX_Control(pDX, IDC_CAMERA_MOVE_SPEED, m_CameraMoveSpeedSlider)
    DDX_Control(pDX, IDC_CAMERA_ROTATE_SPEED, m_CameraRotateSpeedSlider)
    DDX_Control(pDX, IDC_CAMERA_WHEEL_SPEED, m_CameraWheelSpeedSlider)
    DDX_Text(pDX, IDC_EDIT_CAMERA_MOVE_SPEED, m_fCameraMoveSpeed)
    DDX_Text(pDX, IDC_EDIT_CAMERA_ROTATE_SPEED, m_fCameraRotateSpeed)
    DDX_Text(pDX, IDC_EDIT_CAMERA_WHEEL_SPEED, m_fCameraWheelSpeed)
    DDX_Control(pDX, IDC_BACKGROUND, m_BackGroundButton)
    DDX_Text(pDX, IDC_EDIT_GRID_WIDTH, m_strGridWidth)
    DDX_Text(pDX, IDC_EDIT_GRID_COUNT, m_strGridCount)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def ON_WM_HSCROLL():
            def ON_BN_CLICKED(arg0, arg1):
                def END_MESSAGE_MAP():


                    # COptionDialog 메시지 처리기입니다.
                    def GetInstance(self) -> "COptionDialog":
                        dlg: "COptionDialog" = None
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

    # =====================================================================
    # Grid
    # =====================================================================
    m_GridWidthSlider.SetRange(1, 50)
    m_GridWidthSlider.SetTic(10)
    m_GridWidthSlider.SetTicFreq(5)
    m_GridWidthSlider.SetChannelColor(RGB(0, 255, 0))
    BuildGridWidth()

    m_GridCountSlider.SetRange(10, 100)
    m_GridCountSlider.SetTicFreq(5)
    m_GridCountSlider.SetTic(10)
    m_GridCountSlider.SetChannelColor(RGB(0, 0, 255))
    BuildGridCount()

    # =====================================================================
    # Object Edit
    # =====================================================================
    m_fObjectMoveSpeed = CVenusConfig.GetInstance().m_fEditMoveSpeed
    m_fObjectRotateSpeed = CVenusConfig.GetInstance().m_fEditRotateSpeed
    m_fObjectScaleSpeed = CVenusConfig.GetInstance().m_fEditScaleSpeed

    m_ObjectMoveSpeedSlider.SetRange(1, 100)
    m_ObjectMoveSpeedSlider.SetTic(10)
    m_ObjectMoveSpeedSlider.SetTicFreq(5)
    m_ObjectMoveSpeedSlider.SetChannelColor(RGB(255, 0, 0))
    m_ObjectMoveSpeedSlider.SetPos((m_fObjectMoveSpeed * 1000.))

    m_ObjectRotateSpeedSlider.SetRange(1, 100)
    m_ObjectRotateSpeedSlider.SetTicFreq(5)
    m_ObjectRotateSpeedSlider.SetTic(10)
    m_ObjectRotateSpeedSlider.SetChannelColor(RGB(0, 255, 0))
    m_ObjectRotateSpeedSlider.SetPos((m_fObjectRotateSpeed * 10.))

    m_ObjectScaleSpeedSlider.SetRange(1, 100)
    m_ObjectScaleSpeedSlider.SetTicFreq(5)
    m_ObjectScaleSpeedSlider.SetTic(10)
    m_ObjectScaleSpeedSlider.SetChannelColor(RGB(0, 0, 255))
    m_ObjectScaleSpeedSlider.SetPos((m_fObjectScaleSpeed * 1000.))


    # =====================================================================
    # Camera
    # =====================================================================
    m_fCameraMoveSpeed = CVenusCamera.GetInstance().GetMoveSpeed()
    m_fCameraRotateSpeed = CVenusCamera.GetInstance().GetRotationSpeed()
    m_fCameraWheelSpeed = CVenusCamera.GetInstance().GetWheelSpeed()

    m_CameraMoveSpeedSlider.SetRange(1, 100)
    m_CameraMoveSpeedSlider.SetTic(10)
    m_CameraMoveSpeedSlider.SetTicFreq(5)
    m_CameraMoveSpeedSlider.SetChannelColor(RGB(255, 0, 0))
    m_CameraMoveSpeedSlider.SetPos((m_fCameraMoveSpeed * 100.))

    m_CameraRotateSpeedSlider.SetRange(1, 100)
    m_CameraRotateSpeedSlider.SetTicFreq(5)
    m_CameraRotateSpeedSlider.SetTic(10)
    m_CameraRotateSpeedSlider.SetChannelColor(RGB(0, 255, 0))
    m_CameraRotateSpeedSlider.SetPos((m_fCameraMoveSpeed * 100.))

    m_CameraWheelSpeedSlider.SetRange(1, 100)
    m_CameraWheelSpeedSlider.SetTicFreq(5)
    m_CameraWheelSpeedSlider.SetTic(10)
    m_CameraWheelSpeedSlider.SetChannelColor(RGB(0, 0, 255))
    m_CameraWheelSpeedSlider.SetPos((m_fCameraMoveSpeed * 100.))


    m_BackGroundButton.SetColor(CVenusFramework.GetInstance().GetBackGroundColor().red, CVenusFramework.GetInstance().GetBackGroundColor().green, CVenusFramework.GetInstance().GetBackGroundColor().blue)

    UpdateData(False)

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def OnSize(self, nType, cx, cy) -> None:
    CDialog.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

def OnHScroll(self, nSBCode, nPos, pScrollBar) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    match pScrollBar.GetDlgCtrlID():
        case IDC_GRID_WIDTH:
            CVenusGrid.GetInstance().SetGridWidth(m_GridWidthSlider.GetPos() / 10.)
        BuildGridWidth()
        break
        case IDC_GRID_COUNT:
            CVenusGrid.GetInstance().CreateGrid(m_GridCountSlider.GetPos())
        BuildGridCount()
        break

        case IDC_OBJECT_MOVE_SPEED:
            m_fObjectMoveSpeed = m_ObjectMoveSpeedSlider.GetPos() / 1000.
        CVenusConfig.GetInstance().m_fEditMoveSpeed = m_fObjectMoveSpeed
        UpdateData(False)
        break
        case IDC_OBJECT_ROTATE_SPEED:
            m_fObjectRotateSpeed = m_ObjectRotateSpeedSlider.GetPos() / 10.
        CVenusConfig.GetInstance().m_fEditRotateSpeed = m_fObjectRotateSpeed
        UpdateData(False)
        break
        case IDC_OBJECT_SCALE_SPEED:
            m_fObjectScaleSpeed = m_ObjectScaleSpeedSlider.GetPos() / 1000.
        CVenusConfig.GetInstance().m_fEditScaleSpeed = m_fObjectScaleSpeed
        UpdateData(False)
        break

        case IDC_CAMERA_MOVE_SPEED:
            m_fCameraMoveSpeed = m_CameraMoveSpeedSlider.GetPos() / 100.
        CVenusCamera.GetInstance().SetMoveSpeed( m_fCameraMoveSpeed)
        UpdateData(False)
        break
        case IDC_CAMERA_ROTATE_SPEED:
            m_fCameraRotateSpeed = m_CameraRotateSpeedSlider.GetPos() / 100.
        CVenusCamera.GetInstance().SetRotationSpeed( m_fCameraRotateSpeed)
        UpdateData(False)
        break
        case IDC_CAMERA_WHEEL_SPEED:
            m_fCameraWheelSpeed = m_CameraWheelSpeedSlider.GetPos() / 100.
        CVenusCamera.GetInstance().SetWheelSpeed( m_fCameraWheelSpeed)
        UpdateData(False)
        break
    CDialog.OnHScroll(nSBCode, nPos, pScrollBar)

#---------------------------------------------------------------------------
#Name		: BuildGridWidth
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def BuildGridWidth(self) -> None:
    m_strGridWidth.Format("%3.2f", CVenusGrid.GetInstance().GetGridWidth())
    m_GridWidthSlider.SetPos((CVenusGrid.GetInstance().GetGridWidth() * 10.))

    UpdateData(False)

#---------------------------------------------------------------------------
#Name		: BuildGridWidth
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def BuildGridCount(self) -> None:
    m_strGridCount.Format("%d", CVenusGrid.GetInstance().GetTileCount())
    m_GridCountSlider.SetPos(CVenusGrid.GetInstance().GetTileCount())

    UpdateData(False)


def OnBnClickedBackground(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    dlg: "CColorDialog" = None
    if dlg.DoModal() != IDOK:
        return

    colorVertex = dlg.GetColor()
    rgba = [GetRValue(colorVertex), GetGValue(colorVertex), GetBValue(colorVertex), 255]
    CVenusFramework.GetInstance().SetBackGroundColor(rgba)
    m_BackGroundButton.SetColor(CVenusFramework.GetInstance().GetBackGroundColor().red, CVenusFramework.GetInstance().GetBackGroundColor().green, CVenusFramework.GetInstance().GetBackGroundColor().blue)
    Invalidate(False)

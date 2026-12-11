# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/EditDialog.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/EditDialog.cpp` (464 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# EditDialog.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from EditDialog import *  # noqa: F403 (it is fine)
from ..editdialog import *  # noqa: F403 (it is fine)

from VenusConfig import *  # noqa: F403 (it is fine)

from VenusPropertyContainer import *  # noqa: F403 (it is fine)
from VenusVisualManager import *  # noqa: F403 (it is fine)

# CEditDialog 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CEditDialog::IDD, pParent)
        def m_strAbsoluteX(_T) -> ",":
            def m_strAbsoluteY(_T) -> ",":
                def m_strAbsoluteZ(_T) -> ",":
                    def m_strOffsetX(_T) -> ",":
                        def m_strOffsetY(_T) -> ",":
                            def m_strOffsetZ(_T) -> ",":
                                pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_ABSOLUTE_X, m_strAbsoluteX)
    DDX_Text(pDX, IDC_ABSOLUTE_Y, m_strAbsoluteY)
    DDX_Text(pDX, IDC_ABSOLUTE_Z, m_strAbsoluteZ)
    DDX_Text(pDX, IDC_OFFSET_X, m_strOffsetX)
    DDX_Text(pDX, IDC_OFFSET_Y, m_strOffsetY)
    DDX_Text(pDX, IDC_OFFSET_Z, m_strOffsetZ)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def ON_EN_CHANGE(arg0, arg1):
            def ON_EN_CHANGE(arg0, arg1):
                def ON_EN_CHANGE(arg0, arg1):
                    def ON_EN_CHANGE(arg0, arg1):
                        def ON_EN_CHANGE(arg0, arg1):
                            def ON_EN_CHANGE(arg0, arg1):
                                def ON_EN_KILLFOCUS(arg0, arg1):
                                    def ON_EN_KILLFOCUS(arg0, arg1):
                                        def ON_EN_KILLFOCUS(arg0, arg1):
                                            def ON_EN_KILLFOCUS(arg0, arg1):
                                                def ON_EN_KILLFOCUS(arg0, arg1):
                                                    def ON_EN_KILLFOCUS(arg0, arg1):
                                                        def END_MESSAGE_MAP():


                                                            # CEditDialog 메시지 처리기입니다.

                                                            def GetInstance(self) -> "CEditDialog":
                                                                dlg: "CEditDialog" = None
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

    Clear()

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def OnSize(self, nType, cx, cy) -> None:
    CDialog.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.


def PreTranslateMessage(self, pMsg) -> "BOOL":
    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.
    if pMsg.message == WM_KEYDOWN:
        if pMsg.wParam == VK_RETURN:
            if self.GetFocus().GetSafeHwnd() == GetDlgItem(IDC_ABSOLUTE_X).GetSafeHwnd() or self.GetFocus().GetSafeHwnd() == GetDlgItem(IDC_ABSOLUTE_Y).GetSafeHwnd() or self.GetFocus().GetSafeHwnd() == GetDlgItem(IDC_ABSOLUTE_Z).GetSafeHwnd():
                if self.GetFocus().GetSafeHwnd() == GetDlgItem(IDC_ABSOLUTE_X).GetSafeHwnd():
                    SetEditPoint_X(atof(m_strAbsoluteX))
                elif self.GetFocus().GetSafeHwnd() == GetDlgItem(IDC_ABSOLUTE_Y).GetSafeHwnd():
                    SetEditPoint_Y(atof(m_strAbsoluteY))
                elif self.GetFocus().GetSafeHwnd() == GetDlgItem(IDC_ABSOLUTE_Z).GetSafeHwnd():
                    SetEditPoint_Z(atof(m_strAbsoluteZ))

            if self.GetFocus().GetSafeHwnd() == GetDlgItem(IDC_OFFSET_X).GetSafeHwnd() or self.GetFocus().GetSafeHwnd() == GetDlgItem(IDC_OFFSET_Y).GetSafeHwnd() or self.GetFocus().GetSafeHwnd() == GetDlgItem(IDC_OFFSET_Z).GetSafeHwnd():
                vOffset = [ 0, 0, 0 ]
                if self.GetFocus().GetSafeHwnd() == GetDlgItem(IDC_OFFSET_X).GetSafeHwnd():
                    vOffset.x = atof(m_strOffsetX)
                elif self.GetFocus().GetSafeHwnd() == GetDlgItem(IDC_OFFSET_Y).GetSafeHwnd():
                    vOffset.y = atof(m_strOffsetY)
                elif self.GetFocus().GetSafeHwnd() == GetDlgItem(IDC_OFFSET_Z).GetSafeHwnd():
                    vOffset.z = atof(m_strOffsetZ)
                if RwV3dLength(vOffset) > 0.:
                    AddEditPoint(vOffset)
            return False
        if pMsg.wParam == VK_ESCAPE:
            return False
    return CDialog.PreTranslateMessage(pMsg)

def Clear(self) -> None:
    m_strAbsoluteX.Format("0.0")
    m_strAbsoluteY.Format("0.0")
    m_strAbsoluteZ.Format("0.0")

    m_strOldAbsoluteX = m_strAbsoluteX
    m_strOldAbsoluteY = m_strAbsoluteY
    m_strOldAbsoluteZ = m_strAbsoluteZ


    m_strOffsetX = ""
    m_strOffsetY = ""
    m_strOffsetZ = ""

    GetDlgItem(IDC_ABSOLUTE_X).EnableWindow(False)
    GetDlgItem(IDC_ABSOLUTE_Y).EnableWindow(False)
    GetDlgItem(IDC_ABSOLUTE_Z).EnableWindow(False)
    GetDlgItem(IDC_OFFSET_X).EnableWindow(False)
    GetDlgItem(IDC_OFFSET_Y).EnableWindow(False)
    GetDlgItem(IDC_OFFSET_Z).EnableWindow(False)

    UpdateData(False)

def SetAbsolute(self) -> None:
    m_strOldAbsoluteX = m_strAbsoluteX = ""
    m_strOldAbsoluteY = m_strAbsoluteY = ""
    m_strOldAbsoluteZ = m_strAbsoluteZ = ""

    m_strOffsetX.Format("0.0")
    m_strOffsetY.Format("0.0")
    m_strOffsetZ.Format("0.0")

    GetDlgItem(IDC_ABSOLUTE_X).EnableWindow(True)
    GetDlgItem(IDC_ABSOLUTE_Y).EnableWindow(True)
    GetDlgItem(IDC_ABSOLUTE_Z).EnableWindow(True)
    GetDlgItem(IDC_OFFSET_X).EnableWindow(True)
    GetDlgItem(IDC_OFFSET_Y).EnableWindow(True)
    GetDlgItem(IDC_OFFSET_Z).EnableWindow(True)

    UpdateData(False)

def SetAbsolute(self, x, y, z) -> None:
    m_strAbsoluteX.Format("%f", x)
    m_strAbsoluteY.Format("%f", y)
    m_strAbsoluteZ.Format("%f", z)

    m_strOldAbsoluteX = m_strAbsoluteX
    m_strOldAbsoluteY = m_strAbsoluteY
    m_strOldAbsoluteZ = m_strAbsoluteZ

    m_strOffsetX.Format("0.0")
    m_strOffsetY.Format("0.0")
    m_strOffsetZ.Format("0.0")

    GetDlgItem(IDC_ABSOLUTE_X).EnableWindow(True)
    GetDlgItem(IDC_ABSOLUTE_Y).EnableWindow(True)
    GetDlgItem(IDC_ABSOLUTE_Z).EnableWindow(True)
    GetDlgItem(IDC_OFFSET_X).EnableWindow(True)
    GetDlgItem(IDC_OFFSET_Y).EnableWindow(True)
    GetDlgItem(IDC_OFFSET_Z).EnableWindow(True)

    UpdateData(False)

def AddEditPoint(self, vOffset) -> None:
    if CVenusConfig.GetInstance().m_nCurrentLayer == EDIT_LAYER_PATH:
        CVenusPropertyContainer.GetInstance().AddSelectControlPoint(vOffset)
    else:
        CVenusVisualManager.GetInstance().AddSelectInstanceEffectPoint(vOffset)

def SetEditPoint(self, vAbsolute) -> None:
    if CVenusConfig.GetInstance().m_nCurrentLayer == EDIT_LAYER_PATH:
        CVenusPropertyContainer.GetInstance().SetSelectControlPoint(vAbsolute)
    else:
        CVenusVisualManager.GetInstance().SetSelectInstanceEffectPoint(vAbsolute)

def SetEditPoint_X(self, x) -> None:
    if CVenusConfig.GetInstance().m_nCurrentLayer == EDIT_LAYER_PATH:
        CVenusPropertyContainer.GetInstance().SetSelectControlPoint_X(x)
    else:
        CVenusVisualManager.GetInstance().SetSelectInstanceEffectPoint_X(x)
def SetEditPoint_Y(self, y) -> None:
    if CVenusConfig.GetInstance().m_nCurrentLayer == EDIT_LAYER_PATH:
        CVenusPropertyContainer.GetInstance().SetSelectControlPoint_Y(y)
    else:
        CVenusVisualManager.GetInstance().SetSelectInstanceEffectPoint_Y(y)
def SetEditPoint_Z(self, z) -> None:
    if CVenusConfig.GetInstance().m_nCurrentLayer == EDIT_LAYER_PATH:
        CVenusPropertyContainer.GetInstance().SetSelectControlPoint_Z(z)
    else:
        CVenusVisualManager.GetInstance().SetSelectInstanceEffectPoint_Z(z)

def OnEnChangeAbsoluteX(self) -> None:
    # TODO:  여기에 컨트롤 알림 처리기 코드를 추가합니다.
    UpdateData(True)

def OnEnChangeAbsoluteY(self) -> None:
    # TODO:  여기에 컨트롤 알림 처리기 코드를 추가합니다.
    UpdateData(True)

def OnEnChangeAbsoluteZ(self) -> None:
    # TODO:  여기에 컨트롤 알림 처리기 코드를 추가합니다.
    UpdateData(True)

def OnEnChangeOffsetX(self) -> None:
    # TODO:  여기에 컨트롤 알림 처리기 코드를 추가합니다.
    UpdateData(True)

def OnEnChangeOffsetY(self) -> None:
    # TODO:  여기에 컨트롤 알림 처리기 코드를 추가합니다.
    UpdateData(True)

def OnEnChangeOffsetZ(self) -> None:
    # TODO:  여기에 컨트롤 알림 처리기 코드를 추가합니다.
    UpdateData(True)

def OnEnKillfocusAbsoluteX(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    x = atof(m_strAbsoluteX)
    if m_strOldAbsoluteX != m_strAbsoluteX:
        SetEditPoint_X(x)

def OnEnKillfocusAbsoluteY(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    y = atof(m_strAbsoluteY)
    if m_strOldAbsoluteY != m_strAbsoluteY:
        SetEditPoint_Y(y)

def OnEnKillfocusAbsoluteZ(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    z = atof(m_strAbsoluteZ)
    if m_strOldAbsoluteZ != m_strAbsoluteZ:
        SetEditPoint_Z(z)

def OnEnKillfocusOffsetX(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    vOffset = [ 0, 0, 0 ]
    vOffset.x = atof(m_strOffsetX)
    if RwV3dLength(vOffset) > 0.:
        AddEditPoint(vOffset)

def OnEnKillfocusOffsetY(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    vOffset = [ 0, 0, 0 ]
    vOffset.y = atof(m_strOffsetY)
    if RwV3dLength(vOffset) > 0.:
        AddEditPoint(vOffset)

def OnEnKillfocusOffsetZ(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    vOffset = [ 0, 0, 0 ]
    vOffset.z = atof(m_strOffsetZ)
    if RwV3dLength(vOffset) > 0.:
        AddEditPoint(vOffset)

def Reset(self) -> None:
    if CVenusConfig.GetInstance().m_nCurrentLayer == EDIT_LAYER_PATH:
        ResetSplineControlPoint()
    else:
        ResetInstanceEffect()

#------------------------------------------------------------------
#	FuncName	: ResetEditDialog
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def ResetInstanceEffect(self) -> None:
    if CVenusVisualManager.GetInstance().m_svSelectInstanceEffect.empty():
        Clear()
    elif CVenusVisualManager.GetInstance().m_svSelectInstanceEffect.size() > 1:
        SetAbsolute()
    else:
        pInstanceEffect = *CVenusVisualManager.GetInstance().m_svSelectInstanceEffect.begin()
        match CVenusConfig.GetInstance().m_nEditMode:
            case CVenusConfig::
                EDIT_MODE_MOVE:
                    pass  # TODO(snake): port the rest of this
            SetAbsolute(pInstanceEffect.GetPosition().x, pInstanceEffect.GetPosition().y, pInstanceEffect.GetPosition().z)
            break
            case CVenusConfig::
                EDIT_MODE_ROTATE:
                    pass  # TODO(snake): port the rest of this
            case CVenusConfig::
                EDIT_MODE_SCALE:
                    pass  # TODO(snake): port the rest of this
            Clear()
            break
#------------------------------------------------------------------
#	FuncName	: ResetSplineControlPoint
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def ResetSplineControlPoint(self) -> None:
    if CVenusPropertyContainer.GetInstance().m_svSelectSplineControlPoint.empty():
        Clear()
    elif CVenusPropertyContainer.GetInstance().m_svSelectSplineControlPoint.size() > 1:
        SetAbsolute()
    else:
        index = *CVenusPropertyContainer.GetInstance().m_svSelectSplineControlPoint.begin()

        match CVenusConfig.GetInstance().m_nEditMode:
            case CVenusConfig::
                EDIT_MODE_MOVE:
                    pass  # TODO(snake): port the rest of this
            SetAbsolute(CVenusPropertyContainer.GetInstance().m_pEffectSplinePath.m_pControlPoint[index].pos.x, CVenusPropertyContainer.GetInstance().m_pEffectSplinePath.m_pControlPoint[index].pos.y, CVenusPropertyContainer.GetInstance().m_pEffectSplinePath.m_pControlPoint[index].pos.z)
            break
            case CVenusConfig::
                EDIT_MODE_ROTATE:
                    pass  # TODO(snake): port the rest of this
            SetAbsolute(CVenusPropertyContainer.GetInstance().m_pEffectSplinePath.m_pControlPoint[index].rotate.x, CVenusPropertyContainer.GetInstance().m_pEffectSplinePath.m_pControlPoint[index].rotate.y, CVenusPropertyContainer.GetInstance().m_pEffectSplinePath.m_pControlPoint[index].rotate.z)
            break
            case CVenusConfig::
                EDIT_MODE_SCALE:
                    pass  # TODO(snake): port the rest of this
            Clear()
            break

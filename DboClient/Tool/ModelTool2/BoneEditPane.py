# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/BoneEditPane.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/BoneEditPane.cpp` (511 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# BoneEditPane.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool2 import *  # noqa: F403 (it is fine)
from BoneEditPane import *  # noqa: F403 (it is fine)

CBoneEditPane* CBoneEditPane.m_pInstance = None

# CBoneEditPane

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CResizeFormView(CBoneEditPane::IDD)
        m_pInstance = self
        m_pCharacter = None
        m_pProperty = None
        m_nSelectBoneIndex = 0
        m_fSensitive = 0.1

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CResizeFormView.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_CK_BONE_EDIT, m_ckEnableBoneEdit)
    DDX_Control(pDX, IDC_ED_BONE_LENGTH, m_edBoneLength)
    DDX_Control(pDX, IDC_ED_BONE_WIDTH, m_edBoneWidth)
    DDX_Control(pDX, IDC_BONE_MOVE, m_edBoneMove)
    DDX_Control(pDX, IDC_ET_SENSE, m_edBoneSensitive)
    DDX_Control(pDX, IDC_SPIN1, m_spBoneLength)
    DDX_Control(pDX, IDC_SPIN2, m_spBoneWidth)
    DDX_Control(pDX, IDC_SPIN3, m_spBoneMove)
    DDX_Control(pDX, IDC_SPIN4, m_spBoneSensitive)
    DDX_Control(pDX, IDC_CK_BONE_EDIT2, m_ckEnableBaseScale)
    DDX_Control(pDX, IDC_ED_BONE_LENGTH2, m_edBoneBaseScale)
    DDX_Control(pDX, IDC_SPIN5, m_spBaseBoneScale)
    DDX_Control(pDX, IDC_CB_BONE, m_cbBoneName)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedCkBoneEdit):
        def ON_WM_KEYDOWN():
            def ON_EN_CHANGE(arg0, OnEnChangeEdBoneLength):
                def ON_EN_CHANGE(arg0, OnEnChangeEdBoneWidth):
                    def ON_EN_CHANGE(arg0, OnEnChangeBoneMove):
                        def ON_EN_CHANGE(arg0, OnEnChangeEtSense):
                            def ON_NOTIFY(arg0, arg1, OnDeltaposSpin1):
                                def ON_NOTIFY(arg0, arg1, OnDeltaposSpin2):
                                    def ON_NOTIFY(arg0, arg1, OnDeltaposSpin3):
                                        def ON_NOTIFY(arg0, arg1, OnDeltaposSpin4):
                                            def ON_BN_CLICKED(arg0, OnBnClickedCkBoneEdit2):
                                                def ON_NOTIFY(arg0, arg1, OnDeltaposSpin5):
                                                    def ON_EN_CHANGE(arg0, OnEnChangeEdBoneLength2):
                                                        def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeCbBone):
                                                            def END_MESSAGE_MAP():


                                                                # CBoneEditPane diagnostics

                                                                # #ifdef _DEBUG  (preprocessor? i barely know her)
                                                                def AssertValid(self) -> None:
                                                                    CResizeFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CResizeFormView.Dump(dc)
# #endif
# #endif //_DEBUG


# CBoneEditPane message handlers

def OnInitialUpdate(self) -> None:
    CResizeFormView.OnInitialUpdate()

    # 툴팁 적용
    m_ToolTip.Create(self)
    m_ckEnableBoneEdit.EnableToolTips(True)
    m_ckEnableBaseScale.EnableToolTips(True)
    m_spBoneLength.EnableToolTips(True)
    m_spBoneWidth.EnableToolTips(True)
    m_spBoneMove.EnableToolTips(True)
    m_spBaseBoneScale.EnableToolTips(True)
    m_spBoneSensitive.EnableToolTips(True)
    m_ToolTip.AddTool(m_ckEnableBoneEdit, "Set On/Off of Bone Scale")
    m_ToolTip.AddTool(m_ckEnableBaseScale, "Set On/Off of Base Scale")
    m_ToolTip.AddTool(m_spBoneLength, "Control Length of Selected Bone")
    m_ToolTip.AddTool(m_spBoneWidth, "Control Width of Selected Bone")
    m_ToolTip.AddTool(m_spBoneMove, "Control Offset of Land to Model")
    m_ToolTip.AddTool(m_spBaseBoneScale, "Control Base Scale of Model")
    m_ToolTip.AddTool(m_spBoneSensitive, "Control Sensitive for Control")

def SetModel(self, pCharacter) -> None:
    USES_CONVERSION

    if not pCharacter:
        m_pCharacter = None
        m_pProperty = None

        SetEnable(False)
    else:
        m_pCharacter = pCharacter
        m_pProperty = pCharacter.GetProperty()

        # UI 초기화 작업
        m_cbBoneName.ResetContent()
        for i in range(0, m_pCharacter.GetBoneNum()):
            strBoneName = (m_pCharacter.GetBoneName(i))
            if strBoneName != "":
                m_cbBoneName.AddString(strBoneName)
        m_cbBoneName.SetCurSel(0)

        m_fSensitive = 0.1
        sBaseScale: "CString" = None
        sBaseScale.Format("%.2f", m_pCharacter.GetBaseScale())
        m_edBoneBaseScale.SetWindowText(sBaseScale)

        # 애니메이션이 설정될때까지는 비활성화로 둔다.
        SetEnable(False)

def SetEnable(self, bEnable) -> None:
    if m_pCharacter and m_pProperty:
        bBoneScale = m_pProperty.GetBoneScaleData().bBoneScale
        m_ckEnableBoneEdit.SetCheck(bBoneScale)
        bBaseScale = m_pProperty.GetBoneScaleData().bBaseScale
        m_ckEnableBaseScale.SetCheck(bBaseScale)
        OnBnClickedCkBoneEdit()
        OnBnClickedCkBoneEdit2()

    if bEnable:
        m_ckEnableBoneEdit.EnableWindow(True)
        m_ckEnableBaseScale.EnableWindow(True)
    else:
        m_ckEnableBoneEdit.EnableWindow(False)
        m_ckEnableBaseScale.EnableWindow(False)

def OnCbnSelchangeCbBone(self) -> None:
    m_nSelectBoneIndex = m_cbBoneName.GetCurSel()
    if m_nSelectBoneIndex > m_cbBoneName.GetCount():
        return

    if not m_pCharacter.SetSelectBone(m_nSelectBoneIndex):
        return

    pBoneData = m_pProperty.GetBoneScaleData()

    #Data가 변경 되어서 수정 합니다 (2006.4.27 HoHoDong)
    m_fBoneLength = pBoneData.BoneScale[m_nSelectBoneIndex].fLength
    m_fBoneWidth = pBoneData.BoneScale[m_nSelectBoneIndex].fWidth

    buf = [0,]
    sprintf(buf, "%.2f", m_fBoneLength)
    m_edBoneLength.SetWindowText(buf)

    sprintf(buf, "%.2f", m_fBoneWidth)
    m_edBoneWidth.SetWindowText(buf)

    sprintf(buf, "%.2f", pBoneData.vPosOffset.y)
    m_edBoneMove.SetWindowText(buf)

def OnBnClickedCkBoneEdit(self) -> None:
    # Bone을 Edit할지 여부를 선택한다.
    # Bone을 Edit할때만 Bone을 렌더링한다.
    bEnable = m_ckEnableBoneEdit.GetCheck()

    m_cbBoneName.EnableWindow(bEnable)
    #GetDlgItem(IDC_ET_SENSE)->EnableWindow(bEnable);
    m_edBoneLength.EnableWindow(bEnable)
    m_edBoneWidth.EnableWindow(bEnable)
    m_edBoneMove.EnableWindow(bEnable)
    #m_edBoneSensitive.EnableWindow(bEnable);
    m_spBoneLength.EnableWindow(bEnable)
    m_spBoneWidth.EnableWindow(bEnable)
    m_spBoneMove.EnableWindow(bEnable)
    #m_spBoneSensitive.EnableWindow(bEnable);

    # 캐릭터에도 설정한다.
    if m_pCharacter and m_pProperty:
        m_pCharacter.SetRenderBone(bEnable)
        m_pProperty.GetBoneScaleData().bBoneScale = bEnable

def OnBnClickedCkBoneEdit2(self) -> None:
    # Base Scale 설정을 On/Off 한다.
    bEnable = m_ckEnableBaseScale.GetCheck()

    m_edBoneBaseScale.EnableWindow(bEnable)
    m_spBaseBoneScale.EnableWindow(bEnable)

    if m_pProperty:
        m_pProperty.GetBoneScaleData().bBaseScale = bEnable

        # 캐릭터 클래스 자체에서 못해주기 때문에 여기서 해준다.

        vZeroPos = CModelToolApplication.GetInstance().GetStagePos()

        m_pCharacter.SetPosition(vZeroPos)


def OnKeyDown(self, nChar, nRepCnt, nFlags) -> None:
    # 키보드 입력으로 Bone을 변경한다.
    if m_ckEnableBoneEdit.GetCheck() == False or not m_pCharacter or not m_pProperty:
        return

    if m_pProperty:
        match nChar:
            case VK_INSERT:
                OnChangeBoneLength(True)
            break
            case VK_DELETE:
                OnChangeBoneLength(False)
            break
            case VK_HOME:
                OnChangeBoneWidth(True)
            break
            case VK_END:
                OnChangeBoneWidth(False)
            break
            case VK_PRIOR:
                OnChangeBoneMove(True)
            break
            case VK_NEXT:
                OnChangeBoneMove(False)
            break

    CResizeFormView.OnKeyDown(nChar, nRepCnt, nFlags)


def PreTranslateMessage(self, pMsg) -> "BOOL":
    if pMsg.message == WM_MOUSEMOVE:
        # 툴팁을 적용한다.
        m_ToolTip.RelayEvent(pMsg)
    WindowProc(pMsg.message, pMsg.wParam, pMsg.lParam)
    return CResizeFormView.PreTranslateMessage(pMsg)

def OnEnChangeEdBoneLength(self) -> None:
    pBoneData = m_pProperty.GetBoneScaleData()
    if pBoneData:
        sBoneLength: "CString" = None
        m_edBoneLength.GetWindowText(sBoneLength)
        #BoneData가 수정되어서 수정함(2006.4.26 HongHoDong)
        pBoneData.BoneScale[m_nSelectBoneIndex].fLength = atof(sBoneLength)

def OnEnChangeEdBoneWidth(self) -> None:
    pBoneData = m_pProperty.GetBoneScaleData()
    if pBoneData:
        sBoneWidth: "CString" = None
        m_edBoneWidth.GetWindowText(sBoneWidth)
        #BoneData가 수정되어서 수정함(2006.4.26 HongHoDong)
        pBoneData.BoneScale[m_nSelectBoneIndex].fWidth= atof(sBoneWidth)


def OnEnChangeBoneMove(self) -> None:
    pBoneData = m_pProperty.GetBoneScaleData()
    if pBoneData:
        sBoneMove: "CString" = None
        m_edBoneMove.GetWindowText(sBoneMove)
        vPosOffset = pBoneData.vPosOffset
        vPosOffset.y = atof(sBoneMove)
        m_pCharacter.SetPosOffset(vPosOffset)

def OnEnChangeEtSense(self) -> None:
    sBoneSensitive: "CString" = None
    m_edBoneSensitive.GetWindowText(sBoneSensitive)
    m_fSensitive = atof(sBoneSensitive)

def OnChangeBoneLength(self, bPlus) -> None:
    buf = [0,]
    pBoneData = m_pProperty.GetBoneScaleData()

    if bPlus:
        pBoneData.BoneScale[m_nSelectBoneIndex].fLength += m_fSensitive
    else:
        pBoneData.BoneScale[m_nSelectBoneIndex].fLength -= m_fSensitive

    sprintf(buf, "%.2f", pBoneData.BoneScale[m_nSelectBoneIndex].fLength)
    m_edBoneLength.SetWindowText(buf)

def OnChangeBoneWidth(self, bPlus) -> None:
    buf = [0,]
    pBoneData = m_pProperty.GetBoneScaleData()

    if bPlus:
        pBoneData.BoneScale[m_nSelectBoneIndex].fWidth += m_fSensitive
    else:
        pBoneData.BoneScale[m_nSelectBoneIndex].fWidth -= m_fSensitive

    sprintf(buf, "%.2f", pBoneData.BoneScale[m_nSelectBoneIndex].fWidth)
    m_edBoneWidth.SetWindowText(buf)

def OnChangeBoneMove(self, bPlus) -> None:
    buf = [0,]
    pBoneData = m_pProperty.GetBoneScaleData()

    vPos = pBoneData.vPosOffset

    if bPlus:
        vPos.y += m_fSensitive

    else:
        vPos.y -= m_fSensitive

    m_pCharacter.SetPosOffset(vPos)

    sprintf(buf, "%.2f", vPos.y)
    m_edBoneMove.SetWindowText(buf)

def OnChangeSensitive(self, bPlus) -> None:
    buf = [0,]
    if bPlus:
        m_fSensitive += 0.01
    else:
        m_fSensitive -= 0.01
    sprintf(buf, "%.2f", m_fSensitive)
    m_edBoneSensitive.SetWindowText(buf)

def OnChangeBaseScale(self, bPlus) -> None:
    if not m_pCharacter:
        return

    buf = [0,]
    fBaseScale = m_pCharacter.GetBaseScale()
    if bPlus:
        fBaseScale += m_fSensitive
    else:
        fBaseScale -= m_fSensitive
    #m_pCharacter->SetBaseScale(fBaseScale);
    sprintf(buf, "%.2f", fBaseScale)
    m_edBoneBaseScale.SetWindowText(buf)

def OnDeltaposSpin1(self, pNMHDR, pResult) -> None:
    pNMUpDown = LPNMUPDOWN(pNMHDR)
    if pNMUpDown.iDelta < 0:
        OnChangeBoneLength(True)
    else:
        OnChangeBoneLength(False)
    *pResult = 0


def OnDeltaposSpin2(self, pNMHDR, pResult) -> None:
    pNMUpDown = LPNMUPDOWN(pNMHDR)
    if pNMUpDown.iDelta < 0:
        OnChangeBoneWidth(True)
    else:
        OnChangeBoneWidth(False)
    *pResult = 0

def OnDeltaposSpin3(self, pNMHDR, pResult) -> None:
    pNMUpDown = LPNMUPDOWN(pNMHDR)
    if pNMUpDown.iDelta < 0:
        OnChangeBoneMove(True)
    else:
        OnChangeBoneMove(False)

    *pResult = 0

def OnDeltaposSpin4(self, pNMHDR, pResult) -> None:
    pNMUpDown = LPNMUPDOWN(pNMHDR)
    if pNMUpDown.iDelta < 0:
        OnChangeSensitive(True)
    else:
        OnChangeSensitive(False)

    *pResult = 0


def OnDeltaposSpin5(self, pNMHDR, pResult) -> None:
    pNMUpDown = LPNMUPDOWN(pNMHDR)
    if pNMUpDown.iDelta < 0:
        OnChangeBaseScale(True)
    else:
        OnChangeBaseScale(False)

    *pResult = 0

def OnEnChangeEdBoneLength2(self) -> None:
    if not m_pCharacter:
        return

    strValue: "CString" = None
    m_edBoneBaseScale.GetWindowText(strValue)

    fBaseScale = atof(strValue)
    m_pCharacter.SetBaseScale(fBaseScale)

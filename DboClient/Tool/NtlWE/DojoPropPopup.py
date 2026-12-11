# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/DojoPropPopup.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/DojoPropPopup.cpp` (325 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# DojoPropPopup.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from DojoPropPopup import *  # noqa: F403 (it is fine)

# CDojoPropPopup 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CDojoPropPopup::IDD, pParent)
        def m_strDojoID(_T) -> ",":
            def m_strFadeInTime(_T) -> ",":
                def m_strFadeOutTime(_T) -> ",":
                    def m_strNameObject(_T) -> ",":
                        def m_strNameEffectUp(_T) -> ",":
                            def m_strNameEffectDown(_T) -> ",":
                                pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_CHECK_FADE_USE, m_btnFadeInUse)
    DDX_Control(pDX, IDC_CHECK_FADE_USE2, m_btnFadeOutUse)
    DDX_Control(pDX, IDC_COMBO_LEVEL, m_cbDojoLevel)
    DDX_Text(pDX, IDC_EDIT_DOJO_ID, m_strDojoID)
    DDX_Text(pDX, IDC_EDIT_FADE_TIME, m_strFadeInTime)
    DDX_Text(pDX, IDC_EDIT_FADE_TIME2, m_strFadeOutTime)
    DDX_Text(pDX, IDC_EDIT_NAME_OBJECT, m_strNameObject)
    DDX_Text(pDX, IDC_EDIT_NAME_EFFECT_UP, m_strNameEffectUp)
    DDX_Text(pDX, IDC_EDIT_NAME_EFFECT_DOWN, m_strNameEffectDown)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedOk):
        def ON_BN_CLICKED(arg0, OnBnClickedCancel):
            def ON_BN_CLICKED(arg0, OnBnClickedButtonLoadObject):
                # 	ON_BN_CLICKED(IDC_BUTTON_LOAD_EFFECT_UP, &CDojoPropPopup::OnBnClickedButtonLoadEffectUp)
                # 	ON_BN_CLICKED(IDC_BUTTON_LOAD_EFFECT_DOWN, &CDojoPropPopup::OnBnClickedButtonLoadEffectDown)
                def ON_BN_CLICKED(arg0, OnBnClickedButtonReset):
                    # 	ON_BN_CLICKED(IDC_BUTTON_DEL_EFFECT_UP, &CDojoPropPopup::OnBnClickedButtonDelEffectUp)
                    # 	ON_BN_CLICKED(IDC_BUTTON_DEL_EFFECT_DOWN, &CDojoPropPopup::OnBnClickedButtonDelEffectDown)
                    def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeComboLevel):
                        def ON_CBN_EDITCHANGE(arg0, OnCbnEditchangeComboLevel):
                            def ON_BN_CLICKED(arg0, OnBnClickedCheckFadeUse):
                                def ON_BN_CLICKED(arg0, OnBnClickedCheckFadeUse2):
                                    def END_MESSAGE_MAP():


                                        # CDojoPropPopup 메시지 처리기입니다.
                                        def OnInitDialog(self) -> "BOOL":
                                            CDialog.OnInitDialog()

                                            pPLDojo = dGETHDL().GetCurDojo()

                                            if pPLDojo:
                                                GetDojoProp(pPLDojo)
                                            else:
                                                OnBnClickedCancel()

                                            UpdateData(False)

                                            return True

def PreTranslateMessage(self, pMsg) -> "BOOL":
    if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
        UpdateData(True)
        if m_cbDojoLevel.GetCurSel() == -1:
            AfxMessageBox("Invalid Level.")
            SetDojoLevel(0)
        elif pMsg.hwnd == GetDlgItem(IDC_EDIT_NAME_OBJECT).GetSafeHwnd():
            m_astrNameObject[m_cbDojoLevel.GetCurSel()] = m_strNameObject
        elif pMsg.hwnd == GetDlgItem(IDC_EDIT_NAME_EFFECT_UP).GetSafeHwnd():
            m_astrNameEffectUp[m_cbDojoLevel.GetCurSel()] = m_strNameEffectUp
        elif pMsg.hwnd == GetDlgItem(IDC_EDIT_NAME_EFFECT_DOWN).GetSafeHwnd():
            m_astrNameEffectDown[m_cbDojoLevel.GetCurSel()] = m_strNameEffectDown
        UpdateData(False)
    if pMsg.message == WM_KEYDOWN:
        match pMsg.wParam:
            case VK_ESCAPE:
                return True
                break
            case VK_RETURN:
                return True
                break
            case _:
                break

    return CDialog.PreTranslateMessage(pMsg)

def OnBnClickedOk(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    pPLDojo = dGETHDL().GetCurDojo()

    if pPLDojo:
        SetDojoProp(pPLDojo)
        pPLDojo.RefreshResource()

    OnOK()

def OnBnClickedCancel(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    OnCancel()

def OnBnClickedButtonLoadObject(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    acPathBK = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, acPathBK)

    CFileDialog fileDlg(True, "Object Load", "*.*", OFN_HIDEREADONLY, "Data Files (*.*)|*.*||")

    fileDlg.m_ofn.lpstrInitialDir = ".\\"

    if fileDlg.DoModal() == IDOK:
        m_strNameObject = m_astrNameObject[m_cbDojoLevel.GetCurSel()] = fileDlg.GetFileTitle()
    UpdateData(False)

    .SetCurrentDirectory(acPathBK)

def OnBnClickedButtonLoadEffectUp(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    acPathBK = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, acPathBK)

    CFileDialog fileDlg(True, "Object Load", "*.*", OFN_HIDEREADONLY, "Data Files (*.*)|*.*||")

    fileDlg.m_ofn.lpstrInitialDir = ".\\"

    if fileDlg.DoModal() == IDOK:
        m_strNameEffectUp = m_astrNameEffectUp[m_cbDojoLevel.GetCurSel()] = fileDlg.GetFileTitle()
    UpdateData(False)

    .SetCurrentDirectory(acPathBK)

def OnBnClickedButtonLoadEffectDown(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    acPathBK = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, acPathBK)

    CFileDialog fileDlg(True, "Object Load", "*.*", OFN_HIDEREADONLY, "Data Files (*.*)|*.*||")

    fileDlg.m_ofn.lpstrInitialDir = ".\\"

    if fileDlg.DoModal() == IDOK:
        m_strNameEffectDown = m_astrNameEffectDown[m_cbDojoLevel.GetCurSel()] = fileDlg.GetFileTitle()
    UpdateData(False)

    .SetCurrentDirectory(acPathBK)

def OnBnClickedButtonReset(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    pPLDojo = dGETHDL().GetCurDojo()

    if pPLDojo:
        GetDojoProp(pPLDojo)

def OnBnClickedButtonDelEffectUp(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    m_strNameEffectUp = m_astrNameEffectUp[m_cbDojoLevel.GetCurSel()] = ""

def OnBnClickedButtonDelEffectDown(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    m_strNameEffectDown = m_astrNameEffectDown[m_cbDojoLevel.GetCurSel()] = ""

def GetDojoProp(self, pPLDojo) -> None:
    m_strDojoID.Format("%d", pPLDojo.GetDojoID())

    m_strFadeInTime.Format("%.2f", pPLDojo.GetFadeInTime())
    m_btnFadeInUse.SetCheck((pPLDojo.GetFadeInTime() > 0.0))
    GetDlgItem(IDC_EDIT_FADE_TIME).EnableWindow(m_btnFadeInUse.GetCheck())

    m_strFadeOutTime.Format("%.2f", pPLDojo.GetFadeOutTime())
    m_btnFadeOutUse.SetCheck((pPLDojo.GetFadeOutTime() > 0.0))
    GetDlgItem(IDC_EDIT_FADE_TIME2).EnableWindow(m_btnFadeOutUse.GetCheck())

    for i in range(0, dPL_DOJO_MAX_LEVEL):
        m_astrNameObject[i] = pPLDojo.GetResObjectName(i)
        m_astrNameEffectUp[i] = pPLDojo.GetResEffectNameUp(i)
        m_astrNameEffectDown[i] = pPLDojo.GetResEffectNameDown(i)

    m_cbDojoLevel.SetCurSel(0)

    m_strNameObject = m_astrNameObject[0]
    m_strNameEffectUp = m_astrNameEffectUp[0]
    m_strNameEffectDown = m_astrNameEffectDown[0]

    UpdateData(False)

def SetDojoProp(self, pPLDojo) -> None:
    UpdateData(True)

    pPLDojo.SetDojoID(.atoi(m_strDojoID.GetBuffer()))

    if m_btnFadeInUse.GetCheck():
        pPLDojo.SetFadeInTime(RwReal(.atof(m_strFadeInTime.GetBuffer())))
    else:
        pPLDojo.SetFadeInTime(0.0)

    if m_btnFadeOutUse.GetCheck():
        pPLDojo.SetFadeOutTime(RwReal(.atof(m_strFadeOutTime.GetBuffer())))
    else:
        pPLDojo.SetFadeOutTime(0.0)

    for i in range(0, dPL_DOJO_MAX_LEVEL):
        pPLDojo.SetResObjectName(i, m_astrNameObject[i].GetBuffer())
        pPLDojo.SetResEffectNameUp(i, m_astrNameEffectUp[i].GetBuffer())
        pPLDojo.SetResEffectNameDown(i, m_astrNameEffectDown[i].GetBuffer())
def OnCbnSelchangeComboLevel(self) -> None:
    SetDojoLevel(m_cbDojoLevel.GetCurSel())

def OnCbnEditchangeComboLevel(self) -> None:
    SetDojoLevel(0)

def SetDojoLevel(self, iLevel) -> None:
    m_strNameObject = m_astrNameObject[iLevel]
    m_strNameEffectUp = m_astrNameEffectUp[iLevel]
    m_strNameEffectDown = m_astrNameEffectDown[iLevel]

    UpdateData(False)
def OnBnClickedCheckFadeUse(self) -> None:
    m_strFadeInTime = "0.0f"

    GetDlgItem(IDC_EDIT_FADE_TIME).EnableWindow(False)

    UpdateData(False)

def OnBnClickedCheckFadeUse2(self) -> None:
    m_strFadeOutTime = "0.0f"

    GetDlgItem(IDC_EDIT_FADE_TIME2).EnableWindow(False)

    UpdateData(False)

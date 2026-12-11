# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/GamePropVisibleDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/GamePropVisibleDlg.cpp` (279 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# GamePropVisibleDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from GamePropVisibleDlg import *  # noqa: F403 (it is fine)


# CGamePropVisibleDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CGamePropVisibleDlg::IDD, pParent)
        ,m_uiFlags(0x00000000)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedOk):
        def ON_BN_CLICKED(arg0, OnBnClickedCancel):
            def ON_BN_CLICKED(arg0, OnBnClickedCheckProp1):
                def ON_BN_CLICKED(arg0, OnBnClickedCheckProp2):
                    def ON_BN_CLICKED(arg0, OnBnClickedCheckProp3):
                        def ON_BN_CLICKED(arg0, OnBnClickedCheckProp4):
                            def ON_BN_CLICKED(arg0, OnBnClickedCheckProp5):
                                def ON_BN_CLICKED(arg0, OnBnClickedCheckProp6):
                                    def ON_BN_CLICKED(arg0, OnBnClickedCheckProp7):
                                        def ON_BN_CLICKED(arg0, OnBnClickedCheckProp8):
                                            def ON_BN_CLICKED(arg0, OnBnClickedCheckProp9):
                                                def ON_BN_CLICKED(arg0, OnBnClickedCheckProp10):
                                                    def ON_BN_CLICKED(arg0, OnBnClickedCheckProp11):
                                                        def ON_BN_CLICKED(arg0, OnBnClickedCheckProp12):
                                                            def ON_BN_CLICKED(arg0, OnBnClickedCheckProp13):
                                                                def ON_BN_CLICKED(arg0, OnBnClickedCheckProp14):
                                                                    def ON_BN_CLICKED(arg0, OnBnClickedCheckProp15):
                                                                        def ON_BN_CLICKED(arg0, OnBnClickedCheckProp16):
                                                                            def END_MESSAGE_MAP():


                                                                                # CGamePropVisibleDlg 메시지 처리기입니다.

                                                                                def WindowProc(self, message, wParam, lParam) -> "LRESULT":
                                                                                    match message:
                                                                                        case WM_CLOSE:
                                                                                            SetFlags(0x00000000)
                                                                                            UpdateUI()
                                                                                            break

                                                                                        case WM_SHOWWINDOW:
                                                                                            SetFlags(0x00000000)
                                                                                            UpdateUI()
                                                                                            break

                                                                                    return CDialog.WindowProc(message, wParam, lParam)

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    pWorldPropToolData = &CNtlWEApplication.GetInstance().m_WorldPropToolData

    ((GetDlgItem(IDC_CHECK_PROP1))).SetWindowText(pWorldPropToolData.GetPropName(0))
    ((GetDlgItem(IDC_CHECK_PROP2))).SetWindowText(pWorldPropToolData.GetPropName(1))
    ((GetDlgItem(IDC_CHECK_PROP3))).SetWindowText(pWorldPropToolData.GetPropName(2))
    ((GetDlgItem(IDC_CHECK_PROP4))).SetWindowText(pWorldPropToolData.GetPropName(3))
    ((GetDlgItem(IDC_CHECK_PROP5))).SetWindowText(pWorldPropToolData.GetPropName(4))
    ((GetDlgItem(IDC_CHECK_PROP6))).SetWindowText(pWorldPropToolData.GetPropName(5))
    ((GetDlgItem(IDC_CHECK_PROP7))).SetWindowText(pWorldPropToolData.GetPropName(6))
    ((GetDlgItem(IDC_CHECK_PROP8))).SetWindowText(pWorldPropToolData.GetPropName(7))
    ((GetDlgItem(IDC_CHECK_PROP9))).SetWindowText(pWorldPropToolData.GetPropName(8))
    ((GetDlgItem(IDC_CHECK_PROP10))).SetWindowText(pWorldPropToolData.GetPropName(9))
    ((GetDlgItem(IDC_CHECK_PROP11))).SetWindowText(pWorldPropToolData.GetPropName(10))
    ((GetDlgItem(IDC_CHECK_PROP12))).SetWindowText(pWorldPropToolData.GetPropName(11))
    ((GetDlgItem(IDC_CHECK_PROP13))).SetWindowText(pWorldPropToolData.GetPropName(12))
    ((GetDlgItem(IDC_CHECK_PROP14))).SetWindowText(pWorldPropToolData.GetPropName(13))
    ((GetDlgItem(IDC_CHECK_PROP15))).SetWindowText(pWorldPropToolData.GetPropName(14))
    ((GetDlgItem(IDC_CHECK_PROP16))).SetWindowText(pWorldPropToolData.GetPropName(15))

    UpdateData(False)

    return True

def OnBnClickedOk(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    OnOK()

def OnBnClickedCancel(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    OnCancel()

def OnBnClickedCheckProp1(self) -> None:
    UpdateFlags()

def OnBnClickedCheckProp2(self) -> None:
    UpdateFlags()

def OnBnClickedCheckProp3(self) -> None:
    UpdateFlags()

def OnBnClickedCheckProp4(self) -> None:
    UpdateFlags()

def OnBnClickedCheckProp5(self) -> None:
    UpdateFlags()

def OnBnClickedCheckProp6(self) -> None:
    UpdateFlags()

def OnBnClickedCheckProp7(self) -> None:
    UpdateFlags()

def OnBnClickedCheckProp8(self) -> None:
    UpdateFlags()

def OnBnClickedCheckProp9(self) -> None:
    UpdateFlags()

def OnBnClickedCheckProp10(self) -> None:
    UpdateFlags()

def OnBnClickedCheckProp11(self) -> None:
    UpdateFlags()

def OnBnClickedCheckProp12(self) -> None:
    UpdateFlags()

def OnBnClickedCheckProp13(self) -> None:
    UpdateFlags()

def OnBnClickedCheckProp14(self) -> None:
    UpdateFlags()

def OnBnClickedCheckProp15(self) -> None:
    UpdateFlags()

def OnBnClickedCheckProp16(self) -> None:
    UpdateFlags()

def UpdateFlags(self) -> None:
    UpdateData(True)

    m_uiFlags = 0x00000000
    m_uiFlags |= (((GetDlgItem(IDC_CHECK_PROP1))).GetCheck() ? 0x00000001 : 0x00000000)
    m_uiFlags |= (((GetDlgItem(IDC_CHECK_PROP2))).GetCheck() ? 0x00000002 : 0x00000000)
    m_uiFlags |= (((GetDlgItem(IDC_CHECK_PROP3))).GetCheck() ? 0x00000004 : 0x00000000)
    m_uiFlags |= (((GetDlgItem(IDC_CHECK_PROP4))).GetCheck() ? 0x00000008 : 0x00000000)
    m_uiFlags |= (((GetDlgItem(IDC_CHECK_PROP5))).GetCheck() ? 0x00000010 : 0x00000000)
    m_uiFlags |= (((GetDlgItem(IDC_CHECK_PROP6))).GetCheck() ? 0x00000020 : 0x00000000)
    m_uiFlags |= (((GetDlgItem(IDC_CHECK_PROP7))).GetCheck() ? 0x00000040 : 0x00000000)
    m_uiFlags |= (((GetDlgItem(IDC_CHECK_PROP8))).GetCheck() ? 0x00000080 : 0x00000000)
    m_uiFlags |= (((GetDlgItem(IDC_CHECK_PROP9))).GetCheck() ? 0x00000100 : 0x00000000)
    m_uiFlags |= (((GetDlgItem(IDC_CHECK_PROP10))).GetCheck() ? 0x00000200 : 0x00000000)
    m_uiFlags |= (((GetDlgItem(IDC_CHECK_PROP11))).GetCheck() ? 0x00000400 : 0x00000000)
    m_uiFlags |= (((GetDlgItem(IDC_CHECK_PROP12))).GetCheck() ? 0x00000800 : 0x00000000)
    m_uiFlags |= (((GetDlgItem(IDC_CHECK_PROP13))).GetCheck() ? 0x00001000 : 0x00000000)
    m_uiFlags |= (((GetDlgItem(IDC_CHECK_PROP14))).GetCheck() ? 0x00002000 : 0x00000000)
    m_uiFlags |= (((GetDlgItem(IDC_CHECK_PROP15))).GetCheck() ? 0x00004000 : 0x00000000)
    m_uiFlags |= (((GetDlgItem(IDC_CHECK_PROP16))).GetCheck() ? 0x00008000 : 0x00000000)

def UpdateUI(self) -> None:
    ((GetDlgItem(IDC_CHECK_PROP1))).SetCheck(m_uiFlags & 0x00000001)
    ((GetDlgItem(IDC_CHECK_PROP2))).SetCheck(m_uiFlags & 0x00000002)
    ((GetDlgItem(IDC_CHECK_PROP3))).SetCheck(m_uiFlags & 0x00000004)
    ((GetDlgItem(IDC_CHECK_PROP4))).SetCheck(m_uiFlags & 0x00000008)
    ((GetDlgItem(IDC_CHECK_PROP5))).SetCheck(m_uiFlags & 0x00000010)
    ((GetDlgItem(IDC_CHECK_PROP6))).SetCheck(m_uiFlags & 0x00000020)
    ((GetDlgItem(IDC_CHECK_PROP7))).SetCheck(m_uiFlags & 0x00000040)
    ((GetDlgItem(IDC_CHECK_PROP8))).SetCheck(m_uiFlags & 0x00000080)
    ((GetDlgItem(IDC_CHECK_PROP9))).SetCheck(m_uiFlags & 0x00000100)
    ((GetDlgItem(IDC_CHECK_PROP10))).SetCheck(m_uiFlags & 0x00000200)
    ((GetDlgItem(IDC_CHECK_PROP11))).SetCheck(m_uiFlags & 0x00000400)
    ((GetDlgItem(IDC_CHECK_PROP12))).SetCheck(m_uiFlags & 0x00000800)
    ((GetDlgItem(IDC_CHECK_PROP13))).SetCheck(m_uiFlags & 0x00001000)
    ((GetDlgItem(IDC_CHECK_PROP14))).SetCheck(m_uiFlags & 0x00002000)
    ((GetDlgItem(IDC_CHECK_PROP15))).SetCheck(m_uiFlags & 0x00004000)
    ((GetDlgItem(IDC_CHECK_PROP16))).SetCheck(m_uiFlags & 0x00008000)

    UpdateData(False)

def GetGamePropColor(self, uiFlags, pRGBA) -> "RwBool":
    if uiFlags == 0x00000000:
        return False

    uiCnt = -1
    for i in range(0, 16):
        if (0x00000001 << i) & uiFlags:
            if uiCnt == -1:
                uiCnt = i
            else:
                uiCnt = -1
                break

    pWorldPropToolData = &CNtlWEApplication.GetInstance().m_WorldPropToolData
    if uiCnt == -1:
        *pRGBA = *pWorldPropToolData.GetPropColorIntersection()
    else:
        *pRGBA = *pWorldPropToolData.GetPropColor(uiCnt)



    return True

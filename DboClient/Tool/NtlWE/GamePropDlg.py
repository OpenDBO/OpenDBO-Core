# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/GamePropDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/GamePropDlg.cpp` (181 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# GamePropDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from NtlWEDoc import *  # noqa: F403 (it is fine)
from GamePropDlg import *  # noqa: F403 (it is fine)
from WorldViewDlg import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager4RWWorld import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlWorldPropUtil import *  # noqa: F403 (it is fine)

# CGamePropDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CGamePropDlg::IDD, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_CHECK_PROP1, m_btnCheckProp1)
    DDX_Control(pDX, IDC_CHECK_PROP2, m_btnCheckProp2)
    DDX_Control(pDX, IDC_CHECK_PROP3, m_btnCheckProp3)
    DDX_Control(pDX, IDC_CHECK_PROP4, m_btnCheckProp4)
    DDX_Control(pDX, IDC_CHECK_PROP5, m_btnCheckProp5)
    DDX_Control(pDX, IDC_CHECK_PROP6, m_btnCheckProp6)
    DDX_Control(pDX, IDC_CHECK_PROP7, m_btnCheckProp7)
    DDX_Control(pDX, IDC_CHECK_PROP8, m_btnCheckProp8)
    DDX_Control(pDX, IDC_CHECK_PROP9, m_btnCheckProp9)
    DDX_Control(pDX, IDC_CHECK_PROP10, m_btnCheckProp10)
    DDX_Control(pDX, IDC_CHECK_PROP11, m_btnCheckProp11)
    DDX_Control(pDX, IDC_CHECK_PROP12, m_btnCheckProp12)
    DDX_Control(pDX, IDC_CHECK_PROP13, m_btnCheckProp13)
    DDX_Control(pDX, IDC_CHECK_PROP14, m_btnCheckProp14)
    DDX_Control(pDX, IDC_CHECK_PROP15, m_btnCheckProp15)
    DDX_Control(pDX, IDC_CHECK_PROP16, m_btnCheckProp16)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedCancel):
        def ON_BN_CLICKED(arg0, OnBnClickedOk):
            def END_MESSAGE_MAP():


                # CGamePropDlg 메시지 처리기입니다.

                def PreTranslateMessage(self, pMsg) -> "BOOL":
                    # prevent keys; escape, return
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

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    NtlBlockProp: "sNTL_BLOCK_PROP" = None
    pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()

    RwInt32 iXNum, iYNum
    dGETFRM().m_pWorldViewDlg.GetSelectBlockNum(iXNum, iYNum)
    if dGETFRM().m_pWorldViewDlg.GetBlockMode() == EBLOCK_MODE_BLOCK and iXNum == 1 and iYNum == 1:
        if not pFieldMgr.GetABlockProp(dGETFRM().m_pWorldViewDlg.GetSelectBlockMidPos(), NtlBlockProp):
            NTL_TRACE(False, "CGamePropDlg::OnInitDialog, can't get a block property.")

        SetPropertyData(NtlBlockProp._GameProp)
    else:
        SetPropertyData(0x00000000)

    pWorldPropToolData = &CNtlWEApplication.GetInstance().m_WorldPropToolData

    m_btnCheckProp1.SetWindowText(pWorldPropToolData.GetPropName(0))
    m_btnCheckProp2.SetWindowText(pWorldPropToolData.GetPropName(1))
    m_btnCheckProp3.SetWindowText(pWorldPropToolData.GetPropName(2))
    m_btnCheckProp4.SetWindowText(pWorldPropToolData.GetPropName(3))
    m_btnCheckProp5.SetWindowText(pWorldPropToolData.GetPropName(4))
    m_btnCheckProp6.SetWindowText(pWorldPropToolData.GetPropName(5))
    m_btnCheckProp7.SetWindowText(pWorldPropToolData.GetPropName(6))
    m_btnCheckProp8.SetWindowText(pWorldPropToolData.GetPropName(7))
    m_btnCheckProp9.SetWindowText(pWorldPropToolData.GetPropName(8))
    m_btnCheckProp10.SetWindowText(pWorldPropToolData.GetPropName(9))
    m_btnCheckProp11.SetWindowText(pWorldPropToolData.GetPropName(10))
    m_btnCheckProp12.SetWindowText(pWorldPropToolData.GetPropName(11))
    m_btnCheckProp13.SetWindowText(pWorldPropToolData.GetPropName(12))
    m_btnCheckProp14.SetWindowText(pWorldPropToolData.GetPropName(13))
    m_btnCheckProp15.SetWindowText(pWorldPropToolData.GetPropName(14))
    m_btnCheckProp16.SetWindowText(pWorldPropToolData.GetPropName(15))

    UpdateData(False)

    return True

def SetPropertyData(self, uiProperty) -> None:
    UpdateData(True)

    m_btnCheckProp1.SetCheck(uiProperty & 0x00000001)
    m_btnCheckProp2.SetCheck(uiProperty & 0x00000002)
    m_btnCheckProp3.SetCheck(uiProperty & 0x00000004)
    m_btnCheckProp4.SetCheck(uiProperty & 0x00000008)
    m_btnCheckProp5.SetCheck(uiProperty & 0x00000010)
    m_btnCheckProp6.SetCheck(uiProperty & 0x00000020)
    m_btnCheckProp7.SetCheck(uiProperty & 0x00000040)
    m_btnCheckProp8.SetCheck(uiProperty & 0x00000080)
    m_btnCheckProp9.SetCheck(uiProperty & 0x00000100)
    m_btnCheckProp10.SetCheck(uiProperty & 0x00000200)
    m_btnCheckProp11.SetCheck(uiProperty & 0x00000400)
    m_btnCheckProp12.SetCheck(uiProperty & 0x00000800)
    m_btnCheckProp13.SetCheck(uiProperty & 0x00001000)
    m_btnCheckProp14.SetCheck(uiProperty & 0x00002000)
    m_btnCheckProp15.SetCheck(uiProperty & 0x00004000)
    m_btnCheckProp16.SetCheck(uiProperty & 0x00008000)

    UpdateData(False)
def OnBnClickedCancel(self) -> None:
    OnCancel()

def OnBnClickedOk(self) -> None:
    uiProperty = 0x00000000
    uiProperty |= (m_btnCheckProp1.GetCheck() ? 0x00000001 : 0x00000000)
    uiProperty |= (m_btnCheckProp2.GetCheck() ? 0x00000002 : 0x00000000)
    uiProperty |= (m_btnCheckProp3.GetCheck() ? 0x00000004 : 0x00000000)
    uiProperty |= (m_btnCheckProp4.GetCheck() ? 0x00000008 : 0x00000000)
    uiProperty |= (m_btnCheckProp5.GetCheck() ? 0x00000010 : 0x00000000)
    uiProperty |= (m_btnCheckProp6.GetCheck() ? 0x00000020 : 0x00000000)
    uiProperty |= (m_btnCheckProp7.GetCheck() ? 0x00000040 : 0x00000000)
    uiProperty |= (m_btnCheckProp8.GetCheck() ? 0x00000080 : 0x00000000)
    uiProperty |= (m_btnCheckProp9.GetCheck() ? 0x00000100 : 0x00000000)
    uiProperty |= (m_btnCheckProp10.GetCheck() ? 0x00000200 : 0x00000000)
    uiProperty |= (m_btnCheckProp11.GetCheck() ? 0x00000400 : 0x00000000)
    uiProperty |= (m_btnCheckProp12.GetCheck() ? 0x00000800 : 0x00000000)
    uiProperty |= (m_btnCheckProp13.GetCheck() ? 0x00001000 : 0x00000000)
    uiProperty |= (m_btnCheckProp14.GetCheck() ? 0x00002000 : 0x00000000)
    uiProperty |= (m_btnCheckProp15.GetCheck() ? 0x00004000 : 0x00000000)
    uiProperty |= (m_btnCheckProp16.GetCheck() ? 0x00008000 : 0x00000000)

    CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlBlockProp._GameProp = uiProperty
    OnOK()

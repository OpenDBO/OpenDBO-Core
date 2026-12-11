# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteSpawnMacro.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteSpawnMacro.cpp` (181 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PaletteSpawnMacro.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from PaletteSpawnMacro import *  # noqa: F403 (it is fine)
from SpawnManager import *  # noqa: F403 (it is fine)
from SpawnMacro import *  # noqa: F403 (it is fine)


# CPaletteSpawnMacro 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPaletteSpawnMacro::IDD, pParent)
        def m_CoolTime(_T) -> ",":
            def m_WanderRange(_T) -> ",":
                def m_MoveRange(_T) -> ",":
                    def m_DelayTime(_T) -> ",":
                        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_COOLTIME, m_CoolTime)
    DDX_Control(pDX, IDC_MOVETYPE, m_MoveType)
    DDX_Text(pDX, IDC_WANDER_RANGE, m_WanderRange)
    DDX_Text(pDX, IDC_MOVE_RANGE, m_MoveRange)
    DDX_Text(pDX, IDC_DELAY_TIME, m_DelayTime)
    DDX_Control(pDX, IDC_SPAWN_MACRO, m_SpawnMacro)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedCreate):
        def ON_BN_CLICKED(arg0, OnBnClickedDelete):
            def ON_LBN_SELCHANGE(arg0, OnLbnSelchangeSpawnMacro):
                def END_MESSAGE_MAP():


                    # CPaletteSpawnMacro 메시지 처리기입니다.

                    def OnBnClickedCreate(self) -> None:
                        UpdateData(True)

                        Macro: "CSpawnMacro" = None
                        Macro.SetProp( RwInt32(atoi(m_CoolTime.GetBuffer(0))), RwInt32(m_MoveType.GetCurSel()), RwReal(atof(m_WanderRange.GetBuffer(0))), RwReal(atof(m_MoveRange.GetBuffer(0))), RwReal(atof(m_DelayTime.GetBuffer(0))))

                        GetSpawnInstance().InsertMacro(Macro)
                        RefreshSMIListCtrl()

def OnBnClickedDelete(self) -> None:
    if not m_SpawnMacro.GetCurSel():
        AfxMessageBox("Default Spawn Macro Indicator can't be deleted.", MB_OK)
        return

    GetSpawnInstance().DeleteMacro(m_SpawnMacro.GetCurSel())
    RefreshSMIListCtrl()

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

def RefreshSMIListCtrl(self) -> "VOID":
    m_SpawnMacro.ResetContent()

    The = GetSpawnInstance().SMI_BEGIN()
    while The != GetSpawnInstance().SMI_END():
        Idx = (*The).m_MacroIdx
        IdxStr: "CString" = None

        IdxStr.Format("SPAWN MACRO INDICATOR NUM %d", Idx)
        m_SpawnMacro.AddString(IdxStr)

        The += 1

    #
    # RwInt32 CurCnt = GetSpawnInstance()->SMI_SIZE() - 1;
    # while(CurCnt >= 0)
    # {
    # RwInt32 Idx	= GetSpawnInstance()->SMI_ELEMENT(CurCnt).m_MacroIdx;
    # CString IdxStr;
    #
    # IdxStr.Format("SPAWN MACRO INDICATOR NUM %d", Idx);
    # m_SpawnMacro.AddString(IdxStr);
    #
    # --CurCnt;
    # }

    m_SpawnMacro.SetCurSel(GetSpawnInstance().GetCurMacroIdx())

    SM = GetSpawnInstance().GetCurSpawnMacro()
    m_CoolTime.Format("%d", SM.m_CoolTime)
    m_MoveType.SetCurSel(SM.m_MoveType)
    m_WanderRange.Format("%.2f", SM.m_WanderRange)
    m_MoveRange.Format("%.2f", SM.m_MoveRange)
    m_DelayTime.Format("%.2f", SM.m_DelayTime)

    UpdateData(False)

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    m_MoveType.SetCurSel(0)

    RefreshSMIListCtrl()

    UpdateData(False)

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def WindowProc(self, message, wParam, lParam) -> "LRESULT":
    match message:
        case WM_SHOWWINDOW:
            SetWindowPos(CWnd.wndTopMost, 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE)

            break
        case WM_CLOSE:
            break

    return CDialog.WindowProc(message, wParam, lParam)

def OnLbnSelchangeSpawnMacro(self) -> None:
    GetSpawnInstance().GetCurMacroIdx() = m_SpawnMacro.GetCurSel()
    RefreshSMIListCtrl()

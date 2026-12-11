# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteSpawnMacroModify.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteSpawnMacroModify.cpp` (112 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PaletteSpawnMacroModify.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from PaletteSpawnMacroModify import *  # noqa: F403 (it is fine)
from SpawnMacro import *  # noqa: F403 (it is fine)
from SpawnManager import *  # noqa: F403 (it is fine)


# CPaletteSpawnMacroModify 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPaletteSpawnMacroModify::IDD, pParent)
        def m_StrCoolTime(_T) -> ",":
            def m_StrWanderRange(_T) -> ",":
                def m_StrMoveRange(_T) -> ",":
                    def m_StrDelayTime(_T) -> ",":
                        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_COOLTIME, m_StrCoolTime)
    DDX_Text(pDX, IDC_WANDER_RANGE, m_StrWanderRange)
    DDX_Text(pDX, IDC_MOVE_RANGE, m_StrMoveRange)
    DDX_Text(pDX, IDC_DELAY_TIME, m_StrDelayTime)
    DDX_Control(pDX, IDC_MOVETYPE, m_MoveTypeCombo)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedOk):
        def ON_BN_CLICKED(arg0, OnBnClickedCancel):
            def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeMovetype):
                def END_MESSAGE_MAP():


                    # CPaletteSpawnMacroModify 메시지 처리기입니다.

                    def OnInitDialog(self) -> "BOOL":
                        CDialog.OnInitDialog()

                        SetWindowPos(CWnd.wndTopMost, 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE)

                        m_MoveTypeCombo.SetCurSel(0)

                        UpdateData(False)

                        return True  # return TRUE unless you set the focus to a control
                        # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def PreTranslateMessage(self, pMsg) -> "BOOL":
    match pMsg.wParam:
        case VK_ESCAPE:
            return True
        case VK_RETURN:
            return True
        case _:
            break

    return CDialog.PreTranslateMessage(pMsg)

def OnBnClickedOk(self) -> None:
    UpdateData(True)

    # 현재의 속성을 선택되어 있는 모든 스폰오브젝트 매크로에 적용한다.
    CurSpawnMacro: "CSpawnMacro" = None
    CurSpawnMacro.m_CoolTime = atoi(m_StrCoolTime.GetBuffer(0))
    CurSpawnMacro.m_MoveType = m_MoveTypeCombo.GetCurSel()
    CurSpawnMacro.m_WanderRange = RwReal(atof(m_StrWanderRange.GetBuffer(0)))
    CurSpawnMacro.m_MoveRange = RwReal(atof(m_StrMoveRange.GetBuffer(0)))
    CurSpawnMacro.m_DelayTime = RwReal(atof(m_StrDelayTime.GetBuffer(0)))

    if not GetSpawnInstance().SetSpawnMacroToCurSpawns(CurSpawnMacro):
        AfxMessageBox("plz select spawns first")

    OnOK()

def OnBnClickedCancel(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    OnCancel()

def OnCbnSelchangeMovetype(self) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.

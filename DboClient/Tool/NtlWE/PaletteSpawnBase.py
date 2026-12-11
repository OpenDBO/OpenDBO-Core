# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteSpawnBase.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteSpawnBase.cpp` (107 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PaletteSpawnBase.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from PaletteSpawnBase import *  # noqa: F403 (it is fine)


# CPaletteSpawnBase 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPaletteSpawnBase::IDD, pParent)
        def m_CurSpawnPos(_T) -> ",":
            def m_CurSpawnDir(_T) -> ",":
                def m_CurSpawnMacro(_T) -> ",":
                    def m_CurSpawnInfo(_T) -> ",":
                        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_POS, m_CurSpawnPos)
    DDX_Text(pDX, IDC_DIR, m_CurSpawnDir)
    DDX_Text(pDX, IDC_MACRO, m_CurSpawnMacro)
    DDX_Text(pDX, IDC_INFO, m_CurSpawnInfo)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():


        # CPaletteSpawnBase 메시지 처리기입니다.

        def WindowProc(self, message, wParam, lParam) -> "LRESULT":
            # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.

            return CDialog.WindowProc(message, wParam, lParam)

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

    UpdateData(False)

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def Refresh(self, _SpawnPos, _SpawnDir, _SpawnMacro, pSpawn) -> "VOID":
    m_CurSpawnPos.Format("%.2f, %.2f, %.2f", _SpawnPos.x, _SpawnPos.y, _SpawnPos.z)

    m_CurSpawnDir.Format("%.2f, %.2f, %.2f", _SpawnDir.x, _SpawnDir.y, _SpawnDir.z)

    m_CurSpawnMacro.Format("CT(%d), MT(%d), WR(%.2f), MR(%.2f), DT(%.2f)", _SpawnMacro.m_CoolTime, _SpawnMacro.m_MoveType, _SpawnMacro.m_WanderRange, _SpawnMacro.m_MoveRange, _SpawnMacro.m_DelayTime)

    m_CurSpawnInfo.Format("NC(%d) PI(%d) SGI(%d) PSI(%d) PSSI(%d) ASI(%d) ASSI(%d)", pSpawn.GetNestMemberCnt(), pSpawn.GetPathIndex(), pSpawn.GetGroupIdx(), pSpawn.GetPlayScriptIdx(), pSpawn.GetPlayScriptSceneIdx(), pSpawn.GetAIScriptIdx(), pSpawn.GetAIScriptSceneIdx())

    UpdateData(False)

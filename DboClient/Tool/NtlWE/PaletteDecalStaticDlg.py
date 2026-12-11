# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteDecalStaticDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteDecalStaticDlg.cpp` (105 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PaletteDecalStaticDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)

from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)

from PaletteDecalStaticDlg import *  # noqa: F403 (it is fine)


# PaletteDecalStaticDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPaletteDecalStaticDlg::IDD, pParent)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedOk):
        def END_MESSAGE_MAP():


            # PaletteDecalStaticDlg 메시지 처리기입니다.

            def OnInitDialog(self) -> "BOOL":
                CDialog.OnInitDialog()


                return True  # return TRUE unless you set the focus to a controldf
                # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def WindowProc(self, message, wParam, lParam) -> "LRESULT":
    match message:
        case WM_CLOSE:
            dGET_CUR_PALETTE() = ePM_DECAL_STATIC
            dGETAPP().GetInstance().m_pEventHandler.DeleteAllPaletteDummies()

            break

    return CDialog.WindowProc(message, wParam, lParam)

def PreTranslateMessage(self, pMsg) -> "BOOL":
    # windows messages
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

def InitializeWorldData(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnBnClickedOk(self) -> None:
    if dGET_BRUSH_ENTITY():
        GetSceneManager().DeleteEntity(dGET_BRUSH_ENTITY())
        dGET_BRUSH_ENTITY() = None
    dGET_BRUSH_ENTITY() = GetSceneManager().CreateEntity(PLENTITY_DECAL_STATIC, None, None)

    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    #OnOK();

# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/AssetObjectDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/AssetObjectDlg.cpp` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# AssetObjectDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from WorldEditor import *  # noqa: F403 (it is fine)
from AssetObjectDlg import *  # noqa: F403 (it is fine)


# CAssetObjectDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CAssetObjectDlg::IDD, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def END_MESSAGE_MAP():


            # CAssetObjectDlg 메시지 처리기입니다.

            def OnInitDialog(self) -> "BOOL":
                CDialog.OnInitDialog()

                CRect FrameRect(0,0,1,1)

                m_TreeCtrl.Create(WS_CHILD | WS_VISIBLE | WS_BORDER | WS_TABSTOP | TVS_HASBUTTONS | TVS_HASLINES | TVS_LINESATROOT | TVS_SHOWSELALWAYS | TVS_TRACKSELECT, FrameRect, self, 1005)

                return True

def OnSize(self, nType, cx, cy) -> None:
    CDialog.OnSize(nType, cx, cy)

    if m_TreeCtrl.GetSafeHwnd():
        m_TreeCtrl.MoveWindow(0, 0, cx, cy)

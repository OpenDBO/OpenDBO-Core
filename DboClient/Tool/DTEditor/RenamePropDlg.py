# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/RenamePropDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/RenamePropDlg.cpp` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# RenamePropDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from DTEditor import *  # noqa: F403 (it is fine)
from RenamePropDlg import *  # noqa: F403 (it is fine)


# RenamePropDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CRenamePropDlg::IDD, pParent)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def SetName(self, strName) -> None:
    m_strName = strName

def GetName(self) -> "CString":
    return m_strName

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_EDIT_RENAME, m_editRename)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedOk):
        def END_MESSAGE_MAP():


            # CRenamePropDlg 메시지 처리기입니다.

            def OnBnClickedOk(self) -> None:
                GetDlgItemText(IDC_EDIT_RENAME, m_strName)

                # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
                OnOK()

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.

    SetDlgItemText(IDC_EDIT_RENAME, m_strName)

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

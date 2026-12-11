# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/StringDialog.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/StringDialog.cpp` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# StringDialog.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from StringDialog import *  # noqa: F403 (it is fine)
from ..stringdialog import *  # noqa: F403 (it is fine)

from StringManager import *  # noqa: F403 (it is fine)


# CStringDialog 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self, strTitle, strEdit, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CStringDialog::IDD, pParent)
        def m_strName(_T) -> ",":
            m_strTitle = strTitle
            m_strEdit = strEdit

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_STRING, m_strName)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, arg1):
        def END_MESSAGE_MAP():


            # CStringDialog 메시지 처리기입니다.

            def OnInitDialog(self) -> "BOOL":
                CDialog.OnInitDialog()

                # TODO:  여기에 추가 초기화 작업을 추가합니다.
                SetWindowText(m_strTitle.c_str())

                m_strName = m_strEdit.c_str()
                UpdateData(False)

                return True  # return TRUE unless you set the focus to a control
                # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def OnBnClickedOk(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    UpdateData(True)
    if m_strName.IsEmpty():
        AfxMessageBox(CStringManager.GetInstance().GetString(STRING_NAME_EMPTY), MB_OK)
        return
    OnOK()

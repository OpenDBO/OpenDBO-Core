# -*- coding: utf-8 -*-
"""
DboClient/Tool/PackEditor/NotifyDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/PackEditor/NotifyDlg.cpp` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# NotifyDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from PackEditor import *  # noqa: F403 (it is fine)
from NotifyDlg import *  # noqa: F403 (it is fine)


# CNotifyDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CNotifyDlg::IDD, pParent)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CNotifyDlg 메시지 처리기입니다.

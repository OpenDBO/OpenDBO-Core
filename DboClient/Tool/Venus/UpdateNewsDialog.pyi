# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/UpdateNewsDialog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/UpdateNewsDialog.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)


# CUpdateNewsDialog 대화 상자입니다.

class CUpdateNewsDialog(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    def GetInstance(self) -> "CUpdateNewsDialog": ...

    self.m_bInitialized: "BOOL" = None

    def LoadUpdateNews(self) -> None: ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum5879(IntEnum):
        IDD = IDD_UPDATE_NEWS

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    self.m_UpdateNews: "CEdit" = None
    def OnInitDialog(self) -> "BOOL": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...

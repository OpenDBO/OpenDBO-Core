# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/ProgressDialog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/ProgressDialog.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)


# CProgressDialog 대화 상자입니다.

class CProgressDialog(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    self.m_nCurrentTime: "int" = None
    self.m_nMaxTime: "int" = None

    def Start(self, pWindowTitle, nMaxTime) -> None: ...

    def GetInstance(self) -> "CProgressDialog": ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum2714(IntEnum):
        IDD = IDD_PROGRESS

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    self.m_Progress: "CProgressCtrl" = None
    def OnInitDialog(self) -> "BOOL": ...
    def OnTimer(self, nIDEvent) -> "afx_msg void": ...
    self.m_strPercent: "CString" = None

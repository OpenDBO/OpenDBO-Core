# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/TSProjectProperty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/TSProjectProperty.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)


# CTSProjectProperty 대화 상자입니다.

class CTSProjectProperty(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum9024(IntEnum):
        IDD = IDD_CREATE_PROJECT_DIAG

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def OnOK(self) -> None: ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_strProjPath: "CString" = None
    self.m_strProjName: "CString" = None
    self.m_ctrTSMode: "CComboBox" = None
    self.m_dwMode: "DWORD" = None

    # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...

    # public:  (we are all consenting adults here)
    def OnBnClickedButton1(self) -> "afx_msg void": ...

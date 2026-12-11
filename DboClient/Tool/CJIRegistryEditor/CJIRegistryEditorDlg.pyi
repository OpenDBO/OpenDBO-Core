# -*- coding: utf-8 -*-
"""
DboClient/Tool/CJIRegistryEditor/CJIRegistryEditorDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/CJIRegistryEditor/CJIRegistryEditorDlg.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# CJIRegistryEditorDlg.h : 헤더 파일
#

# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)


# CCJIRegistryEditorDlg 대화 상자
class CCJIRegistryEditorDlg(CDialog):
    # 생성입니다.
    # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.

    # 대화 상자 데이터입니다.
    class AnonymousEnum83(IntEnum):
        IDD = IDD_CJIREGISTRYEDITOR_DIALOG

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.


    # 구현입니다.
    # protected:  (we are all consenting adults here)
    self.m_strDBODir: "CString" = None

    self.m_hIcon: "HICON" = None

    # 생성된 메시지 맵 함수
    def OnInitDialog(self) -> "BOOL": ...
    def OnSysCommand(self, nID, lParam) -> "afx_msg void": ...
    def OnPaint(self) -> "afx_msg void": ...
    def OnQueryDragIcon(self) -> "afx_msg HCURSOR": ...
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_CtrEditor: "CEdit" = None

    # public:  (we are all consenting adults here)
    def OnBnClickedButton1(self) -> "afx_msg void": ...
    def OnBnClickedButton2(self) -> "afx_msg void": ...

# -*- coding: utf-8 -*-
"""
DboClient/Tool/Launcher/LauncherDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Launcher/LauncherDlg.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# LauncherDlg.h : 헤더 파일
#

# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)
from BitmapDlg import *  # noqa: F403 (it is fine)
from ImageTextButton import *  # noqa: F403 (it is fine)
from OutputBox import *  # noqa: F403 (it is fine)
from HTTPTransparent import *  # noqa: F403 (it is fine)

# CLauncherDlg 대화 상자
class CLauncherDlg(CBitmapDlg):
    # 생성입니다.
    # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.

    # 대화 상자 데이터입니다.
    class AnonymousEnum8914(IntEnum):
        IDD = IDD_LAUNCHER_DIALOG

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.


    # 구현입니다.
    # protected:  (we are all consenting adults here)
    self.m_hIcon: "HICON" = None

    # 생성된 메시지 맵 함수
    def OnInitDialog(self) -> "BOOL": ...
    def OnSysCommand(self, nID, lParam) -> "afx_msg void": ...
    def OnPaint(self) -> "afx_msg void": ...
    def OnQueryDragIcon(self) -> "afx_msg HCURSOR": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def PatchManagerCallBack(self, uiEventID, pParam) -> "int": ...
    def DestroyWindow(self) -> "BOOL": ...
    def OnClose(self) -> "afx_msg void": ...
    def OnBnClickedButtonGameStart(self) -> "afx_msg void": ...
    def OnBnClickedButtonCancel(self) -> "afx_msg void": ...

    # protected:  (we are all consenting adults here)
    def AttachBackSlash(self, strString) -> None: ...

    # public:  (we are all consenting adults here)
    self.m_StaticFileDown: "COutputBox" = None
    self.m_StaticInfoOutput: "COutputBox" = None
    self.m_StaticLog: "COutputBox" = None
    self.m_StaticFIlePatch: "COutputBox" = None

    self.m_nIDProgress1: "int" = None
    self.m_nIDProgress2: "int" = None
    self.m_nDownValue: "int" = None
    self.m_nPatchValue: "int" = None

    self.m_ButtonGameStart: "CImageTextButton" = None
    self.m_ButtonCancel: "CImageTextButton" = None

    self.m_strPatchVer: "CString" = None  #/< 현재까지 패치된 클라이언트 버전
    self.m_strLauncherVer: "CString" = None  #/< 런처 버전

    self.m_ExplorerInformation: "CHTTPTransparent" = None

# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteShoreLine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteShoreLine.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)


# CPaletteShoreLine 대화 상자입니다.

class CPaletteShoreLine(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum6009(IntEnum):
        IDD = IDD_SHORELINE

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...

    # public:  (we are all consenting adults here)
    def InitializeWorldData(self) -> None: ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    self.m_TreeCtrl: "CTreeCtrl" = None
    self.m_hRoot = [None] * 3  # was HTREEITEM[3]
    self.m_hSelect: "HTREEITEM" = None
    # public:  (we are all consenting adults here)
    #afx_msg void OnBnClickedAutoGenShoreline();
    # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    def OnTvnSelchangedScriptTree(self, pNMHDR, pResult) -> "afx_msg void": ...

    def Reset(self) -> "VOID": ...

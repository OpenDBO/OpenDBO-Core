# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteSE.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteSE.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)


# CPaletteSE 대화 상자입니다.

class CPaletteSE(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum1005(IntEnum):
        IDD = IDD_ATTR_SE

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    self.m_SETree: "CTreeCtrl" = None

    # public:  (we are all consenting adults here)
    def CreateLeafNode(self, pName, hTreeItem) -> None: ...
    def GetItemByName(self, szItemName, hItem) -> "HTREEITEM": ...
    def GetCurBGMFileName(self, _FileName) -> "RwBool": ...
    def GetCurCategoryName(self, _CategoryName) -> "RwBool": ...

    # public:  (we are all consenting adults here)
    def InitializeWorldData(self) -> None: ...

    def OnBnClickedOk(self) -> "afx_msg void": ...
    def OnBnClickedCancel(self) -> "afx_msg void": ...
    def OnTvnSelchangedSeTree(self, pNMHDR, pResult) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...

    # protected:  (we are all consenting adults here)
    def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...

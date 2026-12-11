# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteOrnament.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteOrnament.h` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)
from NtlMtXml import *  # noqa: F403 (it is fine)

# CPaletteOrnament 대화 상자입니다.


dNTL_ORNAMENT_OBJ_NUM = 13


CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")


class CPaletteOrnament(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum2451(IntEnum):
        IDD = IDD_ORNAMENT

    # public:  (we are all consenting adults here)
    def InitializeWorldData(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_hRoot: "HTREEITEM" = None
    self.m_hCat0TreeItem = [None] * dNTL_ORNAMENT_OBJ_NUM  # was HTREEITEM[dNTL_ORNAMENT_OBJ_NUM]
    self.m_TreeOrnament: "CTreeCtrl" = None
    self.m_strTapMovementEdit: "CString" = None

    # public:  (we are all consenting adults here)
    def RenderPreview(self) -> "VOID": ...
    def UpdatePreview(self) -> "VOID": ...
    def CreateLeafNode(self, pName, hTreeItem) -> None: ...
    def GetItemByName(self, szItemName, hItem) -> "HTREEITEM": ...
    def RefreshScaleInfo(self, pEntity) -> "VOID": ...

    # public:  (we are all consenting adults here)
    def OnBnClickedDoodadSrandPb(self) -> "afx_msg void": ...
    def OnBnClickedDoodadRrandPb(self) -> "afx_msg void": ...
    def OnBnClickedDoodadTrandPb(self) -> "afx_msg void": ...
    def OnTvnSelchangedTree(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnActivate(self, nState, pWndOther, bMinimized) -> "afx_msg void": ...
    def OnWindowPosChanging(self, lpwndpos) -> "afx_msg void": ...

    # protected:  (we are all consenting adults here)
    def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...
    def InsertItemRecursive(self, pItemNode, hParentItem) -> None: ...

    # public:  (we are all consenting adults here)
    self.m_strRotTabValue: "CString" = None
    self.m_StrScaleValue: "CString" = None
    self.m_CurDoodadScaleX: "CString" = None
    self.m_CurDoodadScaleY: "CString" = None
    self.m_CurDoodadScaleZ: "CString" = None

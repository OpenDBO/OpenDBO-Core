# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteSpawn.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteSpawn.h` (113 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)
from afxcmn import *  # noqa: F403 (it is fine)
from SpawnManager import *  # noqa: F403 (it is fine)



# CPaletteSpawn 대화 상자입니다.


CPaletteSpawnBase = object  # forward declaration (python: "what is a forward declaration")
CPaletteSpawnPoint = object  # forward declaration (python: "what is a forward declaration")
CPaletteSpawnParty = object  # forward declaration (python: "what is a forward declaration")
CPaletteSpawnPath = object  # forward declaration (python: "what is a forward declaration")
CPaletteSpawnSearch = object  # forward declaration (python: "what is a forward declaration")


class CPaletteSpawn(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum8956(IntEnum):
        IDD = IDD_SPAWN_PALETTE

    # public:  (we are all consenting adults here)
    self.m_pPaletteSpawnNavigator: "CPaletteSpawnSearch" = None
    self.m_pPaletteSpawnPath: "CPaletteSpawnPath" = None
    self.m_pPaletteSpawnBase: "CPaletteSpawnBase" = None

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    # public:  (we are all consenting adults here)
    def InitializeWorldData(self) -> "VOID": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    # protected:  (we are all consenting adults here)
    def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedMacroSetup(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedSpawnPaletteSearch(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    self.m_NPC: "CButton" = None
    self.m_MOB: "CButton" = None
    #CButton m_PARTY;
    #CButton m_POINT;
    # public:  (we are all consenting adults here)
    def OnBnClickedNpc(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedMob(self) -> "afx_msg void": ...
    #
    # public:
    # afx_msg void OnBnClickedPoint();
    # public:
    # afx_msg void OnBnClickedParty();

    # public:  (we are all consenting adults here)
    def GetItemByName(self, szItemName, hItem) -> "HTREEITEM": ...
    def CreateTree(self, _eSpawnType) -> "VOID": ...
    def Refresh(self) -> "VOID": ...

    # public:  (we are all consenting adults here)
    self.m_SpawnTree: "CTreeCtrl" = None
    # public:  (we are all consenting adults here)
    def OnTvnSelchangedTree(self, pNMHDR, pResult) -> "afx_msg void": ...


    # public:  (we are all consenting adults here)
    self.m_MacroIdx: "CString" = None
    self.m_CoolTime: "CString" = None
    self.m_MoveType: "CString" = None
    self.m_WanderRange: "CString" = None
    self.m_MoveRange: "CString" = None
    self.m_DelayTime: "CString" = None
    self.m_CurMacroIdx: "CComboBox" = None

    self.m_PathDialogOpend: "RwBool" = None
    self.m_NavigatorDialogOpend: "RwBool" = None

    # public:  (we are all consenting adults here)
    def OnCbnSelchangeMacrotype(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedSpawnSave(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedSpawnLoad(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedSpawnExport(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    #CButton m_PathListView;
    # public:  (we are all consenting adults here)
    #afx_msg void OnBnClickedPathlistview();
    # public:  (we are all consenting adults here)
    def OnBnClickedPathOpen(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedSpawnMacroModify(self) -> "afx_msg void": ...
    self.m_cbObjectSnap: "CButton" = None
    def OnBnClickedCheckObjectSnap(self) -> "afx_msg void": ...
    def OnBnClickedCheckCircle(self) -> "afx_msg void": ...
    def OnBnClickedCheckCircleScan(self) -> "afx_msg void": ...
    self.m_BtnShow_Range: "CButton" = None
    self.m_BtnShow_Range_Scan: "CButton" = None

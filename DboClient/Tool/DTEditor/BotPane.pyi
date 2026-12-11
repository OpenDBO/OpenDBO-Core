# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/BotPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/BotPane.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# CBotPane

class CBotPane(CWnd):
    class CBotTree(CTreeCtrl):
        def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...
        # public:  (we are all consenting adults here)
        def DECLARE_MESSAGE_MAP(self):
            pass  # TODO(snake): port the rest of this
            # public:  (we are all consenting adults here)
        def OnTvnSelchanged(self, pNMHDR, pResult) -> "afx_msg void": ...
        # public:  (we are all consenting adults here)
        def OnDestroy(self) -> "afx_msg void": ...

    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    class AnonymousEnum6856(IntEnum):
        BOT_TREE_FOLDER = auto()
        BOT_TREE_DATA = auto()

    @dataclass  # was a struct
    class _SBotTreeData:
        self.byType: "BYTE" = None
        self.pData: "void" = None

    list m_listTreeData

    self.m_wndToolBar: "CMFCToolBar" = None
    self.m_ilTreeIcons: "CImageList" = None
    self.m_wndTreeCtrl: "CBotTree" = None

    self.m_hMobItem: "HTREEITEM" = None
    self.m_hMobLevelItem = [None] * 10  # was HTREEITEM[10]

    # public:  (we are all consenting adults here)
    def InitBot(self) -> None: ...  #/< fills the monsters from the tables, once they are loaded

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    # public:  (we are all consenting adults here)
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnDestroy(self) -> "afx_msg void": ...

    def OnBotCreate(self) -> "afx_msg void": ...
    def OnUpdateBotCreate(self, pCmdUI) -> "afx_msg void": ...

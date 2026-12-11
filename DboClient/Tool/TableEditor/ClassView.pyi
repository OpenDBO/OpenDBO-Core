# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/ClassView.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TableEditor/ClassView.h` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# pragma once: Python only imports a module once, so this is now a feature

from Table import *  # noqa: F403 (it is fine)
from ViewTree import *  # noqa: F403 (it is fine)
from PropertiesWnd import *  # noqa: F403 (it is fine)
from FlatButton import *  # noqa: F403 (it is fine)

# Fixed left-hand panel: search bar (text + Accurate exact-match toggle +
# Prev/Next) above a row list for whichever table is selected in
# CFileView's tab bar. Shows each row as "[tblidx] Name" with its icon
# (for TABLE_ITEM, pulled from texture/gui/icon) and loads the selected
# row into m_wndProperties as soon as it's clicked. Plain child window --
# not a dockable/floatable pane.
class CClassView(CWnd):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pParentWnd, nID) -> "BOOL": ...

    def AdjustLayout(self) -> None: ...

    def LoadTableData(self, nTableType) -> None: ...

    # Each individual per-World spawn table (e.g. "spawn_npc_dungeon_001")
    # gets its own nav tab in CFileView, same as any other RDF table, but
    # none of them is kept in one CTableContainer::eTABLE slot -- see
    # Util.h's SPAWN_ROW_NPC_OR_MOB comment -- so they get their own load
    # entry point instead of going through LoadTableData(int).
    # nCategory: 0 = Npc Spawn, 1 = Mob Spawn, 2 = Object Spawn.
    def LoadSpawnTable(self, nCategory, worldTblidx) -> None: ...

    # Clears the row list and property grid. Call before the table
    # container they point into is destroyed/recreated.
    def ResetView(self) -> None: ...

    self.m_wndProperties: "CPropertiesWnd" = None

    # protected:  (we are all consenting adults here)
    self.m_wndClassView: "CViewTree" = None
    self.m_ClassViewIcons: "CImageList" = None
    CMap<CString, LPCTSTR, int, int> m_mapIconIndex
    self.m_nDefaultIconIndex: "int" = None

    self.m_editSearch: "CEdit" = None
    self.m_chkAccurate: "CButton" = None
    self.m_btnPrev: "CFlatButton" = None
    self.m_btnNext: "CFlatButton" = None
    self.m_brEditBg: "CBrush" = None
    self.m_brPanelBg: "CBrush" = None

    CArray<HTREEITEM, HTREEITEM> m_aMatches
    self.m_nMatchIndex: "int" = None

    self.m_nTableType: "int" = None

    # TABLE_TEXT_ALL's tab shows a two-level tree instead of a flat row
    # list: 28 category nodes (one per CTextAllTable::TABLETYPE), each
    # lazily expanded into its rows on first expand -- the Item category
    # alone is ~54,000 rows, so building all 28 up front isn't viable.
    CMap<HTREEITEM, HTREEITEM, int, int> m_mapTextAllCategoryByNode
    CArray<bool, bool> m_aTextAllCategoryPopulated

    def GetOrLoadIconIndex(self, strIconName) -> "int": ...
    def RunSearch(self) -> None: ...
    def GoToMatch(self, nDelta) -> None: ...
    def PopulateTextAllCategory(self, hCategoryNode, nCategory) -> None: ...

    # public:  (we are all consenting adults here)
    # Called from CMainFrame::PreTranslateMessage so Enter in the search
    # box jumps to the next match -- plain child windows don't get their
    # own PreTranslateMessage invoked by the message pump.
    def HandleSearchKeyDown(self, pMsg) -> "BOOL": ...

    # protected:  (we are all consenting adults here)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnEraseBkgnd(self, pDC) -> "afx_msg BOOL": ...
    def OnCtlColor(self, pDC, pWnd, nCtlColor) -> "afx_msg HBRUSH": ...
    def OnTvnSelChanged(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnTreeCustomDraw(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnTreeItemExpanding(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnSearchTextChanged(self) -> "afx_msg void": ...
    def OnAccurateClicked(self) -> "afx_msg void": ...
    def OnPrevClicked(self) -> "afx_msg void": ...
    def OnNextClicked(self) -> "afx_msg void": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

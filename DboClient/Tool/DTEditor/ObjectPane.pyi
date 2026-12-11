# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/ObjectPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/ObjectPane.h` (139 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# core

from NtlSerializer import *  # noqa: F403 (it is fine)

CNtlDTProp = object  # forward declaration (python: "what is a forward declaration")
CNtlDTContainer = object  # forward declaration (python: "what is a forward declaration")

OBJECT_PANE_SERIALIZE_PARENTRNAME = 0x01
OBJECT_PANE_SERIALIZE_FOLDERNAME = 0x02
OBJECT_PANE_SERIALIZE_OBJECTNAME = 0x03
OBJECT_PANE_SERIALIZE_TREEITEM = 0x04
OBJECT_PANE_SERIALIZE_END = 0xff


# CObjectPane

class CObjectPane(CWnd):
    class CObjectTree(CTreeCtrl):
        def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...
        # public:  (we are all consenting adults here)
        def DECLARE_MESSAGE_MAP(self):
            pass  # TODO(snake): port the rest of this
            # public:  (we are all consenting adults here)
        def OnTvnSelchanged(self, pNMHDR, pResult) -> "afx_msg void": ...
        # public:  (we are all consenting adults here)
        def OnDestroy(self) -> "afx_msg void": ...

    # Construction
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # Attributes
    # public:  (we are all consenting adults here)

    class AnonymousEnum8981(IntEnum):
        OBJ_TREE_FOLDER = auto()
        OBJ_TREE_OBJECT = auto()

    @dataclass  # was a struct
    class _SObjTreeData:
        self.byType: "BYTE" = None
        self.pData: "void" = None

    self.m_wndToolBar: "CMFCToolBar" = None
    self.m_wndTreeCtrl: "CObjectTree" = None
    self.m_ilTreeIcons: "CImageList" = None


    MapItemMapping = dict
    self.m_mapItemMapping: "MapItemMapping" = None

    # public:  (we are all consenting adults here)

    #////////////////////////////////////////
    # tree ui edit
    #////////////////////////////////////////

    def LoadReset(self) -> None: ...

    def IsTreeItemFolder(self, hItem) -> "BOOL": ...
    def IsTreeItemObject(self, hItem) -> "BOOL": ...
    def GetTreeItemData(self, hItem) -> None: ...

    def IsExistChildName(self, hItem, strFindName) -> "BOOL": ...
    def IsExistName(self, strFindName) -> "BOOL": ...

    def DeleteTreeItem(self, hItem) -> None: ...
    def DeleteTreeItemData(self, hItem) -> None: ...

    def DeleteChildTreeItemData(self, hItem) -> None: ...
    def DeleteAllTreeItemData(self) -> None: ...

    def FindItemMapping(self, pKey) -> "HTREEITEM": ...

    #////////////////////////////////////////
    # spline edit
    #////////////////////////////////////////

    def CreateSplineProp(self, nShape) -> "CNtlDTProp": ...

    #////////////////////////////////////////
    # load and save
    #////////////////////////////////////////

    def LoadItem(self, s) -> None: ...
    def SaveItem(self, s, hItem, hParentItem) -> None: ...
    def SaveChildItem(self, s, hItem) -> None: ...

    def Load(self, s) -> "RwBool": ...
    def Save(self, s) -> "RwBool": ...

    def ImportItem(self, s, pDTContainer) -> None: ...
    def Import(self, s, pDTContainer) -> "RwBool": ...

    # Operations
    # public:  (we are all consenting adults here)
    def Refresh(self) -> None: ...
    def RefreshItem(self, hItem) -> None: ...


    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CObjectPane)
    #}}AFX_VIRTUAL



    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnObjPaneAdd(self) -> "afx_msg void": ...
    def OnUpdateObjPaneAdd(self, pCmdUI) -> "afx_msg void": ...
    def OnObjPaneDelete(self) -> "afx_msg void": ...
    def OnUpdateObjPaneDelete(self, pCmdUI) -> "afx_msg void": ...
    def OnObjPaneFolderAdd(self) -> "afx_msg void": ...
    def OnUpdateObjPaneFolderAdd(self, pCmdUI) -> "afx_msg void": ...
    def OnObjPaneRebuild(self) -> "afx_msg void": ...
    def OnUpdateObjPaneRebuild(self, pCmdUI) -> "afx_msg void": ...
    def OnObjPaneRename(self) -> "afx_msg void": ...
    def OnUpdateObjPaneRename(self, pCmdUI) -> "afx_msg void": ...
    def OnObjPaneImportFile(self) -> "afx_msg void": ...
    def OnUpdateObjPaneImportFile(self, pCmdUI) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnDestroy(self) -> "afx_msg void": ...

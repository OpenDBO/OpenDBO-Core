# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/AttributePane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/2DParticleEditor/AttributePane.h` (79 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# gui
from gui_particle_doc import *  # noqa: F403 (it is fine)

# CAttributePane

class CAttributePane(CDockablePane):
    class CAttributeTree(CTreeCtrl):
        # public:  (we are all consenting adults here)
        def IsName(self, szName, hSelectedItem) -> "BOOL": ...

        def DECLARE_MESSAGE_MAP(self):

            def OnTvnSelchanged(self, pNMHDR, pResult) -> "afx_msg void": ...
        def OnDestroy(self) -> "afx_msg void": ...
        def OnNMDblclk(self, pNMHDR, pResult) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    class AnonymousEnum6938(IntEnum):
        ATTR_TREE_GROUP = auto()
        ATTR_TREE_PARTICLE = auto()

    @dataclass  # was a struct
    class _SAttrTreeData:
        self.byType: "BYTE" = None
        self.pData: "VOID" = None

    # Interface
    # public:  (we are all consenting adults here)



    # Attributes
    # public:  (we are all consenting adults here)
    self.m_WndTreeCtrl: "CAttributeTree" = None
    self.m_ilTreeIcons: "CImageList" = None
    self.m_wndToolBar: "CMFCToolBar" = None

    def LoadTree(self, pDoc) -> None: ...

    def DeleteTreeItemData(self, hItem) -> None: ...
    def DeleteTreeChildItemData(self, hItem) -> None: ...
    def DeleteTreeSelectedItemData(self, hItem) -> None: ...
    def DeleteAllTreeItemData(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnDestroy(self) -> "afx_msg void": ...

    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...

    def OnAttrGAdd(self) -> "afx_msg void": ...
    def OnUpdateAttrGAdd(self, pCmdUI) -> "afx_msg void": ...

    def OnAttrPAdd(self) -> "afx_msg void": ...
    def OnUpdateAttrPadd(self, pCmdUI) -> "afx_msg void": ...

    def OnAttrDel(self) -> "afx_msg void": ...
    def OnUpdateAttrDel(self, pCmdUI) -> "afx_msg void": ...

    def OnAttrPlay(self) -> "afx_msg void": ...
    def OnUpdateAttrPlay(self, pCmdUI) -> "afx_msg void": ...

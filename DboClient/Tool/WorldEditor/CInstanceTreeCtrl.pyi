# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CInstanceTreeCtrl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CInstanceTreeCtrl.h` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

CEntity = object  # forward declaration (python: "what is a forward declaration")


TTreeItemHash = hash_map<RwUInt32, HTREEITEM>
TTreeItemHashIterator = TTreeItemHash.iterator
TTreeItemHashHashPair = std.pair<RwUInt32, HTREEITEM>

# CInstanceTreeCtrl

class CInstanceTreeCtrl(CTreeCtrl):

    self.m_Hash: "TTreeItemHash" = None

    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def InitializeData(self) -> "LRESULT": ...
    def RegisterEntity(self, pEntity) -> "LRESULT": ...
    def UnregisterEntity(self, pEntity) -> "LRESULT": ...

    def AddTreeItem(self, hParent, strName, pData) -> "HTREEITEM": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    def GetItem(self, pEntity) -> "HTREEITEM": ...
    def SelectEntityItem(self, pEntity) -> "RwBool": ...
    def UnselectEntityItem(self, pEntity) -> "RwBool": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnNMClick(self, pNMHDR, pResult) -> "afx_msg void": ...

    # protected:  (we are all consenting adults here)

    def GetItemFB(self, hItem, pEntity) -> "HTREEITEM": ...

    # public:  (we are all consenting adults here)

    def GetValidInstance(self) -> "CInstanceTreeCtrl":
        return m_pInstance

    def SortByNameCB(self, lParam1, lParam2, lParamSort) -> "int CALLBACK": ...

    # protected:  (we are all consenting adults here)

    self.m_pInstance: "CInstanceTreeCtrl" = None

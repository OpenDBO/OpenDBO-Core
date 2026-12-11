# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/DirectionPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/DirectionPane.h` (83 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DirectionPane.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 8. 6
# Abstract		:
#
# Desc			: DTEdit의 연출관련 트리

# pragma once: Python only imports a module once, so this is now a feature

@dataclass  # was a struct
class sDirectionItem:
    self.byItemType: "BYTE" = None
    self.byNodeType: "BYTE" = None
    self.pData: "void" = None

class CDirectionPane(CWnd):
    class CDirectionTree(CTreeCtrl):
        # public:  (we are all consenting adults here)
        def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...

    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    class eListType(IntEnum):
        LIST_TYPE_CONTROLLER = auto()
        LIST_TYPE_NODE = auto()

        NUM_LIST_TYPE = auto()

    LIST_DIRECTION_ITEM = list
    ITER_DIRECTION_ITEM = list.iterator

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnDestroy(self) -> "afx_msg void": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...

    def OnNotify(self, wParam, lParam, pResult) -> "BOOL": ...

    def OnSaveDirection(self) -> None: ...
    def OnLoadDirection(self) -> None: ...
    def OnAddController(self) -> None: ...
    def OnAddNode(self) -> None: ...
    def OnRemove(self) -> None: ...
    def OnRun(self) -> None: ...
    def OnStop(self) -> None: ...

    def GetDirectionItem(self, byItemType, pcName) -> "sDirectionItem": ...

    def StopDirectoin(self, hItem) -> None: ...
    def StopDirectoin(self, pDirectionItem) -> None: ...

    def Update(self, fElpased) -> None: ...

    # protected:  (we are all consenting adults here)
    def DestroyTreeItem(self) -> None: ...
    def IsExistSameName_inSibling(self, hParentItem, pcName) -> "bool": ...

    # protected:  (we are all consenting adults here)
    self.m_wndToolBar: "CMFCToolBar" = None
    self.m_ilTreeIcons: "CImageList" = None
    self.m_wndTreeCtrl: "CDirectionTree" = None

    self.m_hDirectingItem: "HTREEITEM" = None

    self.m_listDirectionItem: "LIST_DIRECTION_ITEM" = None

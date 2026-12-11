# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/ExTreeCtrl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/ExTreeCtrl.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

import map  # surely this is on PyPI

from MTDef import *  # noqa: F403 (it is fine)
from NtlMTXml import *  # noqa: F403 (it is fine)

#
# \ingroup ModelTool2
# \brief Drag&Drop 기능을 추가한 트리 컨트롤
# \date 2006-06-08
# \author agebreak
class CExTreeCtrl(CTreeCtrl):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    # public:  (we are all consenting adults here)
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def OnMoveItem(self, hItem, hParentItem, bRecrusive=False) -> None: ...
    def GetAllChildNode(self, hItem, vTreeItem) -> None: ...  #/< 모든 아이템을 검색하여 벡터에 담는다.
    def ResetBoldColor(self) -> None: ...

    def SaveTree(self, szFileName) -> None: ...  #/< 트리내용을 XML파일로 저장한다.
    def LoadTree(self, szFileName) -> None: ...  #/< 트리내용을 XML파일에서 불러온다.

    #/----- 오버 라이딩 (아이템 장착 화면을 위해서 설정한다)
    def SetItemBold(self, hItem, bBold=True) -> None: ...
    def SetItemColor(self, hItem, color) -> None: ...

    #/----- several selected items: ctrl click adds or removes one, shift click a range
    def EnableMultiSelect(self, bEnable=True) -> None:
        m_bMultiSelect = bEnable
    def GetFirstSelectedItem(self) -> "HTREEITEM": ...
    def GetNextSelectedItem(self, hItem) -> "HTREEITEM": ...
    def SelectAll(self, bSelect=True) -> None: ...

    #/ the first item with that text, from the top of the tree (bDownDir is kept for the old callers)
    def FindItem(self, szSearch, bCaseSensitive=False, bDownDir=True, bWholeWord=False) -> "HTREEITEM": ...

    # protected:  (we are all consenting adults here)
    def InsertItemRecursive(self, pItemNode, hParentItem) -> None: ...
    def GetNextItemInOrder(self, hItem) -> "HTREEITEM": ...  #/< the next item of the whole tree, closed folders too
    def SelectRange(self, hFrom, hTo) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_bDrag: "BOOL" = None  #/< 드래그 플래그
    self.m_hCurItem: "HTREEITEM" = None  #/< 커서가 위치한 아이템
    self.m_vBoldColorItem: "TREEITEM_VECTOR" = None  #/< Bold나 Color가 적용된 Item들의 리스트
    self.m_itemNode: "SItemNode" = None  #/< 스크립트및 폴더 아이템 정보를 가지고 있는 객체
    self.m_bMultiSelect: "BOOL" = None
    dict m_mapItemColor  #/< text color of the items not in the default color

    # public:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        def OnTvnBegindrag(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnTvnDeleteitem(self, pNMHDR, pResult) -> "afx_msg BOOL": ...
    def OnNMCustomdraw(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
    def OnKeyDown(self, nChar, nRepCnt, nFlags) -> "afx_msg void": ...

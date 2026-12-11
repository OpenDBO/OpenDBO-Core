# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/MTTreeCtrl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool/MTTreeCtrl.h` (102 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

CPagePC = object  # forward declaration (python: "what is a forward declaration")

TREEITEM_VECTOR = list

#
# \ingroup ModelTool
# \brief CTreeCtrl을 상속받아 ModelTool에서 사용하는 TreeCtrl
# \date 2006-04-17
# \author agebreak
class CMTTreeCtrl(CTreeCtrl):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    class eITEM_KIND(IntEnum):
        ITEM_FOLDER = 10
        ITEM_SCRIPT = auto()
        ITEM_CLUMP = auto()
        ITEM_FILE = auto()

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def SetRoot(self, szRootName) -> None: ...
    def SetParent(self, pLeftView) -> None: ...  #/< 트리컨트롤을 가지고 있는 객체를 설정한다. (왼쪽뷰의 모든 객체는 CPagePC로부터 상속받음)
    def SelectScriptName(self) -> "CString": ...
    def SetScriptName(self, sScriptName) -> None: ...
    def SelectClumpName(self) -> "CString": ...
    def AddItem(self, sScriptName) -> None: ...  #/< 스크립트 항목을 추가한다.

    def SaveTree(self, szRootName, szFileName) -> None: ...  #/< 트리내용을 XML파일로 저장한다.
    def LoadTree(self, szFileName) -> None: ...  #/< 트리내용을 XML파일에서 불러온다.

    def GetAllChildNode(self, hItem, vTreeItem) -> None: ...  #/< 모든 아이템을 검색하여 벡터에 담는다.

    # protected:  (we are all consenting adults here)
    def EndDrag(self, point) -> None: ...  #/< 드래그가 끝날때 호출된다
    def GetItemByName(self, szItemName) -> "HTREEITEM": ...  #/< 아이템의 이름으로 포인터를 찾는다.

    # protected:  (we are all consenting adults here)
    self.m_pImageList: "CImageList" = None  #/< 트리컨트롤에 사용되는 이미지 리스트
    self.m_hSelectedItem: "HTREEITEM" = None  #/< 현재 선택된 아이템
    self.m_hCurItem: "HTREEITEM" = None  #/< 드래그에 사용되는 아이템
    self.m_hDragItem: "HTREEITEM" = None  #/< 드래그에 사용되는 아이템
    self.m_bDrag: "BOOL" = None  #/< 드래그에 사용될 플래그
    self.m_pParentView: "CPagePC" = None  #/< 트리를 가지고 있는 부모 뷰
    self.m_sPrevScriptName: "CString" = None  #/< 이전 스크립트명. 파일이름 변경시 필요하다


    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnContextMenu(self, pWnd, point) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnMenuAddFolder(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnMenuAddScript(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnTvnItemexpanding(self, pNMHDR, pResult) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    def OnMenuNewScript(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnMenuLoadScript(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnMenuDeleteFolder(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnMenuDeleteScript(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnTvnBegindrag(self, pNMHDR, pResult) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnMenuRenameFolder(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnTvnEndlabeledit(self, pNMHDR, pResult) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnMenuScriptSave(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnUpdateMenuScriptSave(self, pCmdUI) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnMenuScriptSaveas(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnMenuScriptRename(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnTvnBeginlabeledit(self, pNMHDR, pResult) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...

# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/TreeItemPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/TreeItemPane.h` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from MTItem import *  # noqa: F403 (it is fine)
from afxcmn import *  # noqa: F403 (it is fine)
from ExTreeCtrl import *  # noqa: F403 (it is fine)

TREE_ITEM_FILE_NAME = "TreeItem.XML"
ITEM_PROPERTY_LIST_FILE_NAME = "ItemPropertyList.XML"

VMTItem = list

# CTreeItemPane form view

class CTreeItemPane(CResizeFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # protected constructor used by dynamic creation
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum2096(IntEnum):
        IDD = IDD_TREEITEMPANE
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CTreeItemPane":
        return m_pInstance

    def SetItem(self, pItem) -> None: ...
    def OnDataChanged(self) -> None: ...  #/< 데이터가 변경되었음을 알린다.
    def OnShowSaveForChanges(self) -> None: ...  #/< 종료하기전에 변경된것을 저장할것인지 물어본다.
    def FillFromData(self) -> None: ...  #/< lists the unpacked and packed models when the saved tree is empty
    def GetScriptTree(self) -> "CTreeCtrl":  #/< the list of the scripts, for the model search
        return m_treeScript


    # protected:  (we are all consenting adults here)
    def UpdateResFolder(self, pTreeCtrl, pstr, hItemParent, bFile) -> None: ...  #/< 리소스 폴더 내용을 트리에 설정한다.
    def OnSaveScript(self, hItem) -> "RwBool": ...  #/< 아이템의 스크립트를 저장한다.
    def OnSavePropertyList(self) -> None: ...  #/< Property 리스트 파일을 저장한다.

    # public:  (we are all consenting adults here)
    self.m_treeScript: "CExTreeCtrl" = None
    self.m_treeRes: "CExTreeCtrl" = None

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CTreeItemPane" = None

    self.m_strResPath: "CString" = None  #/< 리소스 파일의 Root 경로
    self.m_strScriptPath: "CString" = None  #/< 스크립트 파일들이 저장될 경로
    self.m_strTreeXMLPath: "CString" = None  #/< Tree 파일이 저장될 경로
    self.m_vFilePath: "VWChar" = None
    self.m_strPrevFileName: "CString" = None  #/< 파일명 변경시에 사용하는 변수

    self.m_pImageList: "CImageList" = None  #/< 트리에 사용할 이미지 리스트
    self.m_itemResRoot: "HTREEITEM" = None  #/< 리소스 트리 Root Item
    self.m_itemScriptRoot: "HTREEITEM" = None  #/< Script 트리 Root Item

    #VMTItem       m_vMTItem;                                ///< MTItem 객체 리스트 (리소스 뷰에서 생성된 데이터만 담는다)
    self.m_pItem: "CMTItem" = None  #/< 현재 사용되고 있는 MTItem 객체

    # public:  (we are all consenting adults here)
    def OnInitialUpdate(self) -> None: ...
    def OnSetFocus(self, pOldWnd) -> "afx_msg void": ...
    def OnTvnSelchangedTreeResource(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnNMRclickTreeResource(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnItemresourceExporttoscript(self) -> "afx_msg void": ...
    def OnTvnSelchangedTreeScript(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnDestroy(self) -> "afx_msg void": ...
    def OnNMRclickTreeScript(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnItemfolderNewfolder(self) -> "afx_msg void": ...
    def OnItemfolderDelete(self) -> "afx_msg void": ...
    def OnItemfolderImportscript(self) -> "afx_msg void": ...
    def OnItemfolderRename(self) -> "afx_msg void": ...
    def OnItemfolderSavetree(self) -> "afx_msg void": ...
    def OnItemscriptDelete(self) -> "afx_msg void": ...
    def OnItemscriptRename(self) -> "afx_msg void": ...
    def OnItemscriptSave(self) -> "afx_msg void": ...
    def OnItemscriptSaveas(self) -> "afx_msg void": ...
    def OnItemscriptSaveall(self) -> "afx_msg void": ...
    def OnItemscriptOverwriteall(self) -> "afx_msg void": ...
    def OnTvnEndlabeleditTreeScript(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnTvnBegindragTreeScript(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnTvnBeginlabeleditTreeScript(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnTvnDeleteitemTreeScript(self, pNMHDR, pResult) -> "afx_msg void": ...

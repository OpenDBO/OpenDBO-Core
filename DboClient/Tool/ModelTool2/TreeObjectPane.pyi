# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/TreeObjectPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/TreeObjectPane.h` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)
from ExTreeCtrl import *  # noqa: F403 (it is fine)


SAVE_FILE_NAME = "TreeObject.XML"
OBJECT_PROPERTY_LIST_FILE_NAME = "ObjectPropertyList.XML"

# CTreeObjectPane form view


VMTObject = list

class CTreeObjectPane(CResizeFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # protected constructor used by dynamic creation
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum3595(IntEnum):
        IDD = IDD_TREEOBJECTPANE
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CTreeObjectPane":
        return m_pInstance

    def SetObject(self, pObject) -> None: ...
    def OnDataChanged(self) -> None: ...  #/< 데이터가 변경되었음을 알린다.
    def OnShowSaveForChanges(self) -> None: ...  #/< 종료하기전에 변경된것을 저장할것인지 물어본다.
    def FillFromData(self) -> None: ...  #/< lists the unpacked and packed models when the saved tree is empty
    def GetScriptTree(self) -> "CTreeCtrl":  #/< the list of the scripts, for the model search
        return m_treeScript

    # protected:  (we are all consenting adults here)
    def UpdateResFolder(self, pTreeCtrl, pstr, hItemParent, bFile) -> None: ...  #/< 리소스 폴더 내용을 트리에 설정한다.
    def OnSaveScript(self, hItem) -> "RwBool": ...  #/< 아이템의 스크립트를 저장한다.
    def OnSavePropertyList(self) -> None: ...  #/< Property List 파일을 저장한다

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CTreeObjectPane" = None

    self.m_strObjectPath: "CString" = None  #/< 오브젝트 리소스 폴더의 루트 패스
    self.m_strScriptPath: "CString" = None  #/< 스크립트가 저장될 폴더
    self.m_strTreeXMLPath: "CString" = None  #/< TreeXml이 저장될 폴더
    self.m_pImageList: "CImageList" = None  #/< 트리에 사용할 이미지 리스트

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    def DECLARE_MESSAGE_MAP(self):
        self.m_treeScript: "CExTreeCtrl" = None
    self.m_treeRes: "CExTreeCtrl" = None
    self.m_itemResRoot: "HTREEITEM" = None
    self.m_itemScriptRoot: "HTREEITEM" = None
    self.m_vFilePath: "VWChar" = None
    self.m_vMTObject: "VMTObject" = None
    self.m_pObject: "CMTObject" = None  #/< 현재 작업하고 있는 Object 객체
    self.m_strPrevFileName: "CString" = None  #/< 파일명 변경시에 사용하는 변수

    # public:  (we are all consenting adults here)
    def OnInitialUpdate(self) -> None: ...
    def OnNMRclickTreeResource(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnObjectresourceExporttoscript(self) -> "afx_msg void": ...
    def OnTvnSelchangedTreeResource(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnTvnSelchangedTreeScript(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnSetFocus(self, pOldWnd) -> "afx_msg void": ...
    def OnNMRclickTreeScript(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnObjectfolderNewfolder(self) -> "afx_msg void": ...
    def OnTvnEndlabeleditTreeScript(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnObjectfolderRename(self) -> "afx_msg void": ...
    def OnObjectfolderDelete(self) -> "afx_msg void": ...
    def OnObjectfolderImportscript(self) -> "afx_msg void": ...
    def OnObjectscriptRename(self) -> "afx_msg void": ...
    def OnObjectscriptDelete(self) -> "afx_msg void": ...
    def OnDestroy(self) -> "afx_msg void": ...

    def OnObjectscriptSave(self) -> "afx_msg void": ...
    def OnObjectscriptSaveas(self) -> "afx_msg void": ...
    def OnObjectscriptSaveall(self) -> "afx_msg void": ...
    def OnObjectfolderSavetree(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnTvnDeleteitemTreeScript(self, pNMHDR, pResult) -> "afx_msg void": ...

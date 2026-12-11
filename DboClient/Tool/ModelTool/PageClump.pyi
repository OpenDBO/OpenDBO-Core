# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/PageClump.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool/PageClump.h` (91 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)
from Resource import *  # noqa: F403 (it is fine)
from ColorButton import *  # noqa: F403 (it is fine)

from ColorButton import *  # noqa: F403 (it is fine)
from togglebutton2 import *  # noqa: F403 (it is fine)


# CPageClump dialog

class CPageClump(CPropertyPage):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CPageClump":
        return m_pInstance

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CPageClump" = None

    # Dialog Data
    class AnonymousEnum3697(IntEnum):
        IDD = IDD_PAGECLUMP


    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def SetMultiTextureInfo(self, chTextureName, iWidth, uiHeight) -> None: ...  #/< MultiTexture 정보를 설정한다.

    # protected:  (we are all consenting adults here)
    self.m_strLoadFileName: "CString" = None  #/< Load한 파일명
    self.m_strLoadFilePath: "CString" = None  #/< Load한 파일의 Full Path

    # public:  (we are all consenting adults here)
    def OnBnClickedButton1(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    self.strEditClumpName: "CString" = None
    # public:  (we are all consenting adults here)
    def OnLbnSelchangeListAtomic(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    self.m_listBoxAtomic: "CListBox" = None
    # public:  (we are all consenting adults here)
    def OnBnClickedBtDelete(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedBtClumpSave(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedBtColor(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)

    # public:  (we are all consenting adults here)
    def OnBnClickedBtMaterialAdd(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedBtMaterialDel(self) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    self.m_btColor: "CColorButton" = None
    # public:  (we are all consenting adults here)
    def OnBnClickedButton3(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnLbnSelchangeListMaterial(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    self.m_listBoxAttr: "CListBox" = None
    self.m_listBoxMaterial: "CListBox" = None
    self.m_editTextureName: "CEdit" = None
    self.m_editTextureSize: "CEdit" = None
    self.m_btTextureAdd: "CButton" = None
    self.m_btTextureDelete: "CButton" = None
    self.m_cbAlphaTest: "CButton" = None
    # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def OnBnClickedRadio2side(self) -> "afx_msg void": ...
    def OnBnClickedCheckAlpha(self) -> "afx_msg void": ...
    def OnSetActive(self) -> "BOOL": ...
    def OnKillActive(self) -> "BOOL": ...
    # protected:  (we are all consenting adults here)
    self.m_cb2Side: "CButton" = None
    self.m_cb2SideEdge: "CButton" = None
    # public:  (we are all consenting adults here)
    def OnBnClickedCk2side(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedCk2sideEdge(self) -> "afx_msg void": ...

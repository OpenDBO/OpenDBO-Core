# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/MaterialPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/MaterialPane.h` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)
from MTCharacterInfo import *  # noqa: F403 (it is fine)



# CMaterialPane form view

class CMaterialPane(CResizeFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # protected constructor used by dynamic creation
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum7(IntEnum):
        IDD = IDD_MATERIALPANE
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif
    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CMaterialPane":
        return m_pInstance

    def SetClump(self, pMTClump) -> None: ...
    def SetEnable(self, bEnable) -> None: ...

    # protected:  (we are all consenting adults here)
    def OnDataUpdate(self) -> None: ...
    def OnDisplayMaterialInfo(self, szMaterialName) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CMaterialPane" = None

    self.m_pMTClump: "CMTClump" = None  #/< 사용되는 Clump 객체


    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitialUpdate(self) -> None: ...
    # protected:  (we are all consenting adults here)
    self.m_listBoxMaterial: "CListBox" = None
    self.m_editTextureName: "CEdit" = None
    self.m_editTextureSize: "CEdit" = None
    self.m_btTextureAdd: "CButton" = None
    self.m_btTextureDelete: "CButton" = None
    # public:  (we are all consenting adults here)
    def OnLbnSelchangeListMaterial(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedBtMaterialAdd(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedBtMaterialDel(self) -> "afx_msg void": ...

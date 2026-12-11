# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/ItemViewPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/ItemViewPane.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)
from MTCharacter import *  # noqa: F403 (it is fine)
from MTItem import *  # noqa: F403 (it is fine)
from ExTreeCtrl import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)

# CItemViewPane form view

class CItemViewPane(CResizeFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # protected constructor used by dynamic creation
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum4425(IntEnum):
        IDD = IDD_ITEMVIEWPANE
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
    def GetInstance(self) -> "CItemViewPane":
        return m_pInstance

    def SetCharacter(self, pCharacter) -> None: ...  #/< Edit할 캐릭터를 설정한다.

    # protected:  (we are all consenting adults here)
    def UpdateTree(self) -> None: ...  #/< Tree의 내용을 Update한다.
    def EquipItem(self, hItem) -> None: ...  #/< Item을 착용한다.

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CItemViewPane" = None
    self.m_treeItem: "CExTreeCtrl" = None
    self.m_pImageList: "CImageList" = None  #/< 트리에 사용할 이미지 리스트
    self.m_pCharacter: "CMTCharacter" = None  #/< 현재 Edit할 캐릭터 객체

    list m_vAttachItem  #/< Attach된 Item들의 vector

    self.m_colorSelect: "COLORREF" = None
    self.m_colorNon: "COLORREF" = None

    # public:  (we are all consenting adults here)
    def OnInitialUpdate(self) -> None: ...
    def OnShowWindow(self, bShow, nStatus) -> "afx_msg void": ...
    def OnTvnSelchangedTreeItem(self, pNMHDR, pResult) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedCheckItem(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    self.m_ckItemView: "CButton" = None

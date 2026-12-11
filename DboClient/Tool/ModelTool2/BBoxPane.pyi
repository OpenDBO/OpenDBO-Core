# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/BBoxPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/BBoxPane.h` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from PropertyGridItems import *  # noqa: F403 (it is fine)


# CBBoxPane form view

class CBBoxPane(CResizeFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    class EIdAnimBBox(IntEnum):
        ID_BBOX_WIDHT = auto()
        ID_BBOX_HEIGHT = auto()
        ID_BBOX_DEPTH = auto()

    # protected:  (we are all consenting adults here)
    def __init__(self): ...  # protected constructor used by dynamic creation
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum2212(IntEnum):
        IDD = IDD_BBOXPANE
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CBBoxPane":
        return m_pInstance

    def SetModel(self, pCharacter) -> None: ...

    # protected:  (we are all consenting adults here)
    def OnChangeWidth(self) -> None: ...
    def OnChangeHeight(self) -> None: ...
    def OnChangeDepth(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CBBoxPane" = None

    self.m_pCharacter: "CMTCharacter" = None
    self.m_pCharProperty: "CNtlPLCharacterProperty" = None

    self.m_property: "CPropertyGrid" = None
    self.m_pCatAnimBBox: "CPropertyGridItem" = None
    self.m_pItemWidth: "CCustomItemSpin" = None
    self.m_pItemHeight: "CCustomItemSpin" = None
    self.m_pItemDepth: "CCustomItemSpin" = None

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support
    def OnGridNotify(self, arg1, arg2) -> "afx_msg LRESULT": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitialUpdate(self) -> None: ...

# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/DummyModelPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/DummyModelPane.h` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)
from afxcmn import *  # noqa: F403 (it is fine)



# CDummyModelPane form view

class CDummyModelPane(CResizeFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # protected constructor used by dynamic creation
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum9006(IntEnum):
        IDD = IDD_DUMMYMODELPANE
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
        # protected:  (we are all consenting adults here)
    self.m_pCharacter: "CMTCharacter" = None  #/< 사용할 캐릭터 객체 (하나만 생성해서 사용한다)
    self.m_fSensitive: "RwReal" = None  #/< 모델이동시의 변경수치

    def PlaceModel(self) -> None: ...  #/< at the X and Z of the edit boxes, from the foot of the edited model

    self.m_edClumpName: "CMFCEditBrowseCtrl" = None
    self.m_ckVisible: "CButton" = None
    self.m_edPosX: "CEdit" = None
    self.m_edPosY: "CEdit" = None
    self.m_spPosX: "CSpinButtonCtrl" = None
    self.m_spPosZ: "CSpinButtonCtrl" = None

    # public:  (we are all consenting adults here)
    def OnInitialUpdate(self) -> None: ...
    # public:  (we are all consenting adults here)
    def OnEnChangeEditFilename(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedCheckVisible(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnEnChangeEditPosx(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnEnChangeEditPosy(self) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    def OnDeltaposSpin1(self, pNMHDR, pResult) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnDeltaposSpin2(self, pNMHDR, pResult) -> "afx_msg void": ...

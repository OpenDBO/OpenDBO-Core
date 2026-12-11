# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/ResourceAttributeDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/ResourceAttributeDlg.h` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from Control.PropTree import *  # noqa: F403 (it is fine)
from GUIEditorDoc import *  # noqa: F403 (it is fine)

# CResourceAttributeDlg 대화 상자입니다.

class CResourceAttributeDlg(CDialog):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum7908(IntEnum):
        IDD = IDD_RESOURCEATTRIBUTEDLG

    class PROPERTY_ID(IntEnum):
        PROPERTY_NONE = 0

        PROPERTY_CAPTION = auto()
        PROPERTY_RESOURCENAME = auto()
        PROPERTY_HANDLE = auto()
        PROPERTY_FILENAME = auto()

    # public:  (we are all consenting adults here)
    def SetBlank(self) -> None: ...
    def SetFileName(self, szFileName) -> None: ...
    def FillResourceProperty(self, pResourceData) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_PropertyTree: "CPropTree" = None
    self.m_bInitialized: "BOOL" = None

    # protected:  (we are all consenting adults here)
    # Internal Function
    def InitProperty(self) -> None: ...  # 항목 설정.

    def AddCaptionToList(self) -> None: ...  # List 표기
    def AddData(self) -> None: ...  # Data를 리스트에 추가.
    def InputData(self, pResourceData, bFix=False) -> "BOOL": ...  # 데이터 입력.
    def InputCheck(self, pResourceData, bFIX=False) -> "BOOL": ...  # 데이터 체크.

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnBnClickedAddResourlist(self) -> "afx_msg void": ...
    # protected:  (we are all consenting adults here)

    # public:  (we are all consenting adults here)
    def OnBnClickedFixResourcelist(self) -> "afx_msg void": ...

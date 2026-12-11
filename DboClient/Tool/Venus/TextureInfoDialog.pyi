# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/TextureInfoDialog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/TextureInfoDialog.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)


# CTextureInfoDialog 대화 상자입니다.
from rwcore import *  # noqa: F403 (it is fine)

from VenusImage import *  # noqa: F403 (it is fine)

class CTextureInfoDialog(CDialog):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    def CreateBitmap(self, strPathName) -> None: ...

    # public:  (we are all consenting adults here)
    self.m_Initialized: "BOOL" = None

    self.m_Image: "CVenusImage" = None

    # 대화 상자 데이터입니다.
    class AnonymousEnum3535(IntEnum):
        IDD = IDD_TEXTURE_INFO

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    self.m_TextureScreen: "CStatic" = None
    def OnInitDialog(self) -> "BOOL": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnPaint(self) -> "afx_msg void": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    self.m_nTextureWidth: "int" = None
    self.m_nTextureHeight: "int" = None

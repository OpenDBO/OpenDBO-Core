# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/LeftTreeView.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool/LeftTreeView.h` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)

from LeftPropSheet import *  # noqa: F403 (it is fine)
from PagePC import *  # noqa: F403 (it is fine)
from PageNPC import *  # noqa: F403 (it is fine)
from PageMob import *  # noqa: F403 (it is fine)
from PageItem import *  # noqa: F403 (it is fine)
from PageGround import *  # noqa: F403 (it is fine)
from PageCLump import *  # noqa: F403 (it is fine)


# CLeftTreeView form view

class CLeftTreeView(CFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # protected constructor used by dynamic creation
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum9472(IntEnum):
        IDD = IDD_LEFTTREEVIEW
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
    def Create(self, lpszClassName, lpszWindowName, dwStyle, rect, pParentWnd, nID, pContext=None) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    def OnInitialUpdate(self) -> None: ...

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CLeftTreeView":
        return m_pInstance
    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CLeftTreeView" = None
    # public:  (we are all consenting adults here)
    self.m_propSheet: "CLeftPropSheet" = None  #/< Property Sheet 객체
    self.m_pagePC: "CPagePC" = None  #/< PC Property Page 객체
    self.m_pageNPC: "CPageNPC" = None  #/< NPC Property Page 객체
    self.m_pageMob: "CPageMob" = None  #/< Mob Property Page 객체
    self.m_pageItem: "CPageItem" = None  #/< Item Property Page 객체
    self.m_pageGround: "CPageGround" = None  #/< Ground Property Page 객체
    self.m_pageClump: "CPageClump" = None  #/< Clump Property Page 객체

    # public:  (we are all consenting adults here)
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...

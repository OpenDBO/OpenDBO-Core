# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/ModelTool2.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/ModelTool2.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ModelTool2.h : main header file for the ModelTool2 application
#
# pragma once: Python only imports a module once, so this is now a feature

# #ifndef __AFXWIN_H__  (preprocessor? i barely know her)
# #error "include 'stdafx.h' before including this file for PCH"
# #endif

from resource.h_______.._main_symbols import *  # noqa: F403 (it is fine)

from ModelToolApplication import *  # noqa: F403 (it is fine)
from GDIPlusDBuffer import *  # noqa: F403 (it is fine)
# CModelTool2App:
# See ModelTool2.cpp for the implementation of this class
#

class CModelTool2App(CWinAppEx):
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # public:  (we are all consenting adults here)
    self.m_ModelToolApplication: "CModelToolApplication" = None
    self.m_gdiplusToken: "ULONG_PTR" = None

    # Overrides
    # public:  (we are all consenting adults here)
    def InitInstance(self) -> "BOOL": ...

    # Implementation
    def OnAppAbout(self) -> "afx_msg void": ...
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnIdle(self, lCount) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    def ExitInstance(self) -> "int": ...
    # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...

theApp: "CModelTool2App" = None

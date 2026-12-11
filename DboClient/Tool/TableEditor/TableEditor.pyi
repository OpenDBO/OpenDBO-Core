# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/TableEditor.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TableEditor/TableEditor.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# TableEditor.h : main header file for the TableEditor application
#
# pragma once: Python only imports a module once, so this is now a feature

# #ifndef __AFXWIN_H__  (preprocessor? i barely know her)
# #error "include 'pch.h' before including this file for PCH"
# #endif

from resource.h_______.._main_symbols import *  # noqa: F403 (it is fine)


# CTableEditorApp:
# See TableEditor.cpp for the implementation of this class
#

class CTableEditorApp(CWinAppEx):
    # public:  (we are all consenting adults here)
    def __init__(self): ...


    # Overrides
    # public:  (we are all consenting adults here)
    def InitInstance(self) -> "BOOL": ...
    def ExitInstance(self) -> "int": ...

    # Implementation
    self.m_bHiColorIcons: "BOOL" = None

    def PreLoadState(self) -> None: ...
    def LoadCustomState(self) -> None: ...
    def SaveCustomState(self) -> None: ...

    def OnAppAbout(self) -> "afx_msg void": ...
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    theApp: "CTableEditorApp" = None

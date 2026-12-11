# -*- coding: utf-8 -*-
"""
DboClient/Tool/PackEditor/PackEditor.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/PackEditor/PackEditor.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PackEditor.h : main header file for the PROJECT_NAME application
#

# pragma once: Python only imports a module once, so this is now a feature

# #ifndef __AFXWIN_H__  (preprocessor? i barely know her)
# #error "include 'stdafx.h' before including this file for PCH"
# #endif

from resource.h__.._main_symbols import *  # noqa: F403 (it is fine)


# CPackEditorApp:
# See PackEditor.cpp for the implementation of this class
#

class CPackEditorApp(CWinApp):
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Overrides
    # public:  (we are all consenting adults here)
    def InitInstance(self) -> "BOOL": ...

    # Implementation

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    theApp: "CPackEditorApp" = None

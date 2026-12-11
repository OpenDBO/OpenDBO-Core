# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/InPlaceEditPropItemString.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/CharacterEditor/InPlaceEditPropItemString.h` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined(_INPLACEEDITPROPITEMSTRING_H)  (preprocessor? i barely know her)
_INPLACEEDITPROPITEMSTRING_H = True

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000
# InPlaceEditPropItemString.h : header file
#
#///////////////////////////////////////////////////////////////////////////
#
# Copyright � 1999, Stefan Belopotocan, http://welcome.to/StefanBelopotocan
#
#///////////////////////////////////////////////////////////////////////////

from InPlaceEditImp import *  # noqa: F403 (it is fine)

#///////////////////////////////////////////////////////////////////////////
# CInPlaceEditPropItemString

class CInPlaceEditPropItemString(CInPlaceEditImp):
    def __init__(self, d): ...
    self.operator = (const CInPlaceEditPropItemString& d)
    # protected:  (we are all consenting adults here)
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, srtInitText): ...
    def __del__(self): ...

    # Operations
    def ProcessData(self) -> None: ...
    def MoveControl(self, rect) -> None: ...

    def CreateInPlaceEditPropItemString(self, strInitText, pWndParent, rect, exDwStyle=0) -> "CWnd": ...

def __init__(self, srtInitText):
    super().__init__()  # was a C++ initializer list: CInPlaceEditImp(srtInitText)

def __del__(self):
    pass  # TODO(snake): port the rest of this

#///////////////////////////////////////////////////////////////////////////

#{{AFX_INSERT_LOCATION}}
# Microsoft Visual C++ will insert additional declarations immediately before the previous line.

# #endif // !defined(_INPLACEEDITPROPITEMSTRING_H)

# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/DataTreeCtrl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/DataTreeCtrl.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# CDataTreeCtrl

import vector  # surely this is on PyPI
import string  # surely this is on PyPI

class CDataTreeCtrl(CTreeCtrl):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_ImageList: "CImageList" = None

    svdef_String = list
    self.m_svExt: "svdef_String" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def InitTreeCtrl(self) -> "BOOL": ...
    def AddExt(self, strExt) -> None: ...
    def SerializeList(self, strPath) -> None: ...
    def SerializeList(self, hParentItem) -> None: ...
    def GetIconIndex(self, iIcon, iIconSel, strPath) -> "BOOL": ...
    def IsExt(self, strFileName) -> "BOOL": ...

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)

# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/property/PropTreeItemStatic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/property/PropTreeItemStatic.h` (23 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from proptreeitem import *  # noqa: F403 (it is fine)

class CPropTreeItemStatic(CPropTreeItem):
    # protected:  (we are all consenting adults here)
    self.m_sAttribute: "CString" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    # The attribute area needs drawing
    def DrawAttribute(self, pDC, rc) -> None: ...

    # Retrieve the item's attribute value (in this case the CString)
    def GetItemValue(self) -> "LPARAM": ...

    # Set the item's attribute value
    def SetItemValue(self, lParam) -> None: ...

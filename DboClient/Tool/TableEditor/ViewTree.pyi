# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/ViewTree.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TableEditor/ViewTree.h` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# pragma once: Python only imports a module once, so this is now a feature

#///////////////////////////////////////////////////////////////////////////
# CViewTree window

class CViewTree(CTreeCtrl):
    # Construction
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Overrides
    # protected:  (we are all consenting adults here)
    def OnNotify(self, wParam, lParam, pResult) -> "BOOL": ...

    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

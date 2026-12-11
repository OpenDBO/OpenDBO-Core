# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/ColorButton.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool/ColorButton.h` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# CColorButton

class CColorButton(CButton):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_Color: "COLORREF" = None

    # public:  (we are all consenting adults here)
    def SetColor(self, r, g, b) -> None: ...

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def DrawItem(self, lpDrawItemStruct) -> None: ...

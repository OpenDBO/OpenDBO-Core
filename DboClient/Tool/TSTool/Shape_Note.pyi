# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Shape_Note.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/Shape_Note.h` (70 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Shape import *  # noqa: F403 (it is fine)


CTSDoc = object  # forward declaration (python: "what is a forward declaration")
CTSView = object  # forward declaration (python: "what is a forward declaration")


#////////////////////////////////////////////////////////////////////////
#
#	CShape_Note
#
#////////////////////////////////////////////////////////////////////////


class CShape_Note(CShape):
    def DECLARE_SERIAL(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Member variables
        # protected:  (we are all consenting adults here)
    self.m_strNote: "CString" = None

    self.m_nWidth: "int" = None
    self.m_nHeight: "int" = None
    self.m_nCornerWidth: "int" = None
    self.m_nCornerHeight: "int" = None

    self.m_pTextFont: "CFont" = None
    self.m_TextColor: "COLORREF" = None
    self.m_FillColor: "COLORREF" = None
    self.m_LineColor: "COLORREF" = None
    self.m_ShadowColor: "COLORREF" = None

    # Constructions and Destructions
    # protected:  (we are all consenting adults here)
    def __init__(self):
        SetupTheme()

    # public:  (we are all consenting adults here)
    def __init__(self, point): ...
    def __del__(self):
        return

    # Methods
    # public:  (we are all consenting adults here)
    def GetBoundBox(self) -> "CRect": ...

    def GetHandlesCount(self) -> "int":
        return 4
    def GetHandlePoint(self, handle) -> "CPoint": ...

    def Intersects(self, rect) -> "bool": ...

    def Activate(self, point) -> None: ...

    def Drag(self, point) -> None: ...

    def Render(self, pDC) -> None: ...
    def RenderTracker(self, pDC) -> None: ...

    def Serialize(self, ar) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    def SetupTheme(self) -> None: ...

    def GetTextRect(self) -> "CRect": ...
    def EditText(self) -> None: ...

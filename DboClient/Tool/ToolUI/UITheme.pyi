# -*- coding: utf-8 -*-
"""
DboClient/Tool/ToolUI/UITheme.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ToolUI/UITheme.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

#
# \ingroup ToolUI
# \brief Light or dark look of the panes and their controls
#
# The frame, menus, toolbars and pane captions come from the MFC visual manager. This draws what
# it leaves to Windows: the pane backgrounds, their controls (with the Windows dark control themes)
# and the title bar.
class UITheme:  # namespace (namespaces are just classes if you squint)
    #/ the colors of the frame, bars, menus, captions and tabs (drawn by CToolVisualManager)
    @dataclass  # was a struct
    class SPalette:
        self.clrBar: "COLORREF" = None  #/< menu bar, toolbars, tab strips, dock site
        self.clrBack: "COLORREF" = None  #/< pane background, active tab
        self.clrField: "COLORREF" = None  #/< edits, lists, trees, property grid
        self.clrMenu: "COLORREF" = None  #/< popup menus
        self.clrMenuBorder: "COLORREF" = None
        self.clrHover: "COLORREF" = None  #/< hot button or menu item
        self.clrPressed: "COLORREF" = None
        self.clrChecked: "COLORREF" = None  #/< toolbar button that is on
        self.clrAccent: "COLORREF" = None  #/< active caption, status bar, active tab line
        self.clrAccentHover: "COLORREF" = None
        self.clrText: "COLORREF" = None
        self.clrTextDim: "COLORREF" = None  #/< inactive captions and tabs
        self.clrTextDisabled: "COLORREF" = None
        self.clrBorder: "COLORREF" = None  #/< separators and frames
        self.clrCaption: "COLORREF" = None  #/< inactive pane caption
        self.clrGroup: "COLORREF" = None  #/< property grid groups

    def IsDark() -> "BOOL": ...
    def SetDark(bDark) -> None: ...
    def GetPalette() -> "SPalette": ...

    def GetBackColor() -> "COLORREF": ...  #/< pane background
    def GetFieldColor() -> "COLORREF": ...  #/< edits, lists and trees
    def GetTextColor() -> "COLORREF": ...
    def GetAccentColor() -> "COLORREF": ...  #/< highlighted tree items

    #/ themes every window of the tool and its controls for the current look, then redraws them
    def ApplyToAllWindows() -> None: ...
    #/ themes the window and every control under it
    def ApplyToWindow(hWnd) -> None: ...

    #/ answer of a pane to WM_CTLCOLOR, NULL keeps the default colors
    def CtlColor(pDC, pWnd, nCtlColor) -> "HBRUSH": ...
    #/ fills the background of a pane, FALSE when the default one is wanted
    def EraseBackground(pWnd, pDC) -> "BOOL": ...
    #/ NM_CUSTOMDRAW of a check box or radio in the dark look: glyph and text drawn here, TRUE when handled
    def DrawButton(pNMHDR, pResult) -> "BOOL": ...

# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/ActionBar.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TableEditor/ActionBar.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from FlatButton import *  # noqa: F403 (it is fine)

# Replaces the traditional CMFCMenuBar + dropdown "File" menu with a
# flat top bar: app name on the left, the 4 real actions (Load/Save RDF,
# Load/Save XML) as flat buttons on the right. The old menu's Edit/Help
# popups were unused MFC-wizard boilerplate (Undo/Cut/Copy/Paste/About
# wired to nothing this tool actually does) -- dropped along with it.
class CActionBar(CWnd):
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    def Create(self, pParentWnd, nID) -> "BOOL": ...

    def AdjustLayout(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_btnLoadRdf: "CFlatButton" = None
    self.m_btnSaveRdf: "CFlatButton" = None
    self.m_btnLoadXml: "CFlatButton" = None
    self.m_btnSaveXml: "CFlatButton" = None

    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnPaint(self) -> "afx_msg void": ...
    def OnLoadRdf(self) -> "afx_msg void": ...
    def OnSaveRdf(self) -> "afx_msg void": ...
    def OnLoadXml(self) -> "afx_msg void": ...
    def OnSaveXml(self) -> "afx_msg void": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

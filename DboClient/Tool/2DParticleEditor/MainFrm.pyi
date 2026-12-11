# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/MainFrm.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/2DParticleEditor/MainFrm.h` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MainFrm.h : interface of the CMainFrame class
#

# pragma once: Python only imports a module once, so this is now a feature

# Panes
from SystemPane import *  # noqa: F403 (it is fine)
from InfomationPane import *  # noqa: F403 (it is fine)
from AttributePane import *  # noqa: F403 (it is fine)
from PropertiesPane import *  # noqa: F403 (it is fine)
from ViewDockPane import *  # noqa: F403 (it is fine)

class CMainFrame(CFrameWndEx):

    # protected:  (we are all consenting adults here)  # create from serialization only
    def __init__(self): ...
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Overrides
        # public:  (we are all consenting adults here)
    def PreCreateWindow(self, cs) -> "BOOL": ...

    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self): ...
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    def Dump(self, dc) -> None: ...
    # #endif

    # protected:  (we are all consenting adults here)
    def CreatePanes(self) -> "BOOL": ...
    def DockPanes(self) -> None: ...
    def ApplyTheme(self, nThemeID) -> None: ...

    # protected:  (we are all consenting adults here)  # control bar embedded members
    self.m_wndMenuBar: "CMFCMenuBar" = None
    self.m_wndToolBar: "CMFCToolBar" = None
    self.m_wndStatusBar: "CMFCStatusBar" = None

    self.m_wndPaneInfomation: "CViewDockPane" = None  #/< mouse and resolution
    self.m_wndPaneSystem: "CViewDockPane" = None  #/< background picture
    self.m_AttrPane: "CAttributePane" = None  #/< particle groups and particles
    self.m_PropertisPane: "CPropertiesPane" = None  #/< the properties of the selected particle

    self.m_nThemeID: "UINT" = None  #/< ID_VIEW_THEME_* in use

    # public:  (we are all consenting adults here)
    def GetPropertiesPane(self) -> "CPropertiesPane":
        return &m_PropertisPane
    def GetAttributePane(self) -> "CAttributePane":
        return &m_AttrPane

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # Generated message map functions
        # protected:  (we are all consenting adults here)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnViewTheme(self, nID) -> "afx_msg void": ...
    def OnUpdateViewTheme(self, pCmdUI) -> "afx_msg void": ...

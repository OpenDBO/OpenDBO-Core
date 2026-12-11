# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/MainFrm.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/MainFrm.h` (149 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MainFrm.h : interface of the CMainFrame class
#

# pragma once: Python only imports a module once, so this is now a feature

# core
from NtlMath import *  # noqa: F403 (it is fine)

from PaneHost import *  # noqa: F403 (it is fine)
from ObjectPane import *  # noqa: F403 (it is fine)
from WayPointPane import *  # noqa: F403 (it is fine)
from CinematicNodePane import *  # noqa: F403 (it is fine)
from SkillPane import *  # noqa: F403 (it is fine)
from BotPane import *  # noqa: F403 (it is fine)
from PropertyPane import *  # noqa: F403 (it is fine)
from ScriptPane import *  # noqa: F403 (it is fine)
from ControlPane import *  # noqa: F403 (it is fine)
from ActorPane import *  # noqa: F403 (it is fine)


CNtlSLCENode = object  # forward declaration (python: "what is a forward declaration")
CNtlSLTBCrowdController = object  # forward declaration (python: "what is a forward declaration")

CDirectionPane = object  # forward declaration (python: "what is a forward declaration")
CPropertyPane = object  # forward declaration (python: "what is a forward declaration")
CDirectionPropController = object  # forward declaration (python: "what is a forward declaration")
CDirectionPropEffect = object  # forward declaration (python: "what is a forward declaration")
CDirectionPropSound = object  # forward declaration (python: "what is a forward declaration")
CDirectionPropRefreeView = object  # forward declaration (python: "what is a forward declaration")


class CMainFrame(CFrameWndEx):

    # protected:  (we are all consenting adults here)  # create from serialization only
    def __init__(self): ...
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Attributes
        # public:  (we are all consenting adults here)

    # Operations
    # public:  (we are all consenting adults here)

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
    self.m_wndEditMode: "CMFCToolBar" = None
    self.m_wndStatusBar: "CMFCStatusBar" = None

    self.m_hostControl: "CPaneHost" = None
    self.m_hostSpline: "CPaneHost" = None
    self.m_hostSkill: "CPaneHost" = None
    self.m_hostBot: "CPaneHost" = None
    self.m_hostDirection: "CPaneHost" = None
    self.m_hostProperties: "CPaneHost" = None
    self.m_hostScript: "CPaneHost" = None

    self.m_nThemeID: "UINT" = None  #/< ID_VIEW_THEME_* in use

    self.m_ObjectPane: "CObjectPane" = None
    self.m_SkillPane: "CSkillPane" = None
    self.m_BotPane: "CBotPane" = None
    self.m_pDirectionPane: "CDirectionPane" = None
    self.m_ActorPane: "CActorPane" = None
    self.m_ControlPane: "CControlPane" = None
    self.m_ScriptPane: "CScriptPane" = None


    # properties
    self.m_PropertyPane: "CPropertyPane" = None

    self.m_pDirectionController: "CDirectionPropController" = None
    self.m_pDirectionPropEffect: "CDirectionPropEffect" = None
    self.m_pDirectionPropSound: "CDirectionPropSound" = None
    self.m_pDirectionPropRefree: "CDirectionPropRefreeView" = None

    # public:  (we are all consenting adults here)

    def GetObjectPane(self) -> "CObjectPane":
        return &m_ObjectPane
    def GetSkillPane(self) -> "CSkillPane":
        return &m_SkillPane
    def GetBotPane(self) -> "CBotPane":
        return &m_BotPane
    def GetDirectionPane(self) -> "CDirectionPane":
        return m_pDirectionPane
    def GetPropertyPane(self) -> "CPropertyPane":
        return &m_PropertyPane
    def GetActorPane(self) -> "CActorPane":
        return &m_ActorPane
    def GetControlPane(self) -> "CControlPane":
        return &m_ControlPane
    def GetScriptPane(self) -> "CScriptPane":
        return &m_ScriptPane
    def GetDirectionRefreePane(self) -> "CDirectionPropRefreeView":
        return m_pDirectionPropRefree
    def GetDirectionSoundPane(self) -> "CDirectionPropSound":
        return m_pDirectionPropSound

    def OnApplicationCreated(self) -> None: ...  #/< the panes made with the frame take the tables and the lua state of the application

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnDestroy(self) -> "afx_msg void": ...
    def OnSelchangeEditMode(self) -> "afx_msg void": ...
    def OnViewTheme(self, nID) -> "afx_msg void": ...
    def OnUpdateViewTheme(self, pCmdUI) -> "afx_msg void": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnSplinemarkControlline(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnSplinemarkCurveline(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnSplinemarkCurverotateline(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnUpdateSplinemarkControlline(self, pCmdUI) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnUpdateSplinemarkCurveline(self, pCmdUI) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnUpdateSplinemarkCurverotateline(self, pCmdUI) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnRenderviewWorldrenderOnoff(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnUpdateRenderviewWorldrenderOnoff(self, pCmdUI) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnWorldChange(self) -> "afx_msg void": ...
    def OnAvatrRaceClassGender(self) -> "afx_msg void": ...
    def OnAvatarTeleport(self) -> "afx_msg void": ...
    def OnAvatarSpeed(self) -> "afx_msg void": ...
    def OnOptionSound(self) -> "afx_msg void": ...
    def OnSplinemarkCurveCustomdataVisible(self) -> "afx_msg void": ...
    def OnUpdateSplinemarkCurveCustomdataVisible(self, pCmdUI) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    def SetDirectionProperty(self, pController) -> None: ...
    def SetDirectionProperty(self, byNodeType, pNode) -> None: ...
    # public:  (we are all consenting adults here)

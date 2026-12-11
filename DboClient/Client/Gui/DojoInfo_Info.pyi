# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DojoInfo_Info.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DojoInfo_Info.h` (98 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DojoInfo_Info.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2009. 1. 16
# Abstract		:
#
# Desc			: 도장 정보의 정보탭

# pragma once: Python only imports a module once, so this is now a feature

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

# cleint
from SurfaceGui import *  # noqa: F403 (it is fine)
from DojoInfo_Base import *  # noqa: F403 (it is fine)
from Windowby3 import *  # noqa: F403 (it is fine)

sDOJO_INFO = object  # forward declaration (python: "what is a forward declaration")
CGuildNoticeGui = object  # forward declaration (python: "what is a forward declaration")
sDBO_DOJO_NPC_INFO = object  # forward declaration (python: "what is a forward declaration")


class CDojoInfo_Info(CDojoInfo_Base):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self, arg1): ...

    def Create(self, pParent) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def ActiveTab(self, bActive) -> "VOID": ...

    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnMove(self, nX, nY) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...

    def OnPaint(self) -> "VOID": ...

    def SwitchDialog(self, bOpen, uiDojoTableIndex=INVALID_TBLIDX) -> "VOID": ...
    def HandleEvents(self, msg) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def Clear(self) -> "VOID": ...

    def SetDojoInfo(self, pDBO_DOJO_NPC_INFO) -> "VOID": ...

    def ClearNoticeGui(self) -> "VOID": ...

    def OnClicked_TenkaichiPlayerButton(self, pComponent) -> "VOID": ...
    def OnClicked_NoticeButton(self, pComponent) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pParent: "CNtlPLGui" = None

    self.m_slotTenkaichiPlayerButton: "gui.CSlot" = None
    self.m_slotNoticeButton: "gui.CSlot" = None

    self.m_pTenkaichiPlayerButton: "gui.CButton" = None
    self.m_pNoticeButton: "gui.CButton" = None

    self.m_pDojoInfoStaticBar: "gui.CStaticBox" = None
    self.m_pDojoNameStatic: "gui.CStaticBox" = None
    self.m_pDojoLevelStatic: "gui.CStaticBox" = None
    self.m_pDojoAreaNameStatic: "gui.CStaticBox" = None
    self.m_pGuildNameStatic: "gui.CStaticBox" = None
    self.m_pGuildPointStatic: "gui.CStaticBox" = None
    self.m_pPublicPeaceStatic: "gui.CStaticBox" = None
    self.m_pTenkaichiPlayerStatic: "gui.CStaticBox" = None
    self.m_pDojoName: "gui.CStaticBox" = None
    self.m_pDojoLevel: "gui.CStaticBox" = None
    self.m_pDojoAreaName: "gui.CStaticBox" = None
    self.m_pGuildName: "gui.CStaticBox" = None
    self.m_pGuildPoint: "gui.CStaticBox" = None
    self.m_pPublicPeace: "gui.CStaticBox" = None
    self.m_pTenkaichiPlayer: "gui.CStaticBox" = None

    self.m_pNoticeBarStatic: "gui.CStaticBox" = None
    self.m_pNoticeCharName: "gui.CStaticBox" = None

    self.m_pNoticeOutput: "gui.COutputBox" = None

    self.m_pNoticeGui: "CGuildNoticeGui" = None

    self.m_srfDojoInfoBar: "CSurfaceGui" = None
    self.m_srfNotifyBar: "CSurfaceGui" = None

    self.m_NoticeBackground: "CWindowby3" = None

    self.m_uiDojoTableIndex: "RwUInt32" = None

# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ClassExplainGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/ClassExplainGui.h` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: ClassExplainGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2007. 10. 17
# Abstract		:
#
# Desc			: 로비에서 클래스에 대한 설명을 보여준다

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# gui
from gui_button import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from Inputhandler import *  # noqa: F403 (it is fine)

# dbo
from Windowby3 import *  # noqa: F403 (it is fine)


class CClassExplainGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def SetClass(self, byRace) -> "VOID": ...
    def SetPosition(self, iXPos, iYPos) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def OnPaint(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotPaint: "gui.CSlot" = None

    self.m_Background: "CWindowby3" = None  #/< 배경

    self.m_srtClassNameBack: "CSurfaceGui" = None  #/< 클래스 이름 배경

    self.m_pTitleStatic: "gui.CStaticBox" = None
    self.m_pClassName: "gui.CStaticBox" = None  #/< 클래스 이름
    self.m_pExplainHtml: "gui.CHtmlBox" = None  #/< 클래스 설명

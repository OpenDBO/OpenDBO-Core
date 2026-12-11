# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/CharAccountGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/CharAccountGui.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: CharAccountGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2007. 10. 15
# Abstract		:
#
# Desc			: 계정정보를 표시한다

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from Inputhandler import *  # noqa: F403 (it is fine)

# dbo
from Windowby3 import *  # noqa: F403 (it is fine)

class CAccountGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def SetPosition(self, iXPos, iYPos) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def SetServerInfo(self) -> "VOID": ...
    def SetServerState(self, byState, byRate) -> "VOID": ...

    def EnableButtons(self, bEnable) -> "VOID": ...

    def OnClicked_ServerSelectButton(self, pComponent) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotSelectServer: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None

    self.m_Background: "CWindowby3" = None  #/< 배경

    self.m_srtAccountBack: "CSurfaceGui" = None  #/< 계정 정보 배경

    self.m_pTitleStatic: "gui.CStaticBox" = None

    self.m_pServerNameStatic: "gui.CStaticBox" = None  #/< '서버 이름'
    self.m_pServerStateStatic: "gui.CStaticBox" = None  #/< '서버 상태'
    self.m_pServerName: "gui.CStaticBox" = None  #/< 서버 이름
    self.m_pServerState: "gui.CStaticBox" = None  #/< 서버 상태

    self.m_pServerSelectButton: "gui.CButton" = None  #/< 서버 선택 버튼

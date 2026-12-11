# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/CharInfoGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/CharInfoGui.h` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: CharInfoGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2007. 10. 17
# Abstract		:
#
# Desc			: 로비에서 현재 선택된 캐릭터의 정보를 보여준다

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from Inputhandler import *  # noqa: F403 (it is fine)

# dbo
from Windowby3 import *  # noqa: F403 (it is fine)

class CCharacterInfoGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def SetChar(self, byIndex) -> "VOID": ...
    def SetPosition(self, iXPos, iYPos) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def SetReservatedDelInfo(self, byCharIndex) -> "VOID": ...

    def OnPaint(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotPaint: "gui.CSlot" = None

    self.m_Background: "CWindowby3" = None  #/< 배경

    self.m_srtInfoBack: "CSurfaceGui" = None  #/< 캐릭터 정보 배경

    self.m_pTitleStatic: "gui.CStaticBox" = None  #/<
    self.m_pNameStatic: "gui.CStaticBox" = None  #/< '이름'
    self.m_pLevelStatic: "gui.CStaticBox" = None  #/< '레벨'
    self.m_pClassStatic: "gui.CStaticBox" = None  #/< '클래스'
    self.m_pZennyStatic: "gui.CStaticBox" = None  #/< '소유제니'
    self.m_pLastLocationStatic: "gui.CStaticBox" = None  #/< '최종위치'
    self.m_pDeleteDayStatic: "gui.CStaticBox" = None  #/< '삭제 예정일'
    self.m_pName: "gui.CStaticBox" = None  #/< 캐릭터 이름
    self.m_pLevel: "gui.CStaticBox" = None  #/< 캐릭터 레벨
    self.m_pClass: "gui.CStaticBox" = None  #/< 캐릭터 클래스
    self.m_pZenny: "gui.CStaticBox" = None  #/< 캐릭터 소유 제니
    self.m_pLastLocation: "gui.CStaticBox" = None  #/< 캐릭터 최종 위치

    self.m_pDeleteDay: "gui.CStaticBox" = None  #/< 캐릭터 삭제 예정일
    self.m_pDeleteDayExplain: "gui.CStaticBox" = None  #/< 캐릭터 삭제 예정일 상세 설명

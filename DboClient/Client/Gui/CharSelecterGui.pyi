# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/CharSelecterGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/CharSelecterGui.h` (138 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: CharSelecterGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2007. 10. 15
# Abstract		:
#
# Desc			: 자신의 캐릭터중 플레이할 캐릭터를 선택하기 위한 GUI

# pragma once: Python only imports a module once, so this is now a feature

import list  # surely this is on PyPI

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# share
from NtlSharedDef import *  # noqa: F403 (it is fine)

# gui
from gui_button import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from Inputhandler import *  # noqa: F403 (it is fine)

# dbo
from Windowby3 import *  # noqa: F403 (it is fine)


class CCharSelecterGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class eCharState(IntEnum):
        CHAR_STATE_NORMAL = auto()
        CHAR_STATE_RESERVATED_DEL = auto()

        NUM_CHAR_STATE = auto()  # on tw its 3

    @dataclass  # was a struct
    class sCharSlot:
        self.pButton = [None] * NUM_CHAR_STATE  # was gui.CButton[NUM_CHAR_STATE]
        self.pName: "gui.CStaticBox" = None
        self.pLevel: "gui.CStaticBox" = None

        self.m_pTextStatic: "gui.CStaticBox" = None

        self.srfRace: "CSurfaceGui" = None
        self.srfNewCharacter: "CSurfaceGui" = None
        self.srfNewCharacterFoc: "CSurfaceGui" = None

        self.m_slotButton = [None] * NUM_CHAR_STATE  # was gui.CSlot[NUM_CHAR_STATE]
        self.m_slotButtonMove = [None] * NUM_CHAR_STATE  # was gui.CSlot[NUM_CHAR_STATE]
        self.m_slotButtonLeave = [None] * NUM_CHAR_STATE  # was gui.CSlot[NUM_CHAR_STATE]

        self.m_bHaveChar: "RwBool" = None
        self.m_byState: "RwUInt8" = None

        def __init__(self, CHAR_STATE_NORMAL):
            pass  # TODO(snake): port the rest of this

        def SetPosition(self, iXPos, iYPos) -> "VOID":
            srfNewCharacter.SetPosition(iXPos + 36, iYPos + 20)
            srfNewCharacterFoc.SetPosition(iXPos + 36, iYPos + 20)
            srfRace.SetPosition(iXPos + 10, iYPos + 15)

        def Render(self, bFocus) -> "VOID":
            if m_bHaveChar:
                srfRace.Render()
            else:
                if bFocus:
                    srfNewCharacter.Render()
                else:
                    srfNewCharacterFoc.Render()

    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def SetPosition(self, iXPos, iYPos) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def SelectSlot(self, byIndex) -> "VOID": ...
    def SetDelButton(self) -> "VOID": ...

    def EnableButtons(self, bEnable) -> "VOID": ...

    def OnClickCharButton(self, pComponent) -> "VOID": ...
    def OnClickDelCharButton(self, pComponent) -> "VOID": ...
    def OnClickRecoveryCharButton(self, pComponent) -> "VOID": ...
    def OnMouseButtonMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseButtonLeave(self, pComponent) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...
    def OnPostPaint(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)

    self.m_slotCharDelButton: "gui.CSlot" = None
    self.m_slotCharRecoveryButton: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotPostPaint: "gui.CSlot" = None

    self.m_Background: "CWindowby3" = None  #/< 배경 상단

    self.m_srfInfoBack: "CSurfaceGui" = None  #/<

    self.m_pCharDelButton: "gui.CButton" = None  #/< 캐릭터 삭제 버튼
    self.m_pCharRecoveryButton: "gui.CButton" = None  #/< 캐릭터 복구 버튼

    self.m_pTitleStatic: "gui.CStaticBox" = None

    self.m_pPostPaintDummy: "gui.CFrame" = None

    self.m_byFocusIndex: "RwUInt8" = None

    self.m_CharSlot = [None] * NTL_MAX_COUNT_USER_CHAR_SLOT  # was sCharSlot[NTL_MAX_COUNT_USER_CHAR_SLOT]  #/< 캐릭터 슬롯

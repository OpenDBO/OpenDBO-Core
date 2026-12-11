# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GMPlayerInfoGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/GMPlayerInfoGui.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: GMPlayerGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 11. 17
# Abstract		:
#
# Desc			: GM이 보는 Player의 정보

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presetation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

class CPlayerInfoGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def SetPlayerSerial(self, hPlayer) -> "RwBool": ...

    # DialogManager의 Movable 간섭을 받지 않기 위하여
    def SetMovable(self, bMovable) -> None:
        pass

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def OnClicked_CloseButton(self, pComponent) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotCloseButton: "gui.CSlot" = None

    self.m_pExitButton: "gui.CButton" = None

    self.m_pPlayerName: "gui.CStaticBox" = None
    self.m_pLevel: "gui.CStaticBox" = None
    self.m_pRace: "gui.CStaticBox" = None
    self.m_pClass: "gui.CStaticBox" = None
    self.m_pRecord: "gui.CStaticBox" = None
    self.m_pGuild: "gui.CStaticBox" = None
    self.m_pTeam: "gui.CStaticBox" = None

    self.m_pLevel_content: "gui.CStaticBox" = None
    self.m_pRace_content: "gui.CStaticBox" = None
    self.m_pClass_content: "gui.CStaticBox" = None
    self.m_pRecord_content: "gui.CStaticBox" = None
    self.m_pGuild_content: "gui.CStaticBox" = None
    self.m_pTeam_content: "gui.CStaticBox" = None

    self.m_hPlayer: "SERIAL_HANDLE" = None

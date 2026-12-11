# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ScrambleStatusGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/ScrambleStatusGui.h` (135 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: ScrambleStatusGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2009. 4. 10
# Abstract		:
#
# Desc			: 도장전 진행상태를 표시한다.
#
# 또한 도장전 말풍선 관리자의 생성, 소멸을 주관한다

# pragma once: Python only imports a module once, so this is now a feature

# shared
from NtlSharedType import *  # noqa: F403 (it is fine)

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# sound
from NtlSoundDefines import *  # noqa: F403 (it is fine)

# presetation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

# client
from SurfaceGui import *  # noqa: F403 (it is fine)
from RwTextureGui import *  # noqa: F403 (it is fine)

sEmblemFactor = object  # forward declaration (python: "what is a forward declaration")
ScrambleBalloonHelper = object  # forward declaration (python: "what is a forward declaration")


class CScrambleStatusGui(CNtlPLGui, RWS.CEventHandler):
    dNUM_SEAL = (5)

    class eINFO_WINDOW_TYPE(IntEnum):
        INFO_WINDOW_TYPE_DOJO_NAME_IN_UPPER_EMBLEM = auto()
        INFO_WINDOW_TYPE_DOJO_NAME_IN_LOWER_EMBLEM = auto()

        NUM_INFO_WINDOW_TYPE = auto()

        INVALID_INFO_WINDOW_TYPE = auto()

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def CheckInfoWindow(self) -> "VOID": ...

    def SetComponent_of_Team(self) -> "VOID": ...

    def InitEmblem(self) -> "VOID": ...
    def SetEmblem(self, bEnemyTeamTeam, pEmblemFactor) -> "VOID": ...

    def InitSealState(self) -> "VOID": ...
    def SetSealState(self, byObjectIndex, eDBOTeam) -> "VOID": ...

    def SetScrambleBGM(self, byDojoState) -> "VOID": ...

    def CheckTeleportButton(self) -> "VOID": ...

    def OnClicked_MinimizeButton(self, pComponent) -> "VOID": ...
    def OnClicked_JoinButton(self, pComponent) -> "VOID": ...

    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotMinimizeButton: "gui.CSlot" = None
    self.m_slotJoinButton: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None

    self.m_pMinimizeButton: "gui.CButton" = None
    self.m_pJoinButton: "gui.CButton" = None

    self.m_pDialogName: "gui.CStaticBox" = None
    self.m_pEnemyTeam_GuildName: "gui.CStaticBox" = None
    self.m_pEnemyTeam_PeopleCount: "gui.CStaticBox" = None
    self.m_pEnemyTeam_SealCount: "gui.CStaticBox" = None
    self.m_pEnemyTeam_Point: "gui.CStaticBox" = None
    self.m_pMyTeam_GuildName: "gui.CStaticBox" = None
    self.m_pMyTeam_PeopleCount: "gui.CStaticBox" = None
    self.m_pMyTeam_SealCount: "gui.CStaticBox" = None
    self.m_pMyTeam_Point: "gui.CStaticBox" = None
    self.m_pTimer: "gui.CStaticBox" = None

    self.m_pEnemyTeam_PeoplePanel: "gui.CPanel" = None
    self.m_pEnemyTeam_SealPanel: "gui.CPanel" = None
    self.m_pStatus_Seal = [None] * dNUM_SEAL  # was gui.CPanel[dNUM_SEAL]  #/< 인장 상태 표시
    self.m_pMyTeam_PeoplePanel: "gui.CPanel" = None
    self.m_pMyTeam_SealPanel: "gui.CPanel" = None

    self.m_pEnemyTeam_PointGause: "gui.CProgressBar" = None
    self.m_pMyTeam_PointGause: "gui.CProgressBar" = None

    self.m_pEnemyTeamEmblem: "CRwTextureGui" = None
    self.m_pMyTeamEmblem: "CRwTextureGui" = None

    self.m_srfStatus_Background: "CSurfaceGui" = None
    self.m_srfEnemyTeam_Background: "CSurfaceGui" = None
    self.m_srfEnemyTeam_GauseBack: "CSurfaceGui" = None
    self.m_srfEnemyTeam_NoEmblem: "CSurfaceGui" = None
    self.m_srfMyTeam_Background: "CSurfaceGui" = None
    self.m_srfMyTeam_GauseBack: "CSurfaceGui" = None
    self.m_srfMyTeam_NoEmblem: "CSurfaceGui" = None

    self.m_eInfoWindowType: "eINFO_WINDOW_TYPE" = None
    self.m_hBGMSound: "SOUND_HANDLE" = None

    self.m_pScrambleBalloonHelper: "ScrambleBalloonHelper" = None

# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DojoInfo_Battle.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DojoInfo_Battle.h` (100 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DojoInfo_Battle.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2009. 1. 16
# Abstract		:
#
# Desc			: 도장 정보의 전투탭

# pragma once: Python only imports a module once, so this is now a feature

# cleint
from SurfaceGui import *  # noqa: F403 (it is fine)
from Windowby3 import *  # noqa: F403 (it is fine)
from DojoInfo_Base import *  # noqa: F403 (it is fine)


class CDojoInfo_Battle(CDojoInfo_Base):
    # public:  (we are all consenting adults here)
    dDUEL_PLAYER_NUM = (5)

    @dataclass  # was a struct
    class sDUEL_DEFENCE_PLAYER:
        self.srfClass: "CSurfaceGui" = None

        self.pName: "gui.CStaticBox" = None
        self.pLevel: "gui.CStaticBox" = None
        self.Race: "gui.CStaticBox" = None

        self.pButton: "gui.CButton" = None

        self.sloButton: "gui.CSlot" = None


    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self, arg1): ...

    def Create(self, pParent) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID":
        pass
    def Destroy(self) -> "VOID": ...

    def Clear(self) -> "VOID": ...
    def ActiveTab(self, bActive) -> "VOID": ...

    def OnClicked_DefencePlayerButton(self, pComponent) -> "VOID": ...
    def OnClicked_AskDuelButton(self, pComponent) -> "VOID": ...
    def OnClicked_AskScrambleButton(self, pComponent) -> "VOID": ...

    def OnMouseDown(self, key) -> "VOID":
        pass
    def OnMouseUp(self, key) -> "VOID":
        pass
    def OnMove(self, nX, nY) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
        pass
    def OnMouseLeave(self, pComponent) -> "VOID":
        pass

    def OnPaint(self) -> "VOID": ...

    def SwitchDialog(self, bOpen, uiDojoTableIndex=INVALID_TBLIDX) -> "VOID": ...
    def HandleEvents(self, msg) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pParent: "CNtlPLGui" = None

    self.m_slotAskDuelButton: "gui.CSlot" = None
    self.m_slotAskScrambleButton: "gui.CSlot" = None

    self.m_pAskDuelButton: "gui.CButton" = None
    self.m_pAskScrambleButton: "gui.CButton" = None

    self.m_pDuelDefence_PlayerStatic: "gui.CStaticBox" = None
    self.m_pDuelDefence_NameStatic: "gui.CStaticBox" = None
    self.m_pDuelDefence_LevelStatic: "gui.CStaticBox" = None
    self.m_pDuelDefence_RaceStatic: "gui.CStaticBox" = None

    self.m_pDuelOffenceGuild_Static: "gui.CStaticBox" = None
    self.m_pDuelOffenceGuild_NameStatic: "gui.CStaticBox" = None
    self.m_pDuelOffenceGuild_Name: "gui.CStaticBox" = None
    self.m_pDuelOffenceGuild_MasterStatic: "gui.CStaticBox" = None
    self.m_pDuelOffenceGuild_Master: "gui.CStaticBox" = None

    self.m_pScrambleOffenceGuild_Static: "gui.CStaticBox" = None
    self.m_pScrambleOffenceGuild_NameStatic: "gui.CStaticBox" = None
    self.m_pScrambleOffenceGuild_Name: "gui.CStaticBox" = None
    self.m_pScrambleOffenceGuild_MasterStatic: "gui.CStaticBox" = None
    self.m_pScrambleOffenceGuild_Master: "gui.CStaticBox" = None

    self.m_DuelDefencePlayerGui = [None] * dDUEL_PLAYER_NUM  # was sDUEL_DEFENCE_PLAYER[dDUEL_PLAYER_NUM]

    self.m_srf3DuelListBack: "CWindowby3" = None

    self.m_srfDuelDefencePlayerBar: "CSurfaceGui" = None
    self.m_srfDuelOffenceGuildBar: "CSurfaceGui" = None
    self.m_srfScrambleOffenceGuildBar: "CSurfaceGui" = None

    self.m_uiDojoTableIndex: "RwUInt32" = None

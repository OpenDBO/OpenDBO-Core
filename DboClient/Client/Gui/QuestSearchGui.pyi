# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/QuestSearchGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/QuestSearchGui.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: QuestSearchGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 5. 6
# Abstract		:
#
# Desc			: 스카우터 메뉴에서 메뉴를 선택하여 존맵을 열고 퀘스트
# 서치를 한다

# pragma once: Python only imports a module once, so this is now a feature

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# dbo
from SurfaceGui import *  # noqa: F403 (it is fine)

class CQuestSearchGui(CNtlPLGui):
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sQuestInfo:
        self.wstrNPCName: "str" = None
        self.listQuestTitle: "list" = None
        RwReal fXPos, fZPos
        self.pFlash: "gui.CFlash" = None

    MAP_QUEST_INFO = dict
    ITER_QUEST_INFO = dict.iterator

    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self, fMapScale, parentComponent) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def SetArea(self, rtWorldMap, fMapScale, v2MapPos, iAvatarXPos_in_Map, iAvatarYPos_in_Map) -> "VOID": ...
    def ResetArea(self, rtWorldMap, fMapScale, v2MapPos) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass

    def IsSameZoneWithAvatar(self, uiAvatarMapCode, fXPos, fZPos) -> "RwBool": ...

    def SetQuestInfo(self) -> "RwBool": ...

    def OnMovieEnd(self, pComponent) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotMovieEnd: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None

    self.m_pFlashSearch: "gui.CFlash" = None

    self.m_v2MapPos: "RwV2d" = None  #/< 기준점이 되는 맵의 좌상단 위치
    RwInt32 m_iAvatarXPos, m_iAvatarYPos
    self.m_mapQuestInfo: "MAP_QUEST_INFO" = None

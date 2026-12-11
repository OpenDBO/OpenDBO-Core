# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/QuestNarrationGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/QuestNarrationGui.h` (105 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: QuestNarrationGui.h
# Desc: QuestNarrationGui
#		 Narration 占쏙옙占쏙옙
#
# 2006.12.5 Peessi@hitel.net
#
# To Be Desired:
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __QUEST_NARRATION_GUI_H__  (preprocessor? i barely know her)
__QUEST_NARRATION_GUI_H__ = True

from NtlSLEvent import *  # noqa: F403 (it is fine)
from gui_precomp import *  # noqa: F403 (it is fine)
from NtlPLCinematicObject import *  # noqa: F403 (it is fine)

CQuestGui = object  # forward declaration (python: "what is a forward declaration")

class CQuestNarrationGui:
    # public:  (we are all consenting adults here)
    class STATE(IntEnum):
        STATE_NONE = auto()
        STATE_BEGIN = auto()
        STATE_ING = auto()
        STATE_IDLE = auto()
        STATE_END = auto()
        STATE_WAIT_RES = auto()
    class OWNERTYPE(IntEnum):
        NONE = 0
        NPCMOB = 0x01
        PC = 0x02
        PC_SELECT = 0x04
        ALL = 0x07

    #! Constructor & Destructor
    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, pQuestGui) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def StateUpdate(self, uiElapsedTime) -> "INT": ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...
    # private:  (we are all consenting adults here)
    #! Implement
    def Init(self, arg1) -> "VOID": ...
    def InitQuestData(self, arg1) -> "VOID": ...
    def SetUIData(self, pData) -> "VOID": ...
    def SetUIData(self, pData) -> "VOID": ...
    def SendResultToTS(self, bResult, bySelectID=0xff) -> "VOID": ...

    def SetState(self, eState, eOwnerType) -> "VOID": ...

    def BeginStateDirection(self, arg1) -> "INT": ...
    def IngStateDirection(self, arg1) -> "INT": ...
    def EndStateDirection(self, arg1) -> "INT": ...

    def CheckTSState(self, eTSState, eOwnerType) -> "RwBool": ...

    #! Callback
    def OnMouseUp(self, key) -> "VOID": ...
    def OnHtmlPageDone(self, nPage) -> "VOID": ...
    def OnHtmlPCPageDone(self, nPage) -> "VOID": ...
    def OnPCCSelect1(self, pComponent) -> "VOID": ...
    def OnPCCSelect2(self, pComponent) -> "VOID": ...
    def OnPCCSelect3(self, pComponent) -> "VOID": ...
    def OnPCCSelect4(self, pComponent) -> "VOID": ...
    def OnFocusSelect1(self, pComponent) -> "VOID": ...
    def OnFocusSelect2(self, pComponent) -> "VOID": ...
    def OnFocusSelect3(self, pComponent) -> "VOID": ...
    def OnFocusSelect4(self, pComponent) -> "VOID": ...

    self.m_slotPCFrameUp: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotHtmlPageDone: "gui.CSlot" = None
    self.m_slotHtmlPCPageDone: "gui.CSlot" = None
    self.m_slotPCSelect1: "gui.CSlot" = None
    self.m_slotPCSelect2: "gui.CSlot" = None
    self.m_slotPCSelect3: "gui.CSlot" = None
    self.m_slotPCSelect4: "gui.CSlot" = None
    self.m_slotFocusSelect1: "gui.CSlot" = None
    self.m_slotFocusSelect2: "gui.CSlot" = None
    self.m_slotFocusSelect3: "gui.CSlot" = None
    self.m_slotFocusSelect4: "gui.CSlot" = None

    #! Variable
    self.m_pTCUnit: "CNtlTCUnit" = None
    self.m_TSKey: "sTS_KEY" = None

    self.m_eUIState: "STATE" = None  # UI占쏙옙체占쏙옙 State
    self.m_eTSState: "RwInt32" = None  # TS占쏙옙 占쏙옙占쏙옙占쏙옙 State
    self.m_eTextOutType: "RwInt32" = None  # Text 출력 방식
    self.m_uiMaxLifeTime: "RwUInt32" = None  # 占쏙옙 占시곤옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 true占쏙옙 占싼곤옙占쌔댐옙.
    self.m_uiCurrentTime: "RwUInt32" = None
    self.m_flagOwnerType: "RwUInt32" = None  # OWNERTYPE Flag, 이전에 어떤 타입이 실행되었나. Begin ~ End
    self.m_eCurrentType: "OWNERTYPE" = None  # 占쏙옙占쏙옙占쏙옙 타占쌉몌옙.

    self.m_byPCSelectID = [None] * CINEMATIC_MAX_PC_SELECT  # was RwUInt8[CINEMATIC_MAX_PC_SELECT]

    self.m_bResult: "bool" = None  # 占쏙옙占쏙옙 占쏙옙占쏙옙占싸곤옙 占쏙옙占쏙옙占쏙옙占쏙옙 占싸곤옙.
    self.m_bySelectID: "RwUInt8" = None  # User Select Value;
    #RwBool				m_bShowPCMessageOnPCSelect;	// PCSelect占쏙옙 PCMessage占쏙옙 표占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙. Begin占쏙옙占쏙옙 占쏙옙占시띰옙 Ing占쏙옙占쏙옙 占실븝옙占싹깍옙 占쏙옙占쏙옙.

    self.m_pQuestGui: "CQuestGui" = None

    self.m_pCinematicObject: "CNtlPLCinematicObject" = None

# #endif//__QUEST_NARRATION_GUI_H__

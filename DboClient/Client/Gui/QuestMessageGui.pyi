# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/QuestMessageGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/QuestMessageGui.h` (107 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: QuestMessageGui.h
# Desc: QuestMessage
#
# 2007.11.7 Peessi@hitel.net
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __QUEST_MESSAGE_GUI_H__  (preprocessor? i barely know her)
__QUEST_MESSAGE_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from DboTSCoreDefine import *  # noqa: F403 (it is fine)

CQuestGui = object  # forward declaration (python: "what is a forward declaration")

@dataclass  # was a struct
class stMESSAGEBUTTONITEM:
    #static RwBool		m_bSyncState;
    #static RwReal		m_fSyncTime;
    self.m_pBtn: "gui.CButton" = None
    #gui::CFlickerEffect	m_Effect;

    def __init__(self, NULL):
        pass

    #VOID Update( RwReal fElapsedTime );
    def Enable(self, bEnable) -> "VOID": ...
    #RwReal GetPulseTime(VOID) { return m_Effect.GetCurrentPulseTime(); }
    #RwBool IsEnable(VOID) { return m_Effect.IsWork(); }

class CQuestMessageGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! Enum
    class AnonymousEnum9090(IntEnum):
        NEXT = 0
        PREV = auto()
        BTNCOUNT = auto()

    #! Constructor & Destructor
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, pQuestGui) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def LastPageProc(self) -> None: ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation
    def SetPageInfo(self, arg1) -> "VOID": ...
    def InitVisitData(self, arg1) -> "VOID": ...

    #! Callback
    def OnMove(self, nX, nY) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...

    def OnClickNextButton(self, pComponent) -> "VOID": ...
    def OnClickPrevButton(self, pComponent) -> "VOID": ...
    def OnClickCancelButton(self, pComponent) -> "VOID": ...
    def OnClickSkipButton(self, pComponent) -> "VOID": ...
    def OnHtmlPageDone(self, nPage) -> "VOID": ...

    def OnCaptureMouseDown(self, key) -> "VOID": ...

    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None

    self.m_slotClickNextButton: "gui.CSlot" = None
    self.m_slotClickPrevButton: "gui.CSlot" = None
    self.m_slotClickCancelButton: "gui.CSlot" = None
    self.m_slotClickSkipButton: "gui.CSlot" = None
    self.m_slotHtmlPageDone: "gui.CSlot" = None

    self.m_slotCaptureMouseDown: "gui.CSlot" = None

    #! Variables
    self.m_phbxMessage: "gui.CHtmlBox" = None
    self.m_pbtnCancel: "gui.CButton" = None
    self.m_pbtnSkip: "gui.CButton" = None
    self.m_pstbPage: "gui.CStaticBox" = None
    self.m_pstbQuestTitle: "gui.CStaticBox" = None
    self.m_MessageButton = [None] * BTNCOUNT  # was stMESSAGEBUTTONITEM[BTNCOUNT]

    self.m_pQuestGui: "CQuestGui" = None

    self.m_bSendFailTS: "RwBool" = None

    self.m_nReadPage: "RwInt32" = None
    self.m_eType: "RwUInt8" = None  # eQuestMessageType

    # Visit 퀘스트 관련 데이터
    self.m_QuestInfo: "sQUEST_INFO" = None
    self.m_uiEventGenType: "RwUInt32" = None
    self.m_uiID: "RwUInt32" = None

# #endif

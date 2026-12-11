# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/QuestRewardGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/QuestRewardGui.h` (84 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: QuestRewardGui.h
# Desc: QuestReward
#
# 2006.10.21 Peessi@hitel.net
#
# To Be Desired: Quest Progress, Quest Reward Gui와 통합할 것인가 추후 결정.
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __QUEST_REWARD_GUI_H__  (preprocessor? i barely know her)
__QUEST_REWARD_GUI_H__ = True

from QuestCommonGui import *  # noqa: F403 (it is fine)

class CQuestRewardGui(CQuestCommonGui):
    # public:  (we are all consenting adults here)
    #! Constructor & Destructor
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, pQuestGui) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation
    def SetBasicUISetting(self, arg1) -> "VOID": ...
    def SetQuestData(self, pData) -> "VOID": ...
    def SendEchoEvent(self, bConfirm) -> "VOID": ...

    def SelectIndex(self, nIdx) -> "VOID": ...

    #! Callback
    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID": ...
    def OnMouseOut(self, pComponent) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nX, nY) -> "VOID": ...

    def OnClickExitButton(self, pComponent) -> "VOID": ...
    def OnClickRewardButton(self, pComponent) -> "VOID": ...
    def OnWheelMoveConv(self, nFlag, sDelta, pos) -> "VOID": ...
    def OnCaptureMouseDown(self, key) -> "VOID": ...

    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseOut: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None

    self.m_slotClickExitButton: "gui.CSlot" = None
    self.m_slotClickRewardButton: "gui.CSlot" = None
    self.m_slotClickCancelButton: "gui.CSlot" = None
    self.m_slotWheelMoveConv: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None

    #! Variables
    self.m_pstbConversationTitle: "gui.CStaticBox" = None
    self.m_phbxConversation: "gui.CHtmlBox" = None  # Quest 대화

    self.m_pbtnQuestReward: "gui.CButton" = None
    self.m_pbtnRewardCancel: "gui.CButton" = None

    self.m_nLClickIdx: "RwInt32" = None

    self.m_surSelectEffect: "CSurfaceGui" = None
    self.m_nSelectIndex: "RwInt32" = None

    self.m_bCanSelectReward: "RwBool" = None

    self.m_bResult: "bool" = None

# #endif

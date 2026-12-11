# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/QuestProposalGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/QuestProposalGui.h` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: QuestProposalGui.h
# Desc: QuestProposal
#
# 2006.10.21 Peessi@hitel.net
#
# To Be Desired: Quest Progress, Quest Reward Gui와 통합할 것인가 추후 결정.
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __QUEST_PROPOSAL_GUI_H__  (preprocessor? i barely know her)
__QUEST_PROPOSAL_GUI_H__ = True

from QuestCommonGui import *  # noqa: F403 (it is fine)

class CQuestProposalGui(CQuestCommonGui):
    # public:  (we are all consenting adults here)
    #! Constructor & Destructor
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, pQuestGui) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def SendEchoEvent(self, bConfirm) -> "VOID": ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation
    def SetBasicUISetting(self, arg1) -> "VOID": ...
    def SetQuestData(self, pData) -> "VOID": ...


    #! Callback
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseOut: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None

    self.m_slotClickExitButton: "gui.CSlot" = None
    self.m_slotClickConfirmButton: "gui.CSlot" = None
    self.m_slotClickRejectButton: "gui.CSlot" = None
    self.m_slotWheelMoveConv: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None

    def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID": ...
    def OnMouseOut(self, pComponent) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nX, nY) -> "VOID": ...

    def OnClickCinfirmButton(self, pComponent) -> "VOID": ...
    def OnClickRejectButton(self, pComponent) -> "VOID": ...
    def OnWheelMoveConv(self, nFlag, sDelta, pos) -> "VOID": ...
    def OnCaptureMouseDown(self, key) -> "VOID": ...

    def OnClickedBtnHelp(self, pComponent) -> "VOID": ...

    #! Variables
    self.m_pstbConversationTitle: "gui.CStaticBox" = None
    self.m_phbxConversation: "gui.CHtmlBox" = None  # Quest 대화

    self.m_pstbAimTitle: "gui.CStaticBox" = None
    self.m_phbxAim: "gui.CHtmlBox" = None  # Quest 목표

    self.m_pbtnQuestConfirm: "gui.CButton" = None
    self.m_pbtnQuestReject: "gui.CButton" = None

    self.m_pBtnHelp: "gui.CButton" = None
    self.m_slotClickedBtnHelp: "gui.CSlot" = None

    self.m_bResult: "bool" = None

# #endif

# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/QuestGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/QuestGui.h` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: QuestGui.h
# Desc: QuestGui
#		 Quest에 관련된 모든 윈도우들의 관리.
#
# 2006.10.19 Peessi@hitel.net
#
# To Be Desired:
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __QUEST_GUI_H__  (preprocessor? i barely know her)
__QUEST_GUI_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)

CQuestListGui = object  # forward declaration (python: "what is a forward declaration")
CQuestProgressGui = object  # forward declaration (python: "what is a forward declaration")
CQuestProposalGui = object  # forward declaration (python: "what is a forward declaration")
CQuestRewardGui = object  # forward declaration (python: "what is a forward declaration")
CQuestIndicatorGui = object  # forward declaration (python: "what is a forward declaration")
CMultiDialogGui = object  # forward declaration (python: "what is a forward declaration")
CQuestInventoryGui = object  # forward declaration (python: "what is a forward declaration")
CQuestNarrationGui = object  # forward declaration (python: "what is a forward declaration")
CQuestMessageGui = object  # forward declaration (python: "what is a forward declaration")

class CQuestGui(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! Constructor & Destructor
    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def GetQuestListGui(self, arg1) -> "CQuestListGui":
        return m_pQuestList
    def GetQuestProgressGui(self, arg1) -> "CQuestProgressGui":
        return m_pQuestProgress
    def GetQuestProposalGui(self, arg1) -> "CQuestProposalGui":
        return m_pQuestProposal
    def GetQuestIndicatorGui(self, arg1) -> "CQuestIndicatorGui":
        return m_pQuestIndicator
    def GetQuestInventoryGui(self, arg1) -> "CQuestInventoryGui":
        return m_pQuestInventory
    def GetQuestRewardGui(self, arg1) -> "CQuestRewardGui":
        return m_pQuestReward
    def GetQuestNarrationGui(self, arg1) -> "CQuestNarrationGui":
        return m_pQuestNarration
    def GetQuestMessageGui(self, arg1) -> "CQuestMessageGui":
        return m_pQuestMessage
    def GetMultiDialogGui(self, arg1) -> "CMultiDialogGui":
        return m_pMultiDialog

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implement

    #! Variable
    self.m_pQuestList: "CQuestListGui" = None
    self.m_pQuestProgress: "CQuestProgressGui" = None
    self.m_pQuestProposal: "CQuestProposalGui" = None
    self.m_pQuestIndicator: "CQuestIndicatorGui" = None
    self.m_pQuestInventory: "CQuestInventoryGui" = None
    self.m_pQuestReward: "CQuestRewardGui" = None
    self.m_pQuestNarration: "CQuestNarrationGui" = None
    self.m_pQuestMessage: "CQuestMessageGui" = None
    self.m_pMultiDialog: "CMultiDialogGui" = None

# #endif//__QUEST_GUI_H__

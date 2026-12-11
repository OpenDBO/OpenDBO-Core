# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/EventRewardSubGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/EventRewardSubGui.h` (84 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: EventRewardSubGui.h
# Abstract		: details of the event reward picked in the event manager npc list
#
# Desc			: port of the tw CEventRewardSubGui (eventrewardsubgui.frm, dialog 0x8E)
# shows the receiver, the description and the item, the button takes it

# #ifndef __EVENTREWARD_SUB_GUI_H__  (preprocessor? i barely know her)
__EVENTREWARD_SUB_GUI_H__ = True

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# shared
from NtlSharedType import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

# dbo
from SlotGui import *  # noqa: F403 (it is fine)

class CEventRewardSubGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def SetReward(self, eventTblidx, charId, pwcName) -> "VOID": ...
    def ClearReward(self, arg1) -> "VOID": ...

    def OnPaint(self, arg1) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnMouseMoveIcon(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseLeaveIcon(self, pComponent) -> "VOID": ...
    def OnClickGetReward(self, pComponent) -> "VOID": ...
    def OnClickClose(self, pComponent) -> "VOID": ...

    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotMouseMoveIcon: "gui.CSlot" = None
    self.m_slotMouseLeaveIcon: "gui.CSlot" = None
    self.m_slotClickGetReward: "gui.CSlot" = None
    self.m_slotClickExit: "gui.CSlot" = None
    self.m_slotClickClose: "gui.CSlot" = None

    self.m_pstbTitle: "gui.CStaticBox" = None
    self.m_pstbSenderTitle: "gui.CStaticBox" = None
    self.m_pstbSender: "gui.CStaticBox" = None
    self.m_pdlgReceiverTitle: "gui.CDialog" = None
    self.m_pstbReceiverTitle: "gui.CStaticBox" = None
    self.m_pdlgReceiver: "gui.CDialog" = None
    self.m_pstbReceiver: "gui.CStaticBox" = None
    self.m_pstbAccount: "gui.CStaticBox" = None
    self.m_pstbDesc: "gui.CStaticBox" = None
    self.m_ppnlItemIcon: "gui.CPanel" = None
    self.m_pstbItemName: "gui.CStaticBox" = None
    self.m_pbtnGetReward: "gui.CButton" = None
    self.m_pbtnExit: "gui.CButton" = None
    self.m_pbtnClose: "gui.CButton" = None

    self.m_ItemSlot: "CRegularSlotGui" = None

    self.m_hNPCSerial: "SERIAL_HANDLE" = None
    self.m_eventTblidx: "TBLIDX" = None
    self.m_charId: "CHARACTERID" = None  #/< receiver, INVALID_CHARACTERID: the character that takes it
    self.m_bShowInfo: "RwBool" = None

# #endif//__EVENTREWARD_SUB_GUI_H__

# -*- coding: utf-8 -*-
"""
DboClient/Client/QuickTeleportGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/QuickTeleportGui.h` (124 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: QuickTeleportGui.h
# Author		: Daneos
# Copyright	: DBOG
# Date			: 3/11/2019
# Abstract		:
#
# Desc         :
#

##ifndef __QUICKTELEPORT_GUI_H__
##define __QUICKTELEPORT_GUI_H__
# pragma once: Python only imports a module once, so this is now a feature

from ceventhandler import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)

from NtlTeleport import *  # noqa: F403 (it is fine)


class CQuickTeleportGui(CNtlPLGui, RWS.CEventHandler):
    @dataclass  # was a struct
    class sBUTTONS:
        self.btnPanel: "gui.CButton" = None
        self.pnlSlotIcon: "gui.CPanel" = None
        self.stbPosition: "gui.CStaticBox" = None
        self.stbDate: "gui.CStaticBox" = None
        self.stbEmpty: "gui.CStaticBox" = None
        self.stbDeadPosition: "gui.CStaticBox" = None
        self.stbDeadDate: "gui.CStaticBox" = None

        self.m_slotPanelBtnClick: "gui.CSlot" = None

        self.m_bEmpty: "bool" = None
        self.teleportInfo: "sQUICK_TELEPORT_INFO" = None

    # public:  (we are all consenting adults here)

    def __init__(self, pName): ...
    def __del__(self): ...

    def Init(self) -> None: ...
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def SwitchDialog(self, bOpen) -> "int": ...

    # protected:  (we are all consenting adults here)

    def HandleEvents(self, pMsg) -> None: ...
    def HandleEventsSubMsgBox(self, msg) -> None: ...

    # protected:  (we are all consenting adults here)



    # protected:  (we are all consenting adults here)

    #!Callback

    def OnPaint(self) -> None: ...
    def OnMove(self, nXPos, nYPos) -> None: ...

    def OnClickedBtnClose(self, pComponent) -> None: ...
    def OnClickedBtnSave(self, pComponent) -> None: ...
    def OnClickedBtnMove(self, pComponent) -> None: ...
    def OnClickedBtnDelete(self, pComponent) -> None: ...

    def OnClickedBtnPanel(self, pComponent) -> None: ...

    def OnScrollChanged(self, nNewOffset) -> None: ...
    def OnCaptureWheelMove(self, nFlag, sDelta, pos) -> None: ...

    # protected:  (we are all consenting adults here)

    #!Variables
    self.m_pstbTitle: "gui.CStaticBox" = None

    self.m_pdlgClippingRect: "gui.CDialog" = None
    self.m_pdlgContentsScrolled: "gui.CDialog" = None

    self.m_pbtnClose: "gui.CButton" = None
    self.m_pbtnSave: "gui.CButton" = None
    self.m_pbtnMove: "gui.CButton" = None
    self.m_pbtnDelete: "gui.CButton" = None

    self.m_pScrollBar: "gui.CScrollBar" = None

    self.m_pButtons = [None] * NTL_QUICK_PORTAL_MAX_COUNT  # was sBUTTONS[NTL_QUICK_PORTAL_MAX_COUNT]

    # !Slots
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None

    self.m_slotCloseBtnClick: "gui.CSlot" = None
    self.m_slotSaveBtnClick: "gui.CSlot" = None
    self.m_slotMoveBtnClick: "gui.CSlot" = None
    self.m_slotDeleteBtnClick: "gui.CSlot" = None

    self.m_slotScrollChanged: "gui.CSlot" = None
    self.m_slotScrollSliderMoved: "gui.CSlot" = None
    self.m_slotMouseWheel: "gui.CSlot" = None


    #
    self.m_nScrollPos: "int" = None

    # private:  (we are all consenting adults here)

    def SetItemHandle(self, hHandle) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_hItemHandle: "HOBJECT" = None
    self.m_bySelectedSlot: "BYTE" = None

    self.m_bLoaded: "bool" = None

##endif

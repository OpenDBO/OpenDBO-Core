# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DropItemInfoGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DropItemInfoGui.h` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: DropItemInfoGui.h
# Desc: Drop된 Item의 정보를 보여주는 GUI
#
# 2007.05.22 Peessi@hitel.net
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __DROP_ITEM_INFO_GUI_H__  (preprocessor? i barely know her)
__DROP_ITEM_INFO_GUI_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)

CNtlSobWorldItem = object  # forward declaration (python: "what is a forward declaration")

class CDropItemInfoGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! Enumuration
    class STATE(IntEnum):
        HIDE = auto()
        FADE_IN = auto()
        SHOW = auto()
        SHOW_WAIT_FADE = auto()
        FADE_OUT = auto()

    #! Contructor & Destructor
    def __init__(self, init_m_uiDropItemSerial, pName): ...
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Init(self, init_m_uiDropItemSerial, init_m_pDropItemShow) -> "VOID": ...
    def Create(self) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Update(self, fElapsedTime) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    #! Events
    def HandleEvents(self, msg) -> "VOID": ...

    #! Refactoring method
    def ShowItemInCapsule(self) -> "VOID": ...

    self.m_uiDropItemSerial: "RwUInt32" = None


    # private:  (we are all consenting adults here)
    #! Implementation
    def SetState(self, eState) -> "VOID": ...
    def PositionUpdate(self, arg1) -> "VOID": ...
    def FadeEffect(self, arg1) -> "VOID": ...
    def SetAlpha(self, ucAlpha) -> "VOID": ...

    #! CallBack
    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseEnter(self, pComponent) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nX, nY) -> "VOID": ...

    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseEnter: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None

    #! Variables
    self.m_surIcon: "CSurfaceGui" = None

    self.m_pDropItem: "CNtlSobWorldItem" = None

    self.m_fTime: "RwReal" = None
    self.m_eState: "RwInt32" = None

    self.m_bDirectToShowWaitFade: "RwBool" = None

    self.m_pDropItemShow: "RwBool" = None

# #endif//__DROP_ITEM_INFO_GUI_H__

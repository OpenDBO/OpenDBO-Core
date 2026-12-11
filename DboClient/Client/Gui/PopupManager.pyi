# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/PopupManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/PopupManager.h` (70 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: PopupManager.h
# Desc: Popup
#
# 2006.06.7 Peessi@hitel.net
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __POPUP_MANAGER_H__  (preprocessor? i barely know her)
__POPUP_MANAGER_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from position import *  # noqa: F403 (it is fine)

CPopupGui = object  # forward declaration (python: "what is a forward declaration")

class CPopupManager(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! Enumeration
    class ePOPUPSTYLE(IntEnum):
        ICON_POPUP = 0
        CALC_POPUP = auto()

        NUM_POPUPGUI = auto()

    # private:  (we are all consenting adults here)
    #! Constructor & Destructor
    def __init__(self, arg1): ...
    # public:  (we are all consenting adults here)
    def __del__(self, arg1): ...
    #! Access
    def CreateInstance(self, arg1) -> "RwBool": ...
    def DeleteInstance(self, arg1) -> "VOID": ...

    def GetInstance(self, arg1) -> "CPopupManager": ...

    #! Attribute
    def IsVisiblePopupGui(self, arg1) -> "RwBool": ...
    def IsVisiblePopupGui(self, ePopupStyle) -> "RwBool": ...

    #! Operation
    def AllPopupClose(self, arg1) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation
    def LinkEvent(self, arg1) -> "VOID": ...
    def UnLinkEvent(self, arg1) -> "VOID": ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    #! CallBack

    #! Variable
    self.m_apPopup = [None] * NUM_POPUPGUI  # was CPopupGui[NUM_POPUPGUI]
    self.m_eShowedPopupPlace: "RwInt32" = None
    self.m_Pos: "CPos" = None

    self.m_pInstance: "CPopupManager" = None

def GetPopupManager(arg0) -> "CPopupManager":
    return CPopupManager.GetInstance()

# #endif//__ICON_MOVE_MANAGER_H__

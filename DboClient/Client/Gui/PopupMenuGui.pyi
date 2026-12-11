# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/PopupMenuGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/PopupMenuGui.h` (168 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: PopupMenuGui.h
# Desc: PopupMenu
#
# 2006.05.31 Peessi@hitel.net
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __POPUP_MENU_GUI_H__  (preprocessor? i barely know her)
__POPUP_MENU_GUI_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from gui_precomp import *  # noqa: F403 (it is fine)
from NtlPLGui import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)
from DboDef import *  # noqa: F403 (it is fine)

class CPopupGui(CNtlPLGui):
    # public:  (we are all consenting adults here)
    #! Constructor & Destructor
    def __init__(self, arg1):
        pass
    def __init__(self, szName):
        pass
    def __del__(self, arg1):
        pass

    #! Operation
    @abstractmethod
    def Create(self, arg1) -> "RwBool": ...
    @abstractmethod
    def Destroy(self, arg1) -> "VOID": ...

    #! Attribute
    def GetSerial(self, arg1) -> "SERIAL_HANDLE":
        return m_hSerial
    def GetPlace(self, arg1) -> "EPlace":
        return m_ePlace
    def GetSlotIdx(self, arg1) -> "RwInt32":
        return m_nSlotIdx

    #! Event
    @abstractmethod
    def ShowEvent(self, msg) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    #! Implement
    def CaptureMouseDown(self, key) -> "VOID": ...

    #! Variables
    self.m_hSerial: "SERIAL_HANDLE" = None
    self.m_ePlace: "EPlace" = None
    self.m_nSlotIdx: "RwInt32" = None

CIconPopupGui = object  # forward declaration (python: "what is a forward declaration")

class CIconPopupItem:
    # public:  (we are all consenting adults here)
    #! Constructor & Destructor
    def __init__(self, pIconPopup, pButton, eWork): ...
    def __del__(self, arg1): ...

    #! Attribute
    def SetPosition(self, nX, nY) -> "VOID": ...
    def SetColor(self, dwColorUp, dwColorDown, dwColorFoc, dwColorDis) -> "VOID": ...
    def Show(self, bShow) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Callback
    def OnClick(self, pComponent) -> "VOID": ...

    self.m_slotClick: "gui.CSlot" = None

    #! Variables
    self.m_pIconPopup: "CIconPopupGui" = None
    self.m_eWork: "EIconPopupWork" = None

    self.m_pButton: "gui.CButton" = None

class CIconPopupGui(CPopupGui):
    # public:  (we are all consenting adults here)
    #! Constructor & Destructor
    def __init__(self, arg1): ...
    def __init__(self, szName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    #! Attribute
    def GetScreenRect(self, arg1) -> "CRectangle":
        return m_pThis.GetScreenRect()

    #! Event
    def ShowEvent(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation
    def Init(self, arg1) -> "VOID": ...
    def SelectItem(self, pItem) -> "VOID": ...
    def SetColor(self, pItem, dwColorUp, dwColorDown, dwColorFoc, dwColorDis) -> "VOID": ...
    def CalcRect(self, nXPos, nYPos) -> "VOID": ...
    def ResetItem(self, arg1) -> "VOID": ...

    def GetPopupMenuName(self, num) -> "WCHAR": ...
    def GetPopupMenuTooltip(self, num) -> "WCHAR": ...


    #! Callback
    def OnCaptureMouseDown(self, key) -> "VOID": ...
    def OnCaptureKeyUp(self, pComponent, pInputDevice, key) -> "VOID": ...

    self.m_slotCaptureMouseDown: "gui.CSlot" = None
    self.m_slotCaptureKeyUp: "gui.CSlot" = None

    #! Variables
    self.m_apMenu = [None] * NUM_PMW  # was CIconPopupItem[NUM_PMW]

    self.m_nSeletecItemCount: "RwInt32" = None

CALCPOPUP_MAX_CIPHER = 10

class CCalcPopupGui(CPopupGui):
    # public:  (we are all consenting adults here)
    #! Enumuration
    class BUTTONINDEX(IntEnum):
        BUTTON_CLEAR = 10
        BUTTON_OK = auto()
        NUM_BUTTON = auto()

    #! Constructor & Destructor
    def __init__(self, arg1): ...
    def __init__(self, szName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Show(self, bShow) -> "VOID": ...

    #! Event
    def ShowEvent(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation
    def Init(self, arg1) -> "VOID": ...

    #! Callback
    def OnButtonClick(self, pComponent) -> "VOID": ...
    def OnButtonClearClick(self, pComponent) -> "VOID": ...
    def OnButtonOkClick(self, pComponent) -> "VOID": ...
    def OnCaptureMouseDown(self, key) -> "VOID": ...

    def OnCaptureKeyDown(self, pComponent, pInputDevice, key) -> "VOID": ...
    def OnCaptureKeyUp(self, pComponent, pInputDevice, key) -> "VOID": ...

    self.m_slotButton = [None] * NUM_BUTTON  # was gui.CSlot[NUM_BUTTON]
    self.m_slotCaptureMouseDown: "gui.CSlot" = None

    self.m_slotCaptureKeyDown: "gui.CSlot" = None
    self.m_slotCaptureKeyUp: "gui.CSlot" = None

    #! Variables
    self.m_apButton = [None] * NUM_BUTTON  # was gui.CButton[NUM_BUTTON]
    self.m_pStaticBox: "gui.CStaticBox" = None
    self.m_uiValue: "RwUInt32" = None
    self.m_uiMaxValue: "RwUInt32" = None
    self.m_bAllowNull: "bool" = None

# #endif//__POPUP_MENU_GUI_H__

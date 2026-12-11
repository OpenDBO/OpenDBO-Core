# -*- coding: utf-8 -*-
"""
DboClient/Client/VirtualKeyboardGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/VirtualKeyboardGui.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from eventtimer import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)

class CVirtualKeyboardGui(CNtlPLGui):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...


    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)


    def OnClickCloseBtn(self, pComponent) -> "VOID": ...
    def OnClickCapsLockBtn(self, pComponent) -> "VOID": ...

    def OnClickBackSpace(self, pComponent) -> "VOID": ...
    def OnClickAllDelete(self, pComponent) -> "VOID": ...

    def OnClickKey(self, pComponent) -> "VOID": ...

    def GetVirtualKeyboardString(self, index, isCapsLock) -> "str": ...

    # protected:  (we are all consenting adults here)

    self.m_slotCloseButton: "gui.CSlot" = None
    self.m_slotCapLockBtn: "gui.CSlot" = None
    self.m_slotBackSpaceBtn: "gui.CSlot" = None
    self.m_slotAllDeleteBtn: "gui.CSlot" = None
    self.m_slotClickKeyBtn = [None] * 50  # was gui.CSlot[50]

    self.m_pCapsLockButton: "gui.CButton" = None
    self.m_pBackSpaceButton: "gui.CButton" = None
    self.m_pAllDeleteButton: "gui.CButton" = None
    self.m_pCloseButton: "gui.CButton" = None

    self.m_pBtnKey = [None] * 50  # was gui.CButton[50]


    self.m_bIsCapLock: "RwBool" = None

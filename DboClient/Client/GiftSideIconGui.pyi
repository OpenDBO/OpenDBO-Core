# -*- coding: utf-8 -*-
"""
DboClient/Client/GiftSideIconGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/GiftSideIconGui.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# dbo
from SideIconGui import *  # noqa: F403 (it is fine)

#
# \ingroup Client
# \brief Gift Shop (Wagu Point Shop) side icon
class CGiftSideIconGui(CSideIconBase, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def OnIconButtonClicked(self, pComponent) -> "VOID": ...
    def OnSideViewClosed(self) -> "VOID": ...
    def Show(self, bShow) -> None: ...

    # protected:  (we are all consenting adults here)
    def HandleEvents(self, msg) -> "VOID": ...
    def OnMouseEnter(self, pComponent) -> None: ...
    def OnMouseLeave(self, pComponent) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_slotGiftBtn: "gui.CSlot" = None
    self.m_slotGiftMouseEnter: "gui.CSlot" = None
    self.m_slotGiftMouseLeave: "gui.CSlot" = None
    self.m_pBtnGift: "gui.CButton" = None

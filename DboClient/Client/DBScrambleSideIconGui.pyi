# -*- coding: utf-8 -*-
"""
DboClient/Client/DBScrambleSideIconGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/DBScrambleSideIconGui.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# dbo
from SideIconGui import *  # noqa: F403 (it is fine)

#
# \ingroup Client
# \brief Dragonball scramble side icon
#
# Visible while the scramble runs on the current channel. Clicking it opens the join confirmation,
# the tooltip tells whether the avatar takes part.
class CDBScrambleSideIconGui(CSideIconBase, RWS.CEventHandler):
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

    def UpdateToolTip(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_slotClicked: "gui.CSlot" = None
    self.m_pBtnIcon: "gui.CButton" = None

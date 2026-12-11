# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DBScrambleConfirmGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DBScrambleConfirmGui.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

#
# \ingroup Client
# \brief Dragonball scramble join dialog
#
# Explains how the battle dragonballs are won and lost. Accepting asks for a last confirmation
# (DST_DRAGONBALL_SCRAMBLE_JOIN_CONFIRM_MSGBOX) before the join request is sent.
class CDBScrambleConfirmGui(CNtlPLGui):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    # protected:  (we are all consenting adults here)
    def OnOkButtonClicked(self, pComponent) -> None: ...
    def OnCloseButtonClicked(self, pComponent) -> None: ...

    def SetText(self, pcComponent, pcStringKey) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_slotOk: "gui.CSlot" = None
    self.m_slotCancel: "gui.CSlot" = None
    self.m_slotClose: "gui.CSlot" = None

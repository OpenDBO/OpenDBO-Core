# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/CustomItems.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/CustomItems.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# CustomItems.h : property grid items only the DTEditor panes use
#
# The generic items (spin, file box, offset...) are in ToolUI/PropertyGridItems.h.

# pragma once: Python only imports a module once, so this is now a feature

from PropertyGridItems import *  # noqa: F403 (it is fine)

#
# \ingroup DTEditor
# \brief A button of the property grid: it is on or off and says so in its value
#
# A click toggles it and goes to the pane like an edit of the item, with the id of the item.
# The panes use it to ask for a click in the world view: they read GetBool and put it off again
# when the click came.
class CCustomItemButton(CPropertyGridItem):
    # public:  (we are all consenting adults here)
    def __init__(self, strCaption, bFullRowButton, bValue): ...

    def GetBool(self) -> "BOOL":
        return m_bValue
    def SetBool(self, bValue) -> None: ...

    # protected:  (we are all consenting adults here)
    def OnClickValue(self, uiMsg, point) -> "BOOL": ...
    def OnDblClick(self, point) -> "BOOL": ...

    # private:  (we are all consenting adults here)
    def Toggle(self) -> None: ...
    def ShowValue(self) -> None: ...

    self.m_bValue: "BOOL" = None

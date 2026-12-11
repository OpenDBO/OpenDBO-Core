# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SCSGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/SCSGui.h` (20 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from GuiLineTree import *  # noqa: F403 (it is fine)

class SCSGui(CNtlPLGui, RWS.CEventHandler):
    # protected:  (we are all consenting adults here)

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    # event
    def HandleEvents(self, msg) -> None: ...
    def SwitchDialog(self, bOpen) -> "RwInt32": ...

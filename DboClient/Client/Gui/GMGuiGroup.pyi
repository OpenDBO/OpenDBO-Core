# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GMGuiGroup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/GMGuiGroup.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: GMGuiGroup.h
# Author		: Haesung, Cho
# Copyright		: (주)NTL
# Date			: 2008. 11. 18
# Abstract		:
#
# Desc			: GM Mode로 들어갔을 때 사용되는 Gui의 Group

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

#
# \ingroup GM의 Gui Group

CGMQuickSlotGui = object  # forward declaration (python: "what is a forward declaration")

class CGMGuiGroup(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def HandleEvents(self, msg) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pGMQuickSlot: "CGMQuickSlotGui" = None

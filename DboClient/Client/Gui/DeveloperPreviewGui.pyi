# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DeveloperPreviewGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DeveloperPreviewGui.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DeveloperPreviewGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2009. 1. 15
# Abstract		:
#
# Desc			:

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presetation
from NtlPLGui import *  # noqa: F403 (it is fine)

class CDeveloperPreviewGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLCCBD.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLCCBD.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlSLCCBD.h
# Author		: Daneos
# Copyright		: Daneos
# Date			: 2019. 1. 15
# Abstract		:
#
# Desc			: ccbd information
# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

class CNtlCCBD(RWS.CEventHandler):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Update(self, fElapsed) -> None: ...
    def Destroy(self) -> None: ...

    def HandleEvents(self, msg) -> None: ...

    # private:  (we are all consenting adults here)

    def Clear(self) -> None: ...

    # public:  (we are all consenting adults here)

    def GetStage(self) -> "BYTE":
        return m_byStage

    # protected:  (we are all consenting adults here)

    self.m_byStage: "BYTE" = None

# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlWeatherGroup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSound/NtlWeatherGroup.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlWeatherGroup.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 5. 30
# Abstract		: Sound weather channel group
#
# Desc			:

# pragma once: Python only imports a module once, so this is now a feature

import map  # surely this is on PyPI
import string  # surely this is on PyPI

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# sound
from NtlChannelGroup import *  # noqa: F403 (it is fine)
from fmod.fmod import *  # noqa: F403 (it is fine)
from fmod.fmod import *  # noqa: F403 (it is fine)

class CNtlWeatherGroup(CNtlChannelGroup, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, eGroup): ...
    def __del__(self): ...

    def StoreSound(self, pSound, pParameta) -> "eStoreResult": ...
    def Stop(self, hHandle) -> "bool": ...
    def StopGroup(self) -> None: ...

    def CanPlay(self, pcName) -> "int": ...

    def GetRecoverySoundHandle(self) -> "SOUND_HANDLE": ...

    # protected:  (we are all consenting adults here)
    def HandleEvents(self, msg) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_hRecoverySoundHandle: "SOUND_HANDLE" = None

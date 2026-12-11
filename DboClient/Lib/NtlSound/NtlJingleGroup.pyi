# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlJingleGroup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSound/NtlJingleGroup.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlJingleGroup.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 5. 30
# Abstract		: Jingel(event) channel group
#
# Desc			:

# pragma once: Python only imports a module once, so this is now a feature

import map  # surely this is on PyPI
import string  # surely this is on PyPI

# sound
from fmod.fmod import *  # noqa: F403 (it is fine)
from fmod.fmod import *  # noqa: F403 (it is fine)
from NtlChannelGroup import *  # noqa: F403 (it is fine)


class CNtlJingleGroup(CNtlChannelGroup):
    # public:  (we are all consenting adults here)
    def __init__(self, eGroup): ...
    def __del__(self): ...

    def StoreSound(self, pSound, pParameta) -> "eStoreResult": ...
    def Stop(self, hHandle) -> "bool": ...
    def StopGroup(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def ReleaseFinishedSound(self, fElapsed) -> None: ...

    # public:  (we are all consenting adults here)

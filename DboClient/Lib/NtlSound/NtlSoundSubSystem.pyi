# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlSoundSubSystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSound/NtlSoundSubSystem.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlSoundManaager.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2009. 1. 16
# Abstract		:
#
# Desc			: 사운드 서브 시스템 컨테이너

# pragma once: Python only imports a module once, so this is now a feature

CNtlSoundEventHandler = object  # forward declaration (python: "what is a forward declaration")


class CNtlSoundSubSystem:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_pSoundEventHandler: "CNtlSoundEventHandler" = None

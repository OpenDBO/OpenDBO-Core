# -*- coding: utf-8 -*-
"""
DboClient/Tool/Launcher/NtlRtPatcher.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Launcher/NtlRtPatcher.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlRtPatcher.h
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2007. 2. 5.
# Abstract		:
#
# Desc         : Patch Data를 Patch를 한다.(RtPatch 전용)
#
# pragma once: Python only imports a module once, so this is now a feature
from patchwin import *  # noqa: F403 (it is fine)
from NtlPatcher import *  # noqa: F403 (it is fine)
from NtlEventPatcher import *  # noqa: F403 (it is fine)

class CNtlRtPatcher(CNtlPatcher):
    # protected:  (we are all consenting adults here)
    def __init__(self): ...
    def __init__(self, rhs):
        pass


    # public:  (we are all consenting adults here)
    def __del__(self): ...

    def DoAction(self, pszDestPatchPath, pszCurFullPatchFileName) -> "BOOL": ...

    def GetInstance(self) -> "CNtlPatcher":
        if s_pInstance == None:
            s_pInstance = CNtlRtPatcher

        ASSERT(s_pInstance != None)
        return s_pInstance

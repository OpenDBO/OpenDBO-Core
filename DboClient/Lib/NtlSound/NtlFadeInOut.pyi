# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlFadeInOut.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSound/NtlFadeInOut.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlFadeInOut.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2006. 7. 12
# Abstract		: Fade In/Out Effect
#
# Desc			: Channel, ChannelGroup에 Effect를 적용할 수 있다
#
# FMOD System에서 Fade In/Out Effect를 제공하지 않아서
# 따로 구현하였다.

# pragma once: Python only imports a module once, so this is now a feature

import list  # surely this is on PyPI
from ceventhandler import *  # noqa: F403 (it is fine)
from fmod.fmod import *  # noqa: F403 (it is fine)

CNtlSound = object  # forward declaration (python: "what is a forward declaration")
CNtlChannelGroup = object  # forward declaration (python: "what is a forward declaration")

dFADE_STOP_FLAG_NOT_NOTIFY = 0x01

class CNtlFadeInOut(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def CreateInstance(self) -> "bool": ...
    def DestroyInstance(self) -> None: ...
    def GetInstance(self) -> "CNtlFadeInOut":
        return m_pInstance

    def __init__(self): ...
    def __del__(self): ...

    def FadeIn(self, pSound, fDestVolume, ulTime) -> None: ...
    def FadeIn(self, pChannelGroup, fDestVolume, ulTime) -> None: ...

    def FadeOut(self, pSound, fDestVolume, ulTime) -> None: ...
    def FadeOut(self, pChannelGroup, fDestVolume, ulTime) -> None: ...

    def StopImmediately(self, m_pFMODChannel, byFlag=0) -> None: ...
    def StopImmediately(self, pChannelGroup, byFlag=0) -> None: ...

    # protected:  (we are all consenting adults here)
    def HandleEvents(self, msg) -> "VOID": ...

    # public:  (we are all consenting adults here)
    self.m_pInstance: "CNtlFadeInOut" = None

def GetFadeInOut() -> "CNtlFadeInOut":
    return CNtlFadeInOut.GetInstance()

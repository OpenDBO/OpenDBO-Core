# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlSoundEventGenerator.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSound/NtlSoundEventGenerator.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSoundEventGenerator.h
# Author		: Hong Sungbock
# Copyright	: (주)NTL
# Date			: 2007. 5. 29
# Abstract		: Ntl sound event generator
#
# Desc         :
#

# pragma once: Python only imports a module once, so this is now a feature

from NtlSoundEvent import *  # noqa: F403 (it is fine)
from NtlSoundDefines import *  # noqa: F403 (it is fine)

CNtlSound = object  # forward declaration (python: "what is a forward declaration")
sFadeInOut = object  # forward declaration (python: "what is a forward declaration")

class CNtlSoundEventGenerator:
    # public:  (we are all consenting adults here)
    def SendReleaseSound(self, pSound) -> None: ...

    def SendFinishFade(self, fadeInOut) -> None: ...

    def SendDSPEvent(self, byType) -> None: ...

    def SendEventMusic(self, byType) -> None: ...

    def SendMusicRestItem(self, byChannelGroup, fRestTime, byBGMType=BGM_TYPE_LOCAL_THEME) -> None: ...

    def SendKnockdown(self, bKnockdown) -> None: ...

    def SendMinMaxRate(self, fMinMaxRate) -> None: ...

    def SendRangeBGM_AddList(self, phResultHandle, pcFileName, fRadius, pPosition) -> None: ...

    def SendRangeBGM_DelList(self, hSound) -> None: ...

    def SendRangeBGM_ChangeParam(self, hSound, pcFileName, fRadius, pPosition) -> None: ...

    def SendShareBGM_AddList(self, pcFileName) -> None: ...

    def SendShareBGM_DeleteAllList(self) -> None: ...

    def SendShareBGM_PlayRate(self, fRate) -> None: ...

    def SendReleaseObjectGroup(self) -> None: ...

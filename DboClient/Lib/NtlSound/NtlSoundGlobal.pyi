# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlSoundGlobal.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSound/NtlSoundGlobal.h` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

import set  # surely this is on PyPI


SET_ERRORMSG = set
SET_SOUNDHANDLE = set


class CNtlSoundGlobal:
    # public:  (we are all consenting adults here)
    self.m_pInstance: "CNtlSoundGlobal" = None

    self.m_pFMODSystem: "FMOD.System" = None  #/< FMOD::System 인스턴스

    self.m_strFilePath: "str" = None
    self.m_fMinMaxRate: "float" = None
    self.m_tMasterVolume: "sNtlVolume" = None

    self.m_setMsgError: "SET_ERRORMSG" = None  # 같은 에러 메세지를 걸러내기 위한 전역 변수
    self.m_setPlayingSoundHandle: "SET_SOUNDHANDLE" = None

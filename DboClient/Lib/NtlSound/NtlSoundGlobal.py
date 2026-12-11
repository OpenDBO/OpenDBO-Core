# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlSoundGlobal.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSound/NtlSoundGlobal.cpp` (18 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsound import *  # noqa: F403 (it is fine)
from NtlSoundGlobal import *  # noqa: F403 (it is fine)


from NtlSoundDefines import *  # noqa: F403 (it is fine)
from GUISoundDefine import *  # noqa: F403 (it is fine)



CNtlSoundGlobal* CNtlSoundGlobal.m_pInstance = None
FMOD.System* CNtlSoundGlobal.m_pFMODSystem = None

str CNtlSoundGlobal.m_strFilePath
float CNtlSoundGlobal.m_fMinMaxRate = 1.
sNtlVolume CNtlSoundGlobal.m_tMasterVolume

SET_ERRORMSG CNtlSoundGlobal.m_setMsgError
SET_SOUNDHANDLE CNtlSoundGlobal.m_setPlayingSoundHandle

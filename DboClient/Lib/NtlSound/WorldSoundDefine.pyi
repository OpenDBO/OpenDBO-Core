# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/WorldSoundDefine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSound/WorldSoundDefine.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: WorldSoundDefine.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2009. 4. 1
# Abstract		:
#
# Desc			: 3D World에서 쓰이는 사운드 파일의 이름을 정의

# pragma once: Python only imports a module once, so this is now a feature

from NtlSoundManager import *  # noqa: F403 (it is fine)


# 포포스톤에 바인딩 할 때
WORLD_SOUND_POPOSTONE = "System\\GENERAL_Binding.wav"

# 체크 포인트에 도착했을때 사운드
WORLD_SOUND_CHECKPOINT = "System\\GENERAL_Checkpoint.wav"

# 스카우터
WORLD_SOUND_SCOUTER_ON = "System\\GENERAL_Scouter_On.wav"
WORLD_SOUND_SCOUTER_OFF = "System\\GENERAL_Scouter_Off.wav"
WORLD_SOUND_SCOUTER_LOOP = "System\\GENERAL_Scouter_Loop.wav"

# LP가 위험상태일때 재생되는 사운드
WORLD_SOUND_HEART_BEAT = "System\\GENERAL_Heart_Beat.wav"

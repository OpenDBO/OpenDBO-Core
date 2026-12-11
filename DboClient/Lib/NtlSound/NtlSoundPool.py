# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlSoundPool.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSound/NtlSoundPool.cpp` (18 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsound import *  # noqa: F403 (it is fine)
from NtlSoundEvent import *  # noqa: F403 (it is fine)


g_EventSoundReleaseSound: "RWS.CEventId" = None  # 한 개 채널의 사운드가 해제되었다

g_EventSoundFinishFade: "RWS.CEventId" = None  # 페이드 인/아웃이 끝났다

g_EventSoundDSP: "RWS.CEventId" = None  # 효과음 관련 이벤트

g_EventSoundEventMusic: "RWS.CEventId" = None  # 이벤트음악 채널 이벤트

g_EventSoundRestTime: "RWS.CEventId" = None  # 반복되는 음악의 다음 플레이까지 휴식 시간

g_EventSoundKnockdown: "RWS.CEventId" = None  # 넉다운 될 때

g_EventSoundMinMaxRate: "RWS.CEventId" = None  # 3D 사운드의 전체 Min, Max값을 바꾼다

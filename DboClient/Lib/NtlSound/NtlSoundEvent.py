# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlSoundEvent.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSound/NtlSoundEvent.cpp` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Goku would have wanted this.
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

g_EventSoundEventMusic: "RWS.CEventId" = None  # 채널 이벤트

g_EventSoundRestTime: "RWS.CEventId" = None  # 반복되는 음악의 다음 플레이까지 휴식 시간

g_EventSoundKnockdown: "RWS.CEventId" = None  # 넉다운 될 때

g_EventSoundMinMaxRate: "RWS.CEventId" = None  # 3D 사운드의 전체 Min, Max값을 바꾼다

g_EventSoundAddListRangeBGM: "RWS.CEventId" = None  # Range BGM을 리스트에 추가

g_EventSoundDelListRangeBGM: "RWS.CEventId" = None  # Range BGM을 리스트에서 삭제

g_EventSoundChangeListRangeBGM: "RWS.CEventId" = None  # Range BGM의 값을 변경

g_EventSoundAddListShareBGM: "RWS.CEventId" = None  # Shard BGM을 리스트에 추가

g_EventSoundDeleteAllListShareBGM: "RWS.CEventId" = None  # Shard BGM을 리스트에서 모두 삭제

g_EventSoundShareBGMPlayRate: "RWS.CEventId" = None  # Shard BGM을 플레이 할 수 있는 확률 조절

g_EventSoundReleaseObjectGroup: "RWS.CEventId" = None  # Turn off all sounds in the Object Group

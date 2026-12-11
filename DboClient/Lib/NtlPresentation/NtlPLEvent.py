# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLEvent.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLEvent.cpp` (70 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)


#Animation Event
g_EventAnimEnd: "RWS.CEventId" = None  #Animation이 끝났을 경우
g_EventAnimHit: "RWS.CEventId" = None  #Animation Attack Event
g_EventAnimFootStep: "RWS.CEventId" = None  #Running 중 Character 발바닥이 땅에 닿을때
g_EventWeightTime: "RWS.CEventId" = None  #Animation WeightTimeEvent
g_EventSubWeaponActive: "RWS.CEventId" = None  #sub weapon을 active 시킨다 ( 예 : 등에 차고 있는 칼을 뽑는다. )
g_EventSubWeaponDeActive: "RWS.CEventId" = None  #sub weapon을 deactive 시킨다 ( 예 : 뽑았던 칼을 다시 등에 찬다. )
g_EventSummon: "RWS.CEventId" = None  #summmon active 시킨다.( 소환수가 소환물을 소환시키는 timing event. )
g_EventAlpha: "RWS.CEventId" = None  # Alpha Fade용 이벤트
g_EventAnimTMQ: "RWS.CEventId" = None  # TMQ 연출용 이벤트
g_EventExplosion: "RWS.CEventId" = None  # 폭발 이벤트
g_EventAnimPostEffect: "RWS.CEventId" = None  # Post Effect Event
g_EventAnimDirect: "RWS.CEventId" = None  # 연출 이벤트
g_EventAnimColorChange: "RWS.CEventId" = None  # 색상변경 이벤트
g_EventAnimStretch: "RWS.CEventId" = None  # 팔늘리기 이벤트
g_EventAnimTrigger: "RWS.CEventId" = None  # 트리거 이벤트
g_EventAnimSkillCancel: "RWS.CEventId" = None  # anim cancel point


# world field switching effects
NPEI_IS_ANOTHER_FIELD_CHANGED: "RWS.CEventId" = None
NPEI_IS_ANOTHER_FIELD_CHANGED_WITHOUT_DELAY: "RWS.CEventId" = None

NPEI_IS_ANOTHER_BLOCK_CHANGED: "RWS.CEventId" = None
NPEI_IS_ANOTHER_BLOCK_CHANGED_WITHOUT_DELAY: "RWS.CEventId" = None

NPEI_IS_ANOTHER_OBJECT_CHANGED: "RWS.CEventId" = None
NPEI_IS_ANOTHER_OBJECT_CHANGED_WITHOUT_DELAY: "RWS.CEventId" = None

NPEI_IS_ANOTHER_SECTOR_CHANGED_WITHOUT_DELAY: "RWS.CEventId" = None
NPEI_IS_MAPNAME_CHANGE: "RWS.CEventId" = None


# trigger
g_EventTriDoodads: "RWS.CEventId" = None  # 트리거 맵오브젝들이 로딩 또는 삭제될때


# Event Object
g_EventCreateEventObject: "RWS.CEventId" = None  #/< 이벤트 오브젝트가 로딩 또는 삭제 될때
g_EventThreadLoadingComplete: "RWS.CEventId" = None  # 엔티티의 스레드 로딩이 끝났음을 통지하는 이벤트


# gui event
g_EventResize: "RWS.CEventId" = None  # Resize client window

g_EventCinematicViewShow: "RWS.CEventId" = None
g_EventCinematicBalloon: "RWS.CEventId" = None
g_EventCinematicFlash: "RWS.CEventId" = None
g_EventCinematicEcho: "RWS.CEventId" = None
g_EventResetCinematic: "RWS.CEventId" = None  # Cinematic Action을 Reset한다. GUI에서만 호출


g_EventCinematicFadeOut: "RWS.CEventId" = None  # 시네마틱 연출 시작
g_EventCinematicFadeIn: "RWS.CEventId" = None  # 시네마틱 연출 종료

g_EventCinematicBreak: "RWS.CEventId" = None  # 시네마틱 연출 break

g_EventShowProfilerGui: "RWS.CEventId" = None  # ProfilerGUI Open/Close

g_EventShowSpectatorBalloon: "RWS.CEventId" = None
g_EventHideAllSpectatorBalloon: "RWS.CEventId" = None

g_EventShowPlayerName: "RWS.CEventId" = None  # PlayerName Entity가 Show/Hide

g_EventDirectPlayCancel: "RWS.CEventId" = None

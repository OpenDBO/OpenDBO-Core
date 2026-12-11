# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlSysEvent.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/NtlSysEvent.cpp` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlcore import *  # noqa: F403 (it is fine)
from NtlSysEvent import *  # noqa: F403 (it is fine)


g_MsgTick: "RWS.CMsg" = None

g_EventUpdateTick: "RWS.CEventId" = None
g_EventSync30UpdateTick: "RWS.CEventId" = None
g_EventSync20UpdateTick: "RWS.CEventId" = None
g_EventSync10UpdateTick: "RWS.CEventId" = None
g_EventRenderTick: "RWS.CEventId" = None

g_EventCreateStage: "RWS.CEventId" = None
g_EventDeleteStage: "RWS.CEventId" = None


g_EventQueueProcessFilter: "RWS.CEventId" = None

# 시스템이 전체모드 <-> 윈도우모드
g_EventToggleFullScreen: "RWS.CEventId" = None

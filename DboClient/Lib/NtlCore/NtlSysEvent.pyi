# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlSysEvent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/NtlSysEvent.h` (112 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlGlobalEvent.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 7. 14
# Abstract		: system event definition.
#
# Desc         :
#

# #ifndef __NTL_SYSTEM_EVENT__  (preprocessor? i barely know her)
__NTL_SYSTEM_EVENT__ = True

from ceventhandler import *  # noqa: F403 (it is fine)

#
# Global System Events

g_MsgTick: "RWS.CMsg" = None

#
# \ingroup SystemEvents
# \page LogicEvents
# \li g_EventUpdateTick
# Sent each g_EventUpdateTick.
g_EventUpdateTick: "RWS.CEventId" = None

#
# \ingroup SystemEvents
# \page LogicEvents
# \li g_EventSync30UpdateTick
# Sent each g_EventSync30UpdateTick.

g_EventSync30UpdateTick: "RWS.CEventId" = None

#
# \ingroup SystemEvents
# \page LogicEvents
# \li g_EventSync20UpdateTick
# Sent each g_EventSync20UpdateTick.
g_EventSync20UpdateTick: "RWS.CEventId" = None

#
# \ingroup SystemEvents
# \page LogicEvents
# \li g_EventSync10UpdateTick
# Sent each g_EventSync10UpdateTick.
g_EventSync10UpdateTick: "RWS.CEventId" = None

#
# \ingroup SystemEvents
# \page RenderEvents
# \li g_EventRenderTick
# Sent each g_EventRenderTick.
g_EventRenderTick: "RWS.CEventId" = None

#
# \ingroup SystemEvents
# \page StageEvents
# \li g_EventCreateStage
# Sent just before each g_EventCreateStage.
g_EventCreateStage: "RWS.CEventId" = None

#
# \ingroup SystemEvents
# \page StageEvents
# \li g_EventCreateStage
# Sent just before each g_EventCreateStage.
g_EventDeleteStage: "RWS.CEventId" = None


#
# \ingroup SystemEvents
# \page StageEvents
# \li g_EventCreateStage
# Sent just before each g_EventCreateStage.
g_EventQueueProcessFilter: "RWS.CEventId" = None

#
# \ingroup SystemEnvets
# \page SystemEvents
# \li g_EventToggleFullScreen
# Sent each g_EventToggleFullScreen when application is toggled.
g_EventToggleFullScreen: "RWS.CEventId" = None

#
# Global System Events Data Structer

#
# Stage Create and Delete event data structer.

@dataclass  # was a struct
class SNtlEventStageData:
    self.chStageName = [None] * 128  # was char[128]

# #endif

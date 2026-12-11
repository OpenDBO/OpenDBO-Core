# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboPacketHandler_GUEventReward.py

Python module, lovingly hand-ported from `DboClient/Client/Main/DboPacketHandler_GUEventReward.cpp` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DboPackethandler_GUEventReward.cpp
# Abstract		: event reward packet handles of the event manager npc
#
# Desc         : port of the tw client handlers

from precomp_dboclient import *  # noqa: F403 (it is fine)
from DboPacketHandler import *  # noqa: F403 (it is fine)

# simulation
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)


def PacketHandler_GUEventRewardLoadInfo(pPacket) -> None:
    # tw: the rewards come first, the load answer completes the list
    CDboEventGenerator.NpcReward(NPC_REWARD_EVENT_LOAD_INFO, pPacket)

def PacketHandler_GUEventRewardLoadRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_EVENT_REWARD_LOAD_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_EVENT_REWARD_LOAD_RES"), True)
        return

    CDboEventGenerator.NpcReward(NPC_REWARD_EVENT_LOAD, pResult)

def PacketHandler_GUEventRewardSelectRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_EVENT_REWARD_SELECT_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_EVENT_REWARD_SELECT_RES"), True)
        return

    CDboEventGenerator.NpcReward(NPC_REWARD_EVENT_SELECT, pResult, pResult.eventTblidx)

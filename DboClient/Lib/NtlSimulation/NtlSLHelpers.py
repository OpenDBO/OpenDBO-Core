# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLHelpers.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLHelpers.cpp` (184 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSLHelpers import *  # noqa: F403 (it is fine)

# shared
from ItemTable import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)

def Helper_GetSLEventDataSize(pMsg) -> "RwInt32":
    iSize = -1

    if pMsg.Id == g_EventNetSendError:
        iSize = 0
    elif pMsg.Id == g_EventKeyboardMove:
        iSize = len(SNtlEventKeyboardMove)
    elif pMsg.Id == g_EventKeyboardMoveStop:
        iSize = 0
    elif pMsg.Id == g_EventCameraShake:
        iSize = len(SNtlEventCameraShake)
    elif pMsg.Id == g_EventActionMapJump:
        iSize = 0
    elif pMsg.Id == g_EventActionMapAirJump:
        iSize = 0
    elif pMsg.Id == g_EventActionMapSitAndStand:
        iSize = 0
    elif pMsg.Id == g_EventActionMapSkillUse:
        iSize = len(SNtlEventActionMapSkillUse)
    elif pMsg.Id == g_EventActionMapHTBUse:
        iSize = len(SNtlEventActionMapHTBUse)
    elif pMsg.Id == g_EventActionMapItemUse:
        iSize = len(SNtlEventActionMapItemUse)
    elif pMsg.Id == g_EventTerrainClick:
        iSize = len(SNtlEventTerrainClick)
    elif pMsg.Id == g_EventSobTargetSelect:
        iSize = len(SNtlEventSobTargetSelect)
    elif pMsg.Id == g_EventSobTargetSelectRelease:
        iSize = len(SNtlEventSobTargetSelectRelease)
    elif pMsg.Id == g_EventSobAttackSelect:
        iSize = len(SNtlEventSobAttackSelect)
    elif pMsg.Id == g_EventSobGotFocus:
        iSize = len(SNtlEventSobGotFocus)
    elif pMsg.Id == g_EventSobLostFocus:
        iSize = len(SNtlEventSobLostFocus)
    elif pMsg.Id == g_EventSobCreate:
        iSize = len(SNtlEventSobBaseCreate)
    elif pMsg.Id == g_EventSobDelete:
        iSize = len(SNtlEventSobDelete)
    elif pMsg.Id == g_EventSobMove:
        iSize = len(SNtlEventSobMove)
    elif pMsg.Id == g_EventSobSecondDestMove:
        iSize = len(SNtlEventSobSecondDestMove)
    elif pMsg.Id == g_EventSobMoveStop:
        iSize = len(SNtlEventSobMoveStop)
    elif pMsg.Id == g_EventSobAdjustMove:
        iSize = len(SNtlEventSobAdjustMove)
    elif pMsg.Id == g_EventSobFollowMove:
        iSize = len(SNtlEventSobFollowMove)
    elif pMsg.Id == g_EventSobItemMove:
        iSize = len(SNtlEventSobItemMove)
    elif pMsg.Id == g_EventSobAttack:
        iSize = len(SNtlEventSobAttack)
    elif pMsg.Id == g_EventSobSpecialAttack:
        iSize = len(SNtlEventSobSpecialAttack)
    elif pMsg.Id == g_EventSobHit:
        iSize = len(SNtlEventSobHit)
    elif pMsg.Id == g_EventSobAttackFollow:
        iSize = len(SNtlEventSobAttackFollow)
    elif pMsg.Id == g_EventSobAttackMode:
        iSize = len(SNtlEventSobAttackMode)
    elif pMsg.Id == g_EventSobJump:
        iSize = len(SNtlEventSobJump)
    elif pMsg.Id == g_EventSobSit:
        iSize = len(SNtlEventSobSit)
    elif pMsg.Id == g_EventSobSkillCasting:
        iSize = len(SNtlEventSobSkillCasting)
    elif pMsg.Id == g_EventSobSkillCancel:
        iSize = len(SNtlEventSobSkillCancel)
    elif pMsg.Id == g_EventSobSkillAction:
        iSize = len(SNtlEventSobSkillAction)
    elif pMsg.Id == g_EventSobInfoUpdate:
        iSize = len(SNtlEventSobInfoUpdate)
    elif pMsg.Id == g_EventSobNpcCommunity:
        iSize = len(SNtlEventSobNpcCommunity)
    elif pMsg.Id == g_EventSobTargetInfoUpdate:
        iSize = len(SNtlEventSobTargetInfoUpdate)
    elif pMsg.Id == g_EventSobVehicleEngine:
        iSize = len(SNtlEventSobVehicleEngine)
    elif pMsg.Id == g_EventSobAirJump:
        iSize = len(SNtlEventSobAirJump)
    elif pMsg.Id == g_EventSobAirAccel:
        iSize = len(SNtlEventSobAirAccel)
    elif pMsg.Id == g_EventSobAnimPlay:
        iSize = len(SNtlEventSobAnimPlay)

    return iSize

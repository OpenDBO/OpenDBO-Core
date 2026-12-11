# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboPacketHandler_GUHoipoiMix.py

Python module, lovingly hand-ported from `DboClient/Client/Main/DboPacketHandler_GUHoipoiMix.cpp` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DboPackethandler_GUHoipoiMix.cpp
# Author		: HaeSung, Cho
# Copyright		: (주)NTL
# Date			: 2009. 1. 8
# Abstract		: 호이포이 믹스 캡슐 관련 핸들러
#
# Desc         :

from precomp_dboclient import *  # noqa: F403 (it is fine)
from DboPacketHandler import *  # noqa: F403 (it is fine)

# shared
from ItemTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)

# simulation
from NtlNetSender import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)

# Client
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)


def PacketHandler_GUHoipoiMixRecipeRegNfy(pPacket) -> None:
    pNotify = pPacket

    GetAlarmManager().FormattedAlarmMessage( "DST_HOIPOIMIX_REGISTER_RECIPE", False, None, Logic_GetHoipoiMixRecipeName( pNotify.recipeTblidx ) )
    CNtlSLEventGenerator.HoipoiMixRecipeReg( pNotify.recipeTblidx )

def PacketHandler_GUHoipoiMixItemMakeRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_HOIPOIMIX_ITEM_CREATE_RES)

    pResult = pPacket

    CDboEventGenerator.HoipoiMixItemMake( pResult.wResultCode, pResult.itemTblidx, pResult.objHandle, pResult.recipeTblidx, pResult.itemHandle )

    CNtlSLEventGenerator.TSHoipoiMix()

def PacketHandelr_GUHoipoiMixItemRecipeInfo(pPacket) -> None:
    pInfo = pPacket

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()

    if pSobAvatar:
        CNtlSLEventGenerator.HoipoiMixItemRecipeInfo( pInfo.wCount, void(pInfo.asRecipeData) )
    else:
        pRecipeInfo = GetNtlSLGlobal().GetAvatarRecipeInfo()
        memcpy( pRecipeInfo.asRecipeData, pInfo.asRecipeData, len(sRECIPE_DATA) * pInfo.wCount)
        pRecipeInfo.wCount = pInfo.wCount

def PacketHandler_GUHoipoiMixItemMakeExpNfy(pPacket) -> None:
    pNotify = pPacket

    CNtlSLEventGenerator.HoipoiMixItemMakeExp( pNotify.dwCurExp, pNotify.byCurLevel, pNotify.dwExpGained )

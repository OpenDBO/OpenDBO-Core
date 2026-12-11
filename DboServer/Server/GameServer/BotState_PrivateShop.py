# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotState_PrivateShop.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotState_PrivateShop.cpp` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotState_PrivateShop import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from privateshop import *  # noqa: F403 (it is fine)


def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CCharState(CHARSTATE_PRIVATESHOP, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    CCharState.OnEnter()

def OnExit(self) -> None:
    CCharState.OnExit()

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    CCharState.OnUpdate(dwTickDiff, fMultiple)
    #((void(__fastcall *)(CBot *, _QWORD))v7->m_pParent->vfptr[4].__vecDelDtor)(v7->m_pParent, dwTickTime);
    #((void(__fastcall *)(CBot *, _QWORD))v7->m_pParent->vfptr[3].SendPacket)(v7->m_pParent, v8);
    return 0

def OnObjectMsg(self, pObjectMsg) -> "int":
    return 0

def CanTransition(self, stateID) -> "bool":
    if stateID == CHARSTATE_STANDING:
        return True

    return False

def CopyTo(self, pStateDetail) -> "int":
    pShop = (m_pParent).GetPrivateShop()
    if pShop:
        pStateDetail.sCharStatePrivateShop.sSummaryPrivateShopData.bIsOwnerEmpty = pShop.GetShopData().sSummaryPrivateShopData.bIsOwnerEmpty
        pStateDetail.sCharStatePrivateShop.sSummaryPrivateShopData.byShopState = pShop.GetShopData().sSummaryPrivateShopData.byShopState
        wcscpy_s(pStateDetail.sCharStatePrivateShop.sSummaryPrivateShopData.wcPrivateShopName, NTL_MAX_PRIVATESHOP_NAME_IN_UNICODE + 1, pShop.GetShopData().sSummaryPrivateShopData.wcPrivateShopName)

    return None

def CopyFrom(self, pStateDetail) -> None:
    pass  # TODO(snake): port the rest of this

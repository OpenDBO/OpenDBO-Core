# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/NtlClientService.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/NtlClientService.cpp` (82 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿#include "StdAfx.h"
from NtlClientService import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CNtlSecSol
#
#////////////////////////////////////////////////////////////////////////


def PushEvent(self, uiEvent, uiData) -> None:
    sEvent: "sSEC_EVENT" = None
    sEvent.uiEvent = uiEvent
    sEvent.uiData = uiData

    m_listEvent.push_back( sEvent )

def PopEvent(self, uiEvent, uiData) -> "bool":
    if m_listEvent.empty():
        return False

    uiEvent = m_listEvent.front().uiEvent
    uiData = m_listEvent.front().uiData

    m_listEvent.pop_front()

    return True


#////////////////////////////////////////////////////////////////////////
#
# CNtlService_CTTW
#
#////////////////////////////////////////////////////////////////////////


def CreateSecSol(self) -> "bool":
    if m_pSecSol:
        return True

    # Retail: new CNtlSecSol_NProtect (nProtect GameGuard, "DragonBallKR").
    m_pSecSol = CNtlSecSol

    return m_pSecSol.Create()

def DeleteSecSol(self) -> None:
    if m_pSecSol:
        m_pSecSol.Delete()

        del m_pSecSol
        m_pSecSol = None


#////////////////////////////////////////////////////////////////////////
#
# GetServiceInterface
#
#////////////////////////////////////////////////////////////////////////


def GetServiceInterface() -> "INtlClientService":
    s_clService: "CNtlService_CTTW" = None

    return &s_clService

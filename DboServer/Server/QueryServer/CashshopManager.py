# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/CashshopManager.py

Python module, lovingly hand-ported from `DboServer/Server/QueryServer/CashshopManager.cpp` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from CashshopManager import *  # noqa: F403 (it is fine)
from QueryServer import *  # noqa: F403 (it is fine)
from Repository.CashShopRepository import *  # noqa: F403 (it is fine)


def __init__(self):
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Init(self) -> None:
    m_qwLastProductId = 0

    result = g_pCashShopRepository.GetMaxProductId()
    if result:
        f = result.Fetch()

        m_qwLastProductId = f[0].GetUInt64()

    ERR_LOG(LOG_GENERAL, "Last Product-ID %llu", m_qwLastProductId)


def AcquireProductId(self) -> "QWORD":
    CNtlLock lock(m_mutex)

    return m_qwLastProductId += 1

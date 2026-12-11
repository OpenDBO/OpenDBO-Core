# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobMerchantItemAttr.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobMerchantItemAttr.cpp` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobMerchantItemAttr import *  # noqa: F403 (it is fine)

# Table
from MerchantTable import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlGameTableContainer import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSobCreate:
        pSobMerchantItemCreate = SNtlEventSobMerchantItemCreate(pMsg.pData)
        pMerchantTbl = GetGameTableContainer().GetMerchantTable()

        m_pMerchantTbl = sMERCHANT_TBLDAT( pMerchantTbl.FindData(pSobMerchantItemCreate.uiClassId) )

def GetMerchantTbl(self) -> "sMERCHANT_TBLDAT":
    return m_pMerchantTbl

def GetTabName(self) -> "WCHAR":
    if m_pMerchantTbl:
        if m_pMerchantTbl.wstrName.c_str():
            return m_pMerchantTbl.wstrName.c_str()

    return None

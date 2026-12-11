# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLDojoContainer.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLDojoContainer.cpp` (112 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)

from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)

from NtlPLDojo import *  # noqa: F403 (it is fine)

from NtlPLDojoContainer import *  # noqa: F403 (it is fine)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    return True

def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this

def Clear(self) -> None:
    m_mapDojoContainer.clear()

def SetDojo(self, iID, iLevel, pEmblem) -> None:
    DBO_ASSERTE(iID >= 0)

    m_mapDojoContainer[iID].iLevel = iLevel
    m_mapDojoContainer[iID].sEmblem = *pEmblem

def SetDojo_Level(self, iID, iLevel) -> None:
    DBO_ASSERTE(iID >= 0)

    m_mapDojoContainer[iID].iLevel = iLevel

def SetDojo_Emblem(self, iID, pEmblem) -> None:
    DBO_ASSERTE(iID >= 0)

    m_mapDojoContainer[iID].sEmblem = *pEmblem

def GetDojo(self, iID, pEmblemOut) -> "RwBool":
    if iID < 0:
        iID = -1

    it = m_mapDojoContainer.find(iID)
    if it != m_mapDojoContainer.end():
        *pEmblemOut = it.second

        return True
    return False

def SetDojoWorld(self, iLevel, pEmblem) -> None:
    m_mapDojoContainer[-1].iLevel = iLevel
    m_mapDojoContainer[-1].sEmblem = *pEmblem

def SetDojoWorld_Level(self, iLevel) -> None:
    m_mapDojoContainer[-1].iLevel = iLevel

def SetDojoWorld_Emblem(self, pEmblem) -> None:
    m_mapDojoContainer[-1].sEmblem = *pEmblem

def GetDojoWorld(self, pEmblemOut) -> "RwBool":
    return GetDojo(-1, pEmblemOut)

def RefreshDojo(self) -> None:
    pNtlPLVisualManager = GetSceneManager()
    pNtlPLRenderGroup = pNtlPLVisualManager.FindInstanceGroup(PLENTITY_DOJO)

    if pNtlPLRenderGroup:
        pmapNtlPLRenderGroupEntity = pNtlPLRenderGroup.GetEntities()
        it = pmapNtlPLRenderGroupEntity.begin()
        itEnd = pmapNtlPLRenderGroupEntity.end()

        while it != itEnd:
            pNtlPLDojo = it.second

            pNtlPLDojo.RefreshDojo()

            it += 1

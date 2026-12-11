# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLHoipoiMix.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLHoipoiMix.cpp` (146 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSLHoipoiMix import *  # noqa: F403 (it is fine)

# shared
from TableContainer import *  # noqa: F403 (it is fine)
from ItemRecipeTable import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    LinkMsg( g_EventHoipoiMixRecipeRegNfy, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventHoipoiMixItemRecipeInfo, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventHoipoiMixItemMakeExpNfy, (const RwChar*)0, 0x9000 )

    pInfo = GetNtlSLGlobal().GetAvatarInfo()
    memcpy( m_sHoipoiMixData, pInfo.sCharPf.sMixData, len( sHOIPOIMIX_DATA ) )

    pRecipeInfo = GetNtlSLGlobal().GetAvatarRecipeInfo()

    for i in range(0, pRecipeInfo.wCount):
        AddRecipeData( pRecipeInfo.asRecipeData[i].recipeTblidx, pRecipeInfo.asRecipeData[i].byRecipeType )

    return True

def Destroy(self) -> None:
    ClearAllRecipeData()

    UnLinkMsg( g_EventHoipoiMixRecipeRegNfy )
    UnLinkMsg( g_EventHoipoiMixItemRecipeInfo )
    UnLinkMsg( g_EventHoipoiMixItemMakeExpNfy )

def HandleEvents(self, msg) -> None:
    if msg.Id == g_EventHoipoiMixRecipeRegNfy:
        pNotify = SNtlEventHoipoiMixRecipeRegNfy(msg.pData)

        pTblDat = API_GetTableContainer().GetItemRecipeTable().FindData( pNotify.idxRecipeTbl )
        NTL_ASSERT( pTblDat, "CNtlHoipoiMix::HandleEvents - Cannot find ITEM RECIPE TABLE DATA" << pNotify.idxRecipeTbl )

        AddRecipeData( pNotify.idxRecipeTbl, pTblDat.byRecipeType )
    elif msg.Id == g_EventHoipoiMixItemRecipeInfo:
        pInfo = SNtlEventHoipoiMixItemRecipeInfo(msg.pData)

        ClearAllRecipeData()

        for i in range(0, pInfo.wCount):
            pRecipe = sRECIPE_DATA( pInfo.pRecipeData )
            AddRecipeData( pRecipe[i].recipeTblidx, pRecipe[i].byRecipeType )
    elif msg.Id == g_EventHoipoiMixItemMakeExpNfy:
        pNotify = SNtlEventHoipoiMixItemMakeExpNfy( msg.pData )

        m_sHoipoiMixData.dwExp = pNotify.dwCurExp

        if m_sHoipoiMixData.byLevel < pNotify.byCurLevel:
            CNtlSLEventGenerator.HoipoiMixInfoUpdate(eHOIPOIMIX_INFO_LEVELUP, pNotify.byCurLevel)

            m_sHoipoiMixData.byLevel = pNotify.byCurLevel

def AddRecipeData(self, idxTbl, byType) -> "RwBool":
    it = m_mapRecipeData.find( idxTbl )
    if it == m_mapRecipeData.end():
        pData = NTL_NEW sRECIPE_DATA
        pData.recipeTblidx = idxTbl
        pData.byRecipeType = byType

        m_mapRecipeData.insert( std.make_pair( idxTbl, pData ) )

        return True

    return False

def GetRecipeCount(self) -> "RwInt32":
    return m_mapRecipeData.size()

def GetHoipoiMixData(self) -> "sHOIPOIMIX_DATA":
    return &m_sHoipoiMixData

def ClearRecipeData(self, byRecipeType) -> None:
    it = m_mapRecipeData.begin()
    while it != m_mapRecipeData.end():
        if (*it).second.byRecipeType == byRecipeType:
            NTL_DELETE( (*it).second )
            it = m_mapRecipeData.erase( it )
        else:
            it += 1

def ClearAllRecipeData(self) -> None:
    it = m_mapRecipeData.begin()
    while it != m_mapRecipeData.end():
        NTL_DELETE((*it).second)
        it = m_mapRecipeData.erase(it)

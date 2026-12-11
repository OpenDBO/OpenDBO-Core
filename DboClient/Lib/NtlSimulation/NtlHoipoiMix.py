# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlHoipoiMix.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlHoipoiMix.cpp` (95 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlHoipoiMix import *  # noqa: F403 (it is fine)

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
    memset( m_asRecipeData, 0xFF, len( sRECIPE_DATA ) * NTL_ITEM_RECIPE_MAX_COUNT )
    .ZeroMemory( m_sHoipoiMixData, len( sHOIPOIMIX_DATA ) )
    m_byRecipeCount = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    LinkMsg( g_EventHoipoiMixRecipeRegNfy, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventHoipoiMixItemRecipeInfo, (const RwChar*)0, 0x9000 )

    pInfo = GetNtlSLGlobal().GetAvatarInfo()
    memcpy( m_sHoipoiMixData, pInfo.sCharPf.sMixData, len( sHOIPOIMIX_DATA ) )

    pRecipeInfo = GetNtlSLGlobal().GetAvatarRecipeInfo()

    memset( m_asRecipeData, 0xFF, len( sRECIPE_DATA ) * NTL_ITEM_RECIPE_MAX_COUNT )
    memcpy( m_asRecipeData, pRecipeInfo.asRecipeData, len( sRECIPE_DATA ) * pRecipeInfo.byCount )

    return True

def Destroy(self) -> None:
    UnLinkMsg( g_EventHoipoiMixRecipeRegNfy )
    UnLinkMsg( g_EventHoipoiMixItemRecipeInfo )

def HandleEvents(self, msg) -> None:
    if msg.Id == g_EventHoipoiMixRecipeRegNfy:
        pNotify = SNtlEventHoipoiMixRecipeRegNfy(msg.pData)

        # sITEM_RECIPE_TBLDAT* pTblDat = (sITEM_RECIPE_TBLDAT*)API_GetTableContainer()->GetItemRecipeTable()->FindData( pNotify->idxRecipeTbl );
        # NTL_ASSERT( pTblDat, "CNtlHoipoiMix::HandleEvents - Cannot find ITEM RECIPE TABLE DATA" << pNotify->idxRecipeTbl );
        #
        # if( m_byRecipeCount+1 < NTL_ITEM_RECIPE_MAX_COUNT )
        # {
        # m_asRecipeData[m_byRecipeCount].byRecipeType = pTblDat->byRecipeType;
        # m_asRecipeData[m_byRecipeCount].recipeTblidx = pNotify->idxRecipeTbl;
        # ++m_byRecipeCount;
        # }
    elif msg.Id == g_EventHoipoiMixItemRecipeInfo:
        pInfo = SNtlEventHoipoiMixItemRecipeInfo(msg.pData)

        if pInfo.byCount > 0:
            memset( m_asRecipeData, 0xFF, len( sRECIPE_DATA ) * NTL_ITEM_RECIPE_MAX_COUNT )
            memcpy( m_asRecipeData, pInfo.pRecipeData, len( sRECIPE_DATA ) * pInfo.byCount )

def GetRecipeCount(self) -> "RwInt32":
    return m_byRecipeCount

def GetRecipeData(self) -> "sRECIPE_DATA":
    return m_asRecipeData

def GetHoipoiMixData(self) -> "sHOIPOIMIX_DATA":
    return &m_sHoipoiMixData

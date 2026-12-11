# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLOccluder_Base.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLOccluder_Base.cpp` (109 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

from NtlWorldCommon import *  # noqa: F403 (it is fine)

from NtlOccluderManager import *  # noqa: F403 (it is fine)

from NtlPLOccluder_Base import *  # noqa: F403 (it is fine)

def __init__(self):
    # #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)
    SetFlags(NTL_PLEFLAG_NOT_ADD_WORLD | NTL_PLEFLAG_NOT_PROPERTY_USED)
    # #else
    SetFlags(NTL_PLEFLAG_NOT_ADD_WORLD | NTL_PLEFLAG_NOT_PROPERTY_USED | NTL_PLEFLAG_NOT_VISIBLE)
    # #endif

    SetLayer(PLENTITY_LAYER_OCCLUDER)
    SetClassType(PLENTITY_OCCLUDER)

    m_vPos.x = 0.0
    m_vPos.y = 0.0
    m_vPos.z = 0.0

    m_eOccluderFlag = EPLOCCLUDER_FUNC_TERRAIN | EPLOCCLUDER_FUNC_OBJECT
    m_bRunable = False

    m_ePlaneType = EPLOCCLUDER_PLANE_ONESIDE

    # #ifdef dNTL_WORLD_TOOL_MODE
    m_bToolUI = False
    m_iIndexPicked = -1
    # #endif

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> "RwBool":
    NTL_FUNCTION("CNtlPLOccluder_Base::Update")

    match m_ePlaneType:
        case EPLOCCLUDER_PLANE_ONESIDE:
            UpdateOneside(fElapsed)
        break
        case EPLOCCLUDER_PLANE_TWOSIDE:
            UpdateTwoside(fElapsed)
        break
        case EPLOCCLUDER_PLANE_BILLBOARD:
            UpdateBillboard(fElapsed)
        break

    m_bRunable = (not IsOccluderFuncFlag(EPLOCCLUDER_FUNC_PVS)) and VisibilityTest()
    if m_bRunable:
        CNtlOccluderManager.GetInstance().AddOccluderVisiblity(self)

    NTL_RETURN(True)

def Render(self) -> "RwBool":
    NTL_FUNCTION("CNtlPLOccluder::Render")

    NTL_RETURN(True)

def SetProperty(self, pData) -> "RwBool":
    NTL_FUNCTION("CNtlPLOccluder::SetProperty")

    NTL_RETURN(True)

def SetOccluderFuncFlag(self, eFlag) -> None:
    m_eOccluderFlag = eFlag | EPLOCCLUDER_FUNC_TERRAIN | EPLOCCLUDER_FUNC_OBJECT | EPLOCCLUDER_FUNC_CHARACTER

def SetOccluderFuncFlag(self, eFlag, bFlag) -> None:
    if bFlag:
        m_eOccluderFlag = m_eOccluderFlag | eFlag
    else:
        m_eOccluderFlag = m_eOccluderFlag & (~eFlag)

# #ifdef dNTL_WORLD_TOOL_MODE
def SetOccluderPVS(self, bPVS) -> None:
    if IsOccluderFuncFlag(EPLOCCLUDER_FUNC_PVS) == bPVS:
        return

    CNtlOccluderManager.GetInstance().ClearOccluderProxyList(self)

    SetOccluderFuncFlag(EPLOCCLUDER_FUNC_PVS, bPVS)
    m_iIndexPicked = -1
# #endif

# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/PathPoint.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/PathPoint.cpp` (129 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from PathPoint import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlPLEntity import *  # noqa: F403 (it is fine)
from WorldPathTable import *  # noqa: F403 (it is fine)


def __init__(self, _Pos):
    m_Pos = _Pos
    m_PrevDist = 0.0
    m_Range = 0.0
    m_Visibility = True
    m_pDispEntity = None

    PLEntityCreateParam: "SPLEntityCreateParam" = None
    PLEntityCreateParam.pPos = m_Pos

    m_pDispEntity = GetSceneManager().CreateEntity(PLENTITY_OBJECT, "EFFECT_DUMMY", PLEntityCreateParam)
    DBO_ASSERT(m_pDispEntity, "Entity create failed.")

    m_pDispEntity.SetFlags(m_pDispEntity.GetFlags() | NTL_PLEFLAG_TOOL_PICK)

    CNtlPLObject(m_pDispEntity).SetFadeEnable(False)

    Scl = [ 1.0, 1.0, 1.0 ]
    Rot = [ 0.0, 0.0, 0.0 ]
    Pos = m_Pos

    CNtlPLObject(m_pDispEntity).SetScale(Scl)
    CNtlPLObject(m_pDispEntity).SetRotate(Rot.x, Rot.y, Rot.z)
    CNtlPLObject(m_pDispEntity).SetPosition(Pos)

def __del__(self):
    if m_pDispEntity:
        GetSceneManager().DeleteEntity(m_pDispEntity)
        m_pDispEntity = None

def SetPosition(self, _Pos) -> "VOID":
    NTL_ASSERTE(m_pDispEntity)

    m_Pos = _Pos
    CNtlPLObject(m_pDispEntity).SetPosition(m_Pos)

def SetVisibility(self, _Visibility) -> "VOID":
    if _Visibility:
        if not m_pDispEntity:
            PLEntityCreateParam: "SPLEntityCreateParam" = None
            PLEntityCreateParam.pPos = m_Pos
            m_pDispEntity = GetSceneManager().CreateEntity(PLENTITY_OBJECT, "EFFECT_DUMMY", PLEntityCreateParam)
            DBO_ASSERT(m_pDispEntity, "Entity create failed.")

            CNtlPLObject(m_pDispEntity).SetFadeEnable(False)

            Scl = [ 1.0, 1.0, 1.0 ]
            Rot = [ 0.0, 0.0, 0.0 ]
            Pos = m_Pos

            CNtlPLObject(m_pDispEntity).SetScale(Scl)
            CNtlPLObject(m_pDispEntity).SetRotate(Rot.x, Rot.y, Rot.z)
            CNtlPLObject(m_pDispEntity).SetPosition(Pos)
    else:
        if m_pDispEntity:
            GetSceneManager().DeleteEntity(m_pDispEntity)
            m_pDispEntity = None

def SetColor(self, _RGBA) -> "VOID":
    #NTL_ASSERTE(m_pDispEntity);
    if m_pDispEntity:
        CNtlPLObject(m_pDispEntity).SetColor(_RGBA.red, _RGBA.green, _RGBA.blue)

def Save(self, _pFile, _PrevDist) -> "VOID":
    sPathPoint: "sPATH_POINT" = None
    sPathPoint._Pos.x = m_Pos.x
    sPathPoint._Pos.y = m_Pos.y
    sPathPoint._Pos.z = m_Pos.z
    sPathPoint._PrevDist = _PrevDist

    fwrite(sPathPoint._Pos.x, len(float), 1, _pFile)
    fwrite(sPathPoint._Pos.y, len(float), 1, _pFile)
    fwrite(sPathPoint._Pos.z, len(float), 1, _pFile)
    fwrite(sPathPoint._PrevDist, len(float), 1, _pFile)

def Load(self, _pFile) -> "VOID":
    vTmp: "CNtlVector" = None
    fPrevDist: "float" = None

    fread(vTmp.x, len(float), 1, _pFile)
    fread(vTmp.y, len(float), 1, _pFile)
    fread(vTmp.z, len(float), 1, _pFile)
    fread(fPrevDist, len(float), 1, _pFile)
    m_Pos.x = RwReal(vTmp.x)
    m_Pos.y = RwReal(vTmp.y)
    m_Pos.z = RwReal(vTmp.z)
    m_PrevDist = RwReal(fPrevDist)

    Scl = [ 1.0, 1.0, 1.0 ]
    Rot = [ 0.0, 0.0, 0.0 ]
    Pos = m_Pos

    CNtlPLObject(m_pDispEntity).SetScale(Scl)
    CNtlPLObject(m_pDispEntity).SetRotate(Rot.x, Rot.y, Rot.z)
    CNtlPLObject(m_pDispEntity).SetPosition(Pos)

# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLPlanetHandler.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLPlanetHandler.cpp` (166 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLPlanetHandler import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from NtlPLWorldState import *  # noqa: F403 (it is fine)

def __init__(self):
    LinkMsg(NPEI_IS_ANOTHER_FIELD_CHANGED, 0)
    LinkMsg(NPEI_IS_ANOTHER_BLOCK_CHANGED, 0)
    LinkMsg(NPEI_IS_ANOTHER_OBJECT_CHANGED, 0)

    for i in range(0, dNTLPL_PLANET_MAX_CNT):
        m_pPlanetGroupReal[i] = None
        m_pPlanetGroupDumm[i] = None

    m_bVisible = True

def __del__(self):
    UnLinkMsg(NPEI_IS_ANOTHER_FIELD_CHANGED)
    UnLinkMsg(NPEI_IS_ANOTHER_BLOCK_CHANGED)
    UnLinkMsg(NPEI_IS_ANOTHER_OBJECT_CHANGED)

    for i in range(0, dNTLPL_PLANET_MAX_CNT):
        if m_pPlanetGroupReal[i]:
            GetSceneManager().DeleteEntity(m_pPlanetGroupReal[i])
            m_pPlanetGroupReal[i] = None

        if m_pPlanetGroupDumm[i]:
            GetSceneManager().DeleteEntity(m_pPlanetGroupDumm[i])
            m_pPlanetGroupDumm[i] = None

def IsInterpolationNeeded(self, _pNewFieldProp) -> "RwBool":
    SameFlags = [None] * dNTLPL_PLANET_MAX_CNT  # was RwBool[dNTLPL_PLANET_MAX_CNT]
    ZeroMemory(SameFlags, len(RwBool) * dNTLPL_PLANET_MAX_CNT)

    for i in range(0, dNTLPL_PLANET_MAX_CNT):
        if m_pPlanetGroupReal[i]:
            if m_pPlanetGroupReal[i].Compare(_pNewFieldProp._NtlPlanet[i]):
                SameFlags[i] = True
            else:
                SameFlags[i] = False
        elif not m_pPlanetGroupReal[i]:
            if _pNewFieldProp._NtlPlanet[i].IsEmpty():
                SameFlags[i] = True
            else:
                SameFlags[i] = False

    for i in range(0, dNTLPL_PLANET_MAX_CNT):
        if not SameFlags[i]:
            return True

    return False

def HandleEvents(self, pMsg) -> None:
    if CheckEventsWorldEffectChanged(pMsg):
        pNewFieldProp = sNTL_FIELD_PROP(pMsg.pData)
        if not IsInterpolationNeeded(pNewFieldProp):
            return

        for i in range(0, dNTLPL_PLANET_MAX_CNT):
            m_pPlanetGroupDumm[i] = m_pPlanetGroupReal[i]
            if m_pPlanetGroupDumm[i]:
                m_pPlanetGroupDumm[i].SetFadeEffect(False, dNTLPL_PLANET_INT_SEC)
                m_pPlanetGroupDumm[i].SetVisibility(m_bVisible)

            m_pPlanetGroupReal[i] = None

            if not pNewFieldProp._NtlPlanet[i].IsEmpty():
                PlanetTypeIdx = eSFBT_PLANET
                Param: "SPLSunCreateParam" = None

                Param.pPos = pNewFieldProp._NtlPlanet[i]._RelativePos
                Param.bAttachLensFlare = pNewFieldProp._NtlPlanet[i]._LensFlareExistence
                Param.strTexture = pNewFieldProp._NtlPlanet[i]._TexName
                Param.Scale = pNewFieldProp._NtlPlanet[i]._Scale
                Param._pUserData = PlanetTypeIdx

                m_pPlanetGroupReal[i] = CNtlPLPlanet(GetSceneManager().CreateEntity(PLENTITY_SUN, "", Param))
                DBO_ASSERT(m_pPlanetGroupReal[i], "Entity create failed.")

                m_pPlanetGroupReal[i].SetPosition(Param.pPos)
                m_pPlanetGroupReal[i].SetScale(Param.Scale)

                RGBA = [255, 255, 255, 0]
                m_pPlanetGroupReal[i].SetColor(RGBA)
                m_pPlanetGroupReal[i].SetFadeEffect(True, dNTLPL_PLANET_INT_SEC)
                m_pPlanetGroupReal[i].SetVisibility(m_bVisible)

def Update(self, _ElapsedTime) -> None:
    for i in range(0, dNTLPL_PLANET_MAX_CNT):
        if m_pPlanetGroupDumm[i]:
            if m_pPlanetGroupDumm[i].WasFadeOutDone():
                GetSceneManager().DeleteEntity(m_pPlanetGroupDumm[i])
                m_pPlanetGroupDumm[i] = None

def SetVisible(self, bVisible) -> None:
    if bVisible != m_bVisible:
        m_bVisible = bVisible
        for i in range(0, dNTLPL_PLANET_MAX_CNT):
            if m_pPlanetGroupReal[i]:
                m_pPlanetGroupReal[i].SetVisibility(m_bVisible)
            if m_pPlanetGroupDumm[i]:
                m_pPlanetGroupDumm[i].SetVisibility(m_bVisible)

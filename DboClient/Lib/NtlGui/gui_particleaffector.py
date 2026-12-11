# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_particleaffector.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_particleaffector.cpp` (174 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from GuiUtil import *  # noqa: F403 (it is fine)
from gui_particleaffector import *  # noqa: F403 (it is fine)
from gui_surfacemanager import *  # noqa: F403 (it is fine)
from NtlCoreUtil import *  # noqa: F403 (it is fine)

START_GUI

#/////////////////////////////////////////////////////////////////////////////////////////////////
# Base Class : CParticleAffector
#/////////////////////////////////////////////////////////////////////////////////////////////////

#
# \brief Construction
def __init__(self, pParList):
    m_nAffectorID = 0
    m_pParticleList = pParList

#
# \brief Destruction
def __del__(self):
    pass  # TODO(snake): port the rest of this

#
# \brief Affector를 업데이트 한다. ( 파티클을 생성하거나 Affector의 행동을 결정한다. )
# \param fElapsed		(float) 이전 프레임에서의 경과시간
def Update(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this


def Update(self, fElapsed, pParticle) -> None:
    pass  # TODO(snake): port the rest of this

#/////////////////////////////////////////////////////////////////////////////////////////////////
# Class : CGravityAffector
# 중력의 펙터
#/////////////////////////////////////////////////////////////////////////////////////////////////
def __init__(self, pParList):
    super().__init__()  # was a C++ initializer list: CParticleAffector( pParList )
    m_v2dGravityDir.x = 0
    m_v2dGravityDir.y = 1
    RwV2dScale(m_v2dGravityDir, m_v2dGravityDir, 100. )

def __del__(self):
    pass  # TODO(snake): port the rest of this


def SetGravity(self, v2dGravityDir, fWeight) -> None:
    RwV2dNormalize(m_v2dGravityDir, v2dGravityDir)
    RwV2dScale(m_v2dGravityDir, m_v2dGravityDir, fWeight )

def Update(self, fElapsed) -> None:
    # Particle Update
    if not m_pParticleList.empty():
        it = m_pParticleList.begin()
        while it != m_pParticleList.end():
            v2dDir: "RwV2d" = None
            RwV2dScale( v2dDir, m_v2dGravityDir, fElapsed )
            RwV2dAdd( &(*it).m_v2dDir, &(*it).m_v2dDir, v2dDir )

            it += 1

def Update(self, fElapsed, pParticle) -> None:
    v2dDir: "RwV2d" = None
    RwV2dScale( v2dDir, m_v2dGravityDir, fElapsed )
    RwV2dAdd( &(pParticle.m_v2dDir), &(pParticle.m_v2dDir), v2dDir )
#/////////////////////////////////////////////////////////////////////////////////////////////////
# Class : CColorAffector
# 색상변화 affector
#/////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self, pParList):
    super().__init__()  # was a C++ initializer list: CParticleAffector( pParList )
    m_uRed = 255
    m_uGreen = 255
    m_uBlue = 255
    m_uAlpha = 255

    m_bRed = False
    m_bGreen = False
    m_bBlue = False
    m_bAlpha = False

def __del__(self):
    pass  # TODO(snake): port the rest of this


def SetColor(self, uRed, uGreen, uBlue, uAlpha, bRed=True*/, bGreen=True*/, bBlue=True*/, bAlpha=True*/) -> None:
    m_uRed = uRed
    m_uGreen = uGreen
    m_uBlue = uBlue
    m_uAlpha = uAlpha

    m_bRed = bRed
    m_bGreen = bGreen
    m_bBlue = bBlue
    m_bAlpha = bAlpha

def Update(self, fElapsed) -> None:
    # Particle Update
    if not m_pParticleList.empty():
        it = m_pParticleList.begin()

        pSnap: "PlaneSnapShot" = None
        pOriginSnap: "PlaneSnapShot" = None
        while it != m_pParticleList.end():
            pSnap = &(*it).m_surParticle.m_SnapShot
            pOriginSnap = &(*it).m_OriginSnapShot

            if m_bRed:
                pSnap.uRed = GetResultLineInterpolation( (*it).m_fAge, (*it).m_fLifeTime, pOriginSnap.uRed, m_uRed )

            if m_bGreen:
                pSnap.uGreen = GetResultLineInterpolation( (*it).m_fAge, (*it).m_fLifeTime, pOriginSnap.uGreen, m_uGreen )

            if m_bBlue:
                pSnap.uBlue = GetResultLineInterpolation( (*it).m_fAge, (*it).m_fLifeTime, pOriginSnap.uBlue, m_uBlue )

            if m_bAlpha:
                pSnap.uAlpha = GetResultLineInterpolation( (*it).m_fAge, (*it).m_fLifeTime, pOriginSnap.uAlpha, m_uAlpha )

            it += 1

def Update(self, fElapsed, pParticle) -> None:
    pSnap = pParticle.m_surParticle.m_SnapShot
    pOriginSnap = pParticle.m_OriginSnapShot

    if m_bRed:
        pSnap.uRed = GetResultLineInterpolation( pParticle.m_fAge, pParticle.m_fLifeTime, pOriginSnap.uRed, m_uRed )

    if m_bGreen:
        pSnap.uGreen = GetResultLineInterpolation( pParticle.m_fAge, pParticle.m_fLifeTime, pOriginSnap.uGreen, m_uGreen )

    if m_bBlue:
        pSnap.uBlue = GetResultLineInterpolation( pParticle.m_fAge, pParticle.m_fLifeTime, pOriginSnap.uBlue, m_uBlue )

    if m_bAlpha:
        pSnap.uAlpha = GetResultLineInterpolation( pParticle.m_fAge, pParticle.m_fLifeTime, pOriginSnap.uAlpha, m_uAlpha )
END_GUI

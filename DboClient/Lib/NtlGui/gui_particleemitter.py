# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_particleemitter.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_particleemitter.cpp` (275 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from GuiUtil import *  # noqa: F403 (it is fine)
from gui_particleemitter import *  # noqa: F403 (it is fine)
from gui_surfacemanager import *  # noqa: F403 (it is fine)

START_GUI

#/////////////////////////////////////////////////////////////////////////////////////////////////
# Base Class : CParticleEmitter
#/////////////////////////////////////////////////////////////////////////////////////////////////

#
# \brief Construction
def __init__(self, pParList, pSurfaceManager):
    m_nID = 0

    m_nPosX = 0
    m_nPosY = 0

    m_fLifeMin = 0.
    m_fLifeMax = 0.

    m_fVelMin = 0.
    m_fVelMax = 0.

    m_fEmissivity = 0.

    m_strSurPage = ""
    m_strSurface = ""

    m_fRotateAngleMin = 0.
    m_fRotateAngleMax = 0.

    m_fScaleMin = 0.
    m_fScaleMax = 0.

    m_uRedMin = 0
    m_uRedMax = 0

    m_uGreenMin = 0
    m_uGreenMax = 0

    m_uBlueMin = 0
    m_uBlueMax = 0

    m_uAlphaMin = 0
    m_uAlphaMax = 0

    m_pParticleList = pParList
    m_pSurfaceManager = pSurfaceManager

    m_fEmissivityRate = 0.
#
# \brief Destruction
def __del__(self):
    pass  # TODO(snake): port the rest of this

#
# \brief Emitter를 업데이트 한다. ( 파티클을 생성하거나 Emitter의 행동을 결정한다. )
# \param fElapsed		(float) 이전 프레임에서의 경과시간
# \return Emitter가 파티클을 하나 추가하였을 때 TRUE, 아무 행동도 하지 않았을 때 FALSE
def Update(self, fElapsed) -> None:
    # 방사율 계산
    # m_fEmissivity per sec
    m_fEmissivityRate += m_fEmissivity * fElapsed

    # 방사율이 1 이상이라면. 최소 갯수 1개 이상 파티클 생성
    if m_fEmissivityRate >= 1.0:
        # 소숫점 이하 버리고 생성될 파티클의 갯수를 구한다.
        nEmitNums = m_fEmissivityRate

        # 그 정수를 다시 방사율에 감소시켜줘서 1 이하로 만든다.
        m_fEmissivityRate -= nEmitNums

        # 방사 갯수만큼 파티클을 추가한다.
        AddParticle( nEmitNums )

def SetPosition(self, nPosX, nPosY) -> None:
    m_nPosX = nPosX
    m_nPosY = nPosY

def SetLifeTime(self, fLifeMin, fLifeMax) -> None:
    m_fLifeMin = fLifeMin
    m_fLifeMax = fLifeMax

def SetVelocity(self, fVelMin, fVelMax) -> None:
    m_fVelMin = fVelMin
    m_fVelMax = fVelMax

def SetEmissivity(self, fEmissivity) -> None:
    m_fEmissivity = fEmissivity

def SetDirection(self, v2dDir, fAngle) -> None:
    m_v2dDir = v2dDir
    m_fAngle = fAngle

def SetRotate(self, fRotateMin, fRotateMax) -> None:
    m_fRotateAngleMin = fRotateMin
    m_fRotateAngleMax = fRotateMax

def SetScale(self, fScaleMin, fScaleMax) -> None:
    m_fScaleMin = fScaleMin
    m_fScaleMax = fScaleMax

def SetColorRed(self, uRedMin, uRedMax) -> None:
    m_uRedMin = uRedMin
    m_uRedMax = uRedMax

def SetColorGreen(self, uGreenMin, uGreenMax) -> None:
    m_uGreenMin = uGreenMin
    m_uGreenMax = uGreenMax

def SetColorBlue(self, uBlueMin, uBlueMax) -> None:
    m_uBlueMin = uBlueMin
    m_uBlueMax = uBlueMax

def SetAlpha(self, uAlphaMin, uAlphaMax) -> None:
    m_uAlphaMin = uAlphaMin
    m_uAlphaMax = uAlphaMax

def SetSurface(self, strSurPage, strSurface) -> None:
    m_strSurPage = strSurPage
    m_strSurface = strSurface

def SetSurface(self, surpage, surface) -> None:
    m_strSurPage = surpage
    m_strSurface = surface

#/////////////////////////////////////////////////////////////////////////////////////////////////
# Class : CPointEmitter
#/////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self, pParList, pSurfaceManager):
    super().__init__()  # was a C++ initializer list: CParticleEmitter( pParList, pSurfaceManager )

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AddParticle(self, nEmitNums) -> None:
    for i in range(0, nEmitNums):
        v2dPos: "RwV2d" = None
        v2dPos.x = m_nPosX
        v2dPos.y = m_nPosY

        fLife = RandomNumber( m_fLifeMin, m_fLifeMax )
        fVel = RandomNumber( m_fVelMin, m_fVelMax )

        # 방향은 방향 벡터를 기준으로 방사각에서 랜덤으로 하나의 벡터를 넣는다.
        v2dDir: "RwV2d" = None
        fRadiationAngle = RandomNumber( -(m_fAngle/2.0), (m_fAngle/2.0) )

        fDeg2Rad = GUI_DEG2RAD( fRadiationAngle )

        v2dDir.x = ( RwCos(fDeg2Rad)*m_v2dDir.x ) + ( RwSin(fDeg2Rad)*m_v2dDir.y )
        v2dDir.y = ( -(RwSin(fDeg2Rad)*m_v2dDir.x) ) + ( RwCos(fDeg2Rad)*m_v2dDir.y )

        # 회전과 확대 속성
        fRotateAngle = RandomNumber( m_fRotateAngleMin, m_fRotateAngleMax )
        fScale = RandomNumber( m_fScaleMin, m_fScaleMax )

        # 색상 옵션
        uRed = RandomNumber( m_uRedMin, m_uRedMax )
        uGreen = RandomNumber( m_uGreenMin, m_uGreenMax )
        uBlue = RandomNumber( m_uBlueMin, m_uBlueMax )
        uAlpha = RandomNumber( m_uAlphaMin, m_uAlphaMax )

        m_pParticleList.push_back( CParticle( v2dPos, v2dDir, fLife, fVel, fRotateAngle, fScale, uRed, uGreen, uBlue, uAlpha, m_pSurfaceManager.GetSurface( m_strSurPage.c_str(), m_strSurface.c_str() ) ) )

#/////////////////////////////////////////////////////////////////////////////////////////////////
# Class : CBoxEmitter
#/////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self, pParList, pSurfaceManager):
    super().__init__()  # was a C++ initializer list: CParticleEmitter( pParList, pSurfaceManager )
    m_nWidth = 0
    m_nHeight = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this


def SetWidthHeight(self, nWidth, nHeight) -> None:
    m_nWidth = nWidth
    m_nHeight = nHeight

def AddParticle(self, nEmitNums) -> None:
    for i in range(0, nEmitNums):
        v2dPos: "RwV2d" = None
        v2dPos.x = RandomNumber(m_nPosX, m_nPosX+m_nWidth)
        v2dPos.y = RandomNumber(m_nPosY, m_nPosY+m_nHeight)

        fLife = RandomNumber( m_fLifeMin, m_fLifeMax )
        fVel = RandomNumber( m_fVelMin, m_fVelMax )

        # 방향은 방향 벡터를 기준으로 방사각에서 랜덤으로 하나의 벡터를 넣는다.
        v2dDir: "RwV2d" = None
        fRadiationAngle = RandomNumber( -(m_fAngle/2.0), (m_fAngle/2.0) )

        fDeg2Rad = GUI_DEG2RAD( fRadiationAngle )

        v2dDir.x = ( RwCos(fDeg2Rad)*m_v2dDir.x ) + ( RwSin(fDeg2Rad)*m_v2dDir.y )
        v2dDir.y = ( -(RwSin(fDeg2Rad)*m_v2dDir.x) ) + ( RwCos(fDeg2Rad)*m_v2dDir.y )

        # 회전과 확대 속성
        fRotateAngle = RandomNumber( m_fRotateAngleMin, m_fRotateAngleMax )
        fScale = RandomNumber( m_fScaleMin, m_fScaleMax )

        # 색상 옵션
        uRed = RandomNumber( m_uRedMin, m_uRedMax )
        uGreen = RandomNumber( m_uGreenMin, m_uGreenMax )
        uBlue = RandomNumber( m_uBlueMin, m_uBlueMax )
        uAlpha = RandomNumber( m_uAlphaMin, m_uAlphaMax )

        m_pParticleList.push_back( CParticle( v2dPos, v2dDir, fLife, fVel, fRotateAngle, fScale, uRed, uGreen, uBlue, uAlpha, m_pSurfaceManager.GetSurface( m_strSurPage.c_str(), m_strSurface.c_str() ) ) )


END_GUI

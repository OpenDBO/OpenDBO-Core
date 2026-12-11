# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_particlesystem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_particlesystem.cpp` (287 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_particlesystem import *  # noqa: F403 (it is fine)

from gui_renderer import *  # noqa: F403 (it is fine)

from gui_particlebox import *  # noqa: F403 (it is fine)
from gui_particleemitter import *  # noqa: F403 (it is fine)
from gui_particleaffector import *  # noqa: F403 (it is fine)
from gui_particlepath import *  # noqa: F403 (it is fine)

from GuiUtil import *  # noqa: F403 (it is fine)

START_GUI

#
# \brief  파티클 시스템의 생성자
# \param pRect			(CRectangle*) 파티클 시스템의 위치정보
# \param pSurfaceMgr	(CSurfaceManager*) 파티클 시스템에서 사용될 서페이스 매니저
def __init__(self, pRect, pSurfaceMgr):
    # 초기화
    m_nParticleLimit = 100

    m_pPath = None
    m_pEmitter = None
    m_pGravity = None
    m_pColor = None

    m_fPlayTime = 0.0
    m_fLifeTime = 5.0

    m_bPlay = False
    m_bRepeat = False
    m_bFirstUpdate = True

    m_nPosX = pRect.left
    m_nPosY = pRect.top

    m_pSurfaceMgr = pSurfaceMgr

def __del__(self):
    NTL_DELETE( m_pPath )
    NTL_DELETE( m_pEmitter )
    NTL_DELETE( m_pGravity )
    NTL_DELETE( m_pColor )

    m_pSurfaceMgr = None

def Play(self, bRepeat) -> None:
    m_bPlay = True
    m_bRepeat = bRepeat
    m_fPlayTime = 0.0
    m_bFirstUpdate = True

def Stop(self) -> None:
    m_bPlay = False
    m_bRepeat = False
    m_fPlayTime = 0.0
    m_bFirstUpdate = False

def Update(self, fElapsed) -> None:
    # 파티클과 어펙터는 Play 중이 아니더라도 업데이트 한다.
    # Particle Update
    if not m_listParticle.empty():
        itParticle = m_listParticle.begin()
        while itParticle != m_listParticle.end():
            (*itParticle).Update( fElapsed )

            if m_pGravity:
                m_pGravity.Update( fElapsed, &(*itParticle) )

            if m_pColor:
                m_pColor.Update( fElapsed, &(*itParticle) )

            if (*itParticle).IsDie():
                itParticle = m_listParticle.erase( itParticle )
                continue
            else:
                itParticle += 1
                continue

    if not m_bPlay:
        return

    m_fPlayTime += fElapsed

    # 첫번째 업데이트는 포함시키지 않는다.
    if m_bFirstUpdate:
        m_bFirstUpdate = False
        m_fPlayTime = 0.0

    # 반복 모드라면 계속해서 되풀이
    if m_fPlayTime > m_fLifeTime:
        if not m_bRepeat:
            Stop()

            return


    if m_pPath:
        v2dPathPos: "RwV2d" = None
        m_pPath.FrameMove( m_fPlayTime, v2dPathPos, m_bRepeat )

        if m_pEmitter:
            m_pEmitter.SetPosition( m_nPosX + v2dPathPos.x, m_nPosY + v2dPathPos.y )

    if m_listParticle.size() < m_nParticleLimit:
        if m_pEmitter:
            m_pEmitter.Update( fElapsed )
        # TODO : 이미터에 따라서 업데이트

def Render(self) -> None:
    if not m_listParticle.empty():
        # Todo : 개선사항은 한번에 렌더링 하는 코드로 고쳐야 한다는 것
        itParticle = m_listParticle.begin()
        while itParticle != m_listParticle.end():
            # Render
            g_GuiRenderer.RenderQueue( &(*itParticle).m_surParticle.m_SnapShot, (*itParticle).m_surParticle.m_pTexture, False, (*itParticle).m_surParticle.m_fAngle )

            itParticle += 1

def IsRepeat(self) -> "BOOL":
    return m_bRepeat

def IsPlay(self) -> "BOOL":
    return m_bPlay

def GetName(self) -> "str":
    return m_strParticleName

def SetLife(self, fLife) -> None:
    m_fLifeTime = fLife

def SetLimit(self, nLimit) -> None:
    m_nParticleLimit = nLimit

def AddPointEmitter(self, nPosX, nPosY, fLifeMin, fLifeMax, fVelMin, fVelMax, fEmissivity, v2dDir, fRadiationAngle, fRotateAngleMin, fRotateAngleMax, fScaleMin, fScaleMax, uRedMin, uRedMax, uGreenMin, uGreenMax, uBlueMin, uBlueMax, uAlphaMin, uAlphaMax, surpage, surface) -> "VOID":
    NTL_DELETE( m_pEmitter )

    m_pEmitter = NTL_NEW CPointEmitter( m_listParticle, m_pSurfaceMgr )

    m_pEmitter.SetPosition( nPosX, nPosY )
    m_pEmitter.SetLifeTime( fLifeMin, fLifeMax )
    m_pEmitter.SetVelocity( fVelMin, fVelMax )
    m_pEmitter.SetEmissivity( fEmissivity )
    m_pEmitter.SetDirection( v2dDir, fRadiationAngle )
    m_pEmitter.SetRotate( fRotateAngleMin, fRotateAngleMax )
    m_pEmitter.SetScale( fScaleMin, fScaleMax )
    m_pEmitter.SetColorRed( uRedMin, uRedMax )
    m_pEmitter.SetColorGreen( uGreenMin, uGreenMax )
    m_pEmitter.SetColorBlue( uBlueMin, uBlueMax )
    m_pEmitter.SetAlpha( uAlphaMin, uAlphaMax )
    m_pEmitter.SetSurface( surpage, surface )

def AddBoxEmitter(self, nPosX, nPosY, nWidth, nHeight, fLifeMin, fLifeMax, fVelMin, fVelMax, fEmissivity, v2dDir, fRadiationAngle, fRotateAngleMin, fRotateAngleMax, fScaleMin, fScaleMax, uRedMin, uRedMax, uGreenMin, uGreenMax, uBlueMin, uBlueMax, uAlphaMin, uAlphaMax, surpage, surface) -> "VOID":
    NTL_DELETE( m_pEmitter )

    m_pEmitter = NTL_NEW CBoxEmitter( m_listParticle, m_pSurfaceMgr )

    # Box Emitter 만의 속성
    pEmitter = m_pEmitter
    pEmitter.SetWidthHeight( nWidth, nHeight )

    m_pEmitter.SetPosition( nPosX, nPosY )
    m_pEmitter.SetLifeTime( fLifeMin, fLifeMax )
    m_pEmitter.SetVelocity( fVelMin, fVelMax )
    m_pEmitter.SetEmissivity( fEmissivity )
    m_pEmitter.SetDirection( v2dDir, fRadiationAngle )
    m_pEmitter.SetRotate( fRotateAngleMin, fRotateAngleMax )
    m_pEmitter.SetScale( fScaleMin, fScaleMax )
    m_pEmitter.SetColorRed( uRedMin, uRedMax )
    m_pEmitter.SetColorGreen( uGreenMin, uGreenMax )
    m_pEmitter.SetColorBlue( uBlueMin, uBlueMax )
    m_pEmitter.SetAlpha( uAlphaMin, uAlphaMax )
    m_pEmitter.SetSurface( surpage, surface )

def AddGravityAffector(self, v2dGravityDir, fWeight) -> "VOID":
    NTL_DELETE( m_pGravity )

    m_pGravity = NTL_NEW CGravityAffector( m_listParticle )

    m_pGravity.SetGravity( v2dGravityDir, fWeight )

def AddColorAffector(self, uRed, uGreen, uBlue, uAlpha, bRed=True*/, bGreen=True*/, bBlue=True*/, bAlpha=True */) -> "VOID":
    NTL_DELETE( m_pColor )

    m_pColor = NTL_NEW CColorAffector( m_listParticle )

    m_pColor.SetColor( uRed, uGreen, uBlue, uAlpha, bRed, bGreen, bBlue, bAlpha )

def AddPath(self, sPathInfo, pBuffer, nBufferSize) -> "VOID":
    NTL_DELETE( m_pPath )

    m_pPath = NTL_NEW CParticlePath()

    m_pPath.SetPath( sPathInfo, pBuffer )

def SetPosition(self, nNewX, nNewY) -> "VOID":
    m_nPosX = nNewX
    m_nPosY = nNewY

    if m_pEmitter:
        m_pEmitter.SetPosition( nNewX, nNewY )




END_GUI

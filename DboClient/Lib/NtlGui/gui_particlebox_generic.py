# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_particlebox_generic.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_particlebox_generic.cpp` (317 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_particleBox_generic import *  # noqa: F403 (it is fine)

from gui_renderer import *  # noqa: F403 (it is fine)
from gui_particlesystem import *  # noqa: F403 (it is fine)
from gui_particle_doc import *  # noqa: F403 (it is fine)
from gui_particlepath import *  # noqa: F403 (it is fine)

from GuiUtil import *  # noqa: F403 (it is fine)

START_GUI

def __init__(self, pSelf):
    m_pParticleBox = pSelf
    m_pParticleBox.Enable( False )

    m_fPlayTime = 0.0
    m_fLifeTime = 5.0

    m_bPlay = False
    m_bRepeat = False

    m_SlotMove = m_pParticleBox.SigMove().Connect( self, CParticleBox_Generic.OnMove )
    m_SlotPaint = m_pParticleBox.SigPaint().Connect( self, CParticleBox_Generic.OnPaint )
    m_SlotSetOption = m_pParticleBox.SigSetOptions().Connect( self, CParticleBox_Generic.OnSetOptions )

    m_pDoc = GetParticleDoc()

def __del__(self, arg1):
    it = m_listParticle.begin()
    while it != m_listParticle.end():
        NTL_DELETE( *it )
        it += 1
    m_listParticle.clear()

def Play(self, bRepeat) -> None:
    m_bPlay = True
    m_bRepeat = bRepeat
    m_fPlayTime = 0.0

    it = m_listParticle.begin()
    while it != m_listParticle.end():
        (*it).Play( bRepeat )
        it += 1

def Stop(self) -> None:
    m_bPlay = False
    m_fPlayTime = 0.0

    it = m_listParticle.begin()
    while it != m_listParticle.end():
        (*it).Stop()
        it += 1

def Update(self, fElapsed) -> "VOID":
    it = m_listParticle.begin()
    while it != m_listParticle.end():
        (*it).Update( fElapsed )
        it += 1

    if not m_bPlay:
        return

    m_fPlayTime += fElapsed
    if m_fPlayTime > m_fLifeTime:
        m_bPlay = False
        m_fPlayTime = 0.0



def SetDoc(self, pDoc) -> None:
    m_pDoc = pDoc

def Load(self, pParticleName) -> None:
    if m_pDoc == None:
        return

    # 기존에 있던 파티클 시스템들을 삭제한다.
    it = m_listParticle.begin()
    while it != m_listParticle.end():
        NTL_DELETE( *it )

        it += 1
    m_listParticle.clear()

    # 파티클 그룹을 읽어온다.
    pGroup = m_pDoc.GetParticleGroup( pParticleName )
    if pGroup == None:
        return

    # 파티클 그룹에 있는 파티클들을 순회하며 각종 속성들을 읽어온다. :: 동작하는지 확인 해야함
    pItem = pGroup.GetFirstParticle()
    while pItem:
        # 파티클 시스템을 생성
        rect = m_pParticleBox.GetScreenRect()
        pParticle = NTL_NEW CParticleSystem( rect, m_pParticleBox.GetSurfaceManager() )

        # 공통 속성 읽기
        pValueItem = pItem.GetValueItem( CParticleItem.ITEM_COMMON )

        sCommon: "SNTL_COMMON" = None

        pValueItem.GetValue( "particle_life", sCommon.fLifeTime )
        pValueItem.GetValue( "particle_limit", sCommon.nLimit )

        pParticle.SetLife( sCommon.fLifeTime )
        pParticle.SetLimit( sCommon.nLimit )

        # Emitter 속성 읽기
        pValueItem = pItem.GetValueItem( CParticleItem.ITEM_EMITTER )
        if not pValueItem.GetName().compare( "point" ):
            if pValueItem.GetSize() > 0:
                sEmitter: "SNTL_EMITTER" = None

                pValueItem.GetValue( "position", sEmitter.v2dPos )
                pValueItem.GetValue( "emissivity", sEmitter.fEmissivity )
                pValueItem.GetValue( "life", sEmitter.fLifeMin, sEmitter.fLifeMax )
                pValueItem.GetValue( "velocity", sEmitter.fVelMin, sEmitter.fVelMax )
                pValueItem.GetValue( "emit_dir", sEmitter.v2dEmitDir )
                pValueItem.GetValue( "emit_angle", sEmitter.fEmitAngle )
                pValueItem.GetValue( "rot_rate", sEmitter.fRotRateMin, sEmitter.fRotRateMax )
                pValueItem.GetValue( "scale_rate", sEmitter.fScaleMin, sEmitter.fScaleMax )
                pValueItem.GetValue( "rgba_min", sEmitter.rgbaMin.red, sEmitter.rgbaMin.green , sEmitter.rgbaMin.blue, sEmitter.rgbaMin.alpha )
                pValueItem.GetValue( "rgba_max", sEmitter.rgbaMax.red, sEmitter.rgbaMax.green , sEmitter.rgbaMax.blue, sEmitter.rgbaMax.alpha )
                pValueItem.GetValue( "surface_file", sEmitter.acSurfaceFile, len( sEmitter.acSurfaceFile ) )
                pValueItem.GetValue( "surface_name", sEmitter.acSurfaceName, len( sEmitter.acSurfaceName ) )

                pParticle.AddPointEmitter( rect.left + sEmitter.v2dPos.x, rect.top + sEmitter.v2dPos.y, sEmitter.fLifeMin, sEmitter.fLifeMax, sEmitter.fVelMin, sEmitter.fVelMax, sEmitter.fEmissivity, sEmitter.v2dEmitDir, sEmitter.fEmitAngle, sEmitter.fRotRateMin, sEmitter.fRotRateMax, sEmitter.fScaleMin, sEmitter.fScaleMax, sEmitter.rgbaMin.red, sEmitter.rgbaMax.red, sEmitter.rgbaMin.green, sEmitter.rgbaMax.green, sEmitter.rgbaMin.blue, sEmitter.rgbaMax.blue, sEmitter.rgbaMin.alpha, sEmitter.rgbaMax.alpha, sEmitter.acSurfaceFile, sEmitter.acSurfaceName )
        elif not pValueItem.GetName().compare( "box" ):
            if pValueItem.GetSize() > 0:
                sEmitter: "SNTL_EMITTER_BOX" = None

                pValueItem.GetValue( "position", sEmitter.v2dPos )
                pValueItem.GetValue( "width", sEmitter.nWidth )
                pValueItem.GetValue( "height", sEmitter.nHeight )
                pValueItem.GetValue( "emissivity", sEmitter.fEmissivity )
                pValueItem.GetValue( "life", sEmitter.fLifeMin, sEmitter.fLifeMax )
                pValueItem.GetValue( "velocity", sEmitter.fVelMin, sEmitter.fVelMax )
                pValueItem.GetValue( "emit_dir", sEmitter.v2dEmitDir )
                pValueItem.GetValue( "emit_angle", sEmitter.fEmitAngle )
                pValueItem.GetValue( "rot_rate", sEmitter.fRotRateMin, sEmitter.fRotRateMax )
                pValueItem.GetValue( "scale_rate", sEmitter.fScaleMin, sEmitter.fScaleMax )
                pValueItem.GetValue( "rgba_min", sEmitter.rgbaMin.red, sEmitter.rgbaMin.green , sEmitter.rgbaMin.blue, sEmitter.rgbaMin.alpha )
                pValueItem.GetValue( "rgba_max", sEmitter.rgbaMax.red, sEmitter.rgbaMax.green , sEmitter.rgbaMax.blue, sEmitter.rgbaMax.alpha )
                pValueItem.GetValue( "surface_file", sEmitter.acSurfaceFile, len( sEmitter.acSurfaceFile ) )
                pValueItem.GetValue( "surface_name", sEmitter.acSurfaceName, len( sEmitter.acSurfaceName ) )

                pParticle.AddBoxEmitter( rect.left + sEmitter.v2dPos.x, rect.top + sEmitter.v2dPos.y, sEmitter.nWidth, sEmitter.nHeight, sEmitter.fLifeMin, sEmitter.fLifeMax, sEmitter.fVelMin, sEmitter.fVelMax, sEmitter.fEmissivity, sEmitter.v2dEmitDir, sEmitter.fEmitAngle, sEmitter.fRotRateMin, sEmitter.fRotRateMax, sEmitter.fScaleMin, sEmitter.fScaleMax, sEmitter.rgbaMin.red, sEmitter.rgbaMax.red, sEmitter.rgbaMin.green, sEmitter.rgbaMax.green, sEmitter.rgbaMin.blue, sEmitter.rgbaMax.blue, sEmitter.rgbaMin.alpha, sEmitter.rgbaMax.alpha, sEmitter.acSurfaceFile, sEmitter.acSurfaceName )

        # Gravity 속성 읽기
        pValueItem = pItem.GetValueItem( CParticleItem.ITEM_GRAVITY )

        if pValueItem.GetSize() > 0:
            sGravity: "SNTL_GRAVITY" = None
            memset( sGravity, 0, len( SNTL_GRAVITY ) )

            pValueItem.GetValue( "gravity_dir", sGravity.v2dGravity )
            pValueItem.GetValue( "gravity_weight", sGravity.fWeight )

            pParticle.AddGravityAffector( sGravity.v2dGravity, sGravity.fWeight )

        # Color
        pValueItem = pItem.GetValueItem( CParticleItem.ITEM_COLOR )

        if pValueItem.GetSize() > 0:
            sColor: "SNTL_COLOR" = None
            memset( sColor, 0, len( SNTL_COLOR ) )

            if pValueItem.GetValue( "red", sColor.uRed ):
                sColor.bRed = True

            if pValueItem.GetValue( "green", sColor.uGreen ):
                sColor.bGreen = True

            if pValueItem.GetValue( "blue", sColor.uBlue ):
                sColor.bBlue = True

            if pValueItem.GetValue( "alpha", sColor.uAlpha ):
                sColor.bAlpha = True

            pParticle.AddColorAffector( sColor.uRed, sColor.uGreen, sColor.uBlue, sColor.uAlpha, sColor.bRed, sColor.bGreen, sColor.bBlue, sColor.bAlpha )

        # Path
        pValueItem = pItem.GetValueItem( CParticleItem.ITEM_PATH )

        if pValueItem.GetSize() > 0:
            sPathInfo: "SPathInfo" = None

            pValueItem.GetValue( "path_type", sPathInfo.nType )
            pValueItem.GetValue( "path_time", sPathInfo.fTime )
            pValueItem.GetValue( "path_ctrlnum", sPathInfo.nCtrlNum )
            pValueItem.GetValue( "path_curvesubnum", sPathInfo.nCurveSubNum )

            pPointBuffer = NTL_NEW SCtrlPoint[sPathInfo.nCtrlNum]
            pValueItem.GetValue( "path_ctrlpoint", pPointBuffer, sPathInfo.nCtrlNum )

            pParticle.AddPath( sPathInfo, pPointBuffer, sPathInfo.nCtrlNum )

            NTL_ARRAY_DELETE( pPointBuffer )

        # 파티클 시스템의 리스트에 넣어준다.
        m_listParticle.push_back( pParticle )

        pItem = pGroup.GetNextParticle()

def Load(self, doc) -> None:
    itPsSystem = m_listParticle.begin()
    while itPsSystem != m_listParticle.end():
        NTL_DELETE( *itPsSystem )
        itPsSystem += 1
    m_listParticle.clear()


def OnSetOptions(self, options) -> "VOID":
    pass  # TODO(snake): port the rest of this


def OnPaint(self, arg1) -> "VOID":
    it = m_listParticle.begin()
    while it != m_listParticle.end():
        (*it).Render()

        it += 1

def OnMove(self, nX, nY) -> "VOID":
    rect = m_pParticleBox.GetScreenRect()

    itPsSystem = m_listParticle.begin()
    while itPsSystem != m_listParticle.end():
        (*itPsSystem).SetPosition( rect.left, rect.top )

        itPsSystem += 1


END_GUI

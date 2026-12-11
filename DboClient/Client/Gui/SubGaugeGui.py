# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SubGaugeGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/SubGaugeGui.cpp` (467 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from SubGaugeGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# sound
from GUISoundDefine import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)

# dbo
from DialogManager import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from GuiFunctor import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from HpGui import *  # noqa: F403 (it is fine)

CASTGAUGE_POS_OFFSET_X = -50
CASTGAUGE_POS_OFFSET_Y = 20

CSubGaugeGui.STATE_GUARDGAUGE CSubGaugeGui.m_eGuardGaugeState = CSubGaugeGui.STATE_NONE

def __init__(self, pParent, pActor):
    super().__init__()  # was a C++ initializer list: m_pActor( pActor ), m_pCastGauge( NULL ), m_pCastBack( NULL )
    pSurfaceManager = GetNtlGuiManager().GetSurfaceManager()
    m_pCastBack = NTL_NEW gui.CPanel( CRectangle( 0, 0, 100, 13 ), pParent, pSurfaceManager, pSurfaceManager.GetSurface( "RPCGauge.srf", "srfCastGaugeBack" ) )
    m_pCastGauge = NTL_NEW gui.CProgressBar( CRectangle( 0, 0, 100, 13 ), pParent, pSurfaceManager, pSurfaceManager.GetSurface( "RPCGauge.srf", "srfCastGauge" ) )

    PositionUpdate()

def __del__(self, arg1):
    NTL_DELETE( m_pCastGauge )
    NTL_DELETE( m_pCastBack )

def Update(self, fElapsedTime) -> "VOID":
    nCurrTime = ( Logic_GetCurrentCastingTime( m_pActor ) * 1000 )
    nMaxTime = ( Logic_GetMaxCastingTime( m_pActor ) * 1000 )

    m_pCastGauge.SetRange( 0, nMaxTime )
    m_pCastGauge.SetPos( nCurrTime )

    PositionUpdate()

def PositionUpdate(self, arg1) -> "VOID":
    posRes: "CPos" = None
    CPos posOffset( CASTGAUGE_POS_OFFSET_X, CASTGAUGE_POS_OFFSET_Y )

    vActorPos = m_pActor.GetPosition()
    if GetGuiFuntor().Calc3DPosTo2D( vActorPos, 0.0, posOffset, posRes ):
        m_pCastBack.SetPosition( posRes.x, posRes.y )
        m_pCastGauge.SetPosition( posRes.x, posRes.y )

        m_pCastBack.Show( True )
        m_pCastGauge.Show( True )
    else:
        m_pCastBack.Show( False )
        m_pCastGauge.Show( False )

SUBGAUGE_POS_OFFSET_X = -50
SUBGAUGE_POS_OFFSET_Y = 20

SUBGAUGE_GUARD_START_TIME = 0.2

SUBGAUGE_GUARD_OFFSET_MARK_X = -70 //68 //70//71
SUBGAUGE_GUARD_OFFSET_MARK_Y = 30 //77 //77//80
SUBGAUGE_GUARD_OFFSET_GAUGE_X = 19 //87 //87//89
SUBGAUGE_GUARD_OFFSET_GAUGE_Y = 12 //89 //89//90

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    m_pRPGauge = None
    m_pRPBack = None

    m_bRPShow = False
    m_bRPBallMax = False

    m_eGuardGaugeState = STATE_NONE
    m_fGuardCoolTime = 0.0
    m_fMaxGuardCoolTime = 0.0

    m_bGuardShow = False
    m_hSound = INVALID_SOUND_HANDLE

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CSubGaugeGui::Create" )

    if not CNtlPLGui.Create( "", "gui\\RPCGauge.srf", "gui\\RPCGauge.frm" ):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents( CNtlPLGuiManager.GetInstance().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgPcStatus" )

    m_pRPGauge = (gui.CProgressBar*)GetComponent( "pgbRPGauge" )
    m_pRPBack = (gui.CPanel*)GetComponent( "pnlRPGaugeBack" )
    m_ppnlGuardMark = (gui.CPanel*)GetComponent( "pnlGuardMark" )

    m_slotOnMoveGuard = m_ppnlGuardMark.SigMove().Connect( self, CSubGaugeGui.OnMoveGaurd )
    m_slotOnPaintGuard = m_pThis.SigPaint().Connect( self, CSubGaugeGui.OnPaintGuard )

    m_pThis.SetPriority( dDIALOGPRIORITY_SUBGAUGE )
    m_pRPGauge.Show( False )
    m_pRPBack.Show( False )

    # Guard Gauge 초기세팅
    m_ppnlGuardMark.Show( False )
    m_surGuardGauge.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "RPCGauge.srf", "srfGuardGauge" ) )
    m_surGuardGauge.SetPositionfromParent( SUBGAUGE_GUARD_OFFSET_GAUGE_X, SUBGAUGE_GUARD_OFFSET_GAUGE_Y )
    SetGuardMark( "srfGuardUp" )
    SetGuardValue( 0, 300 )
    SetGuardState( STATE_NONE )

    GetNtlGuiManager().AddUpdateFunc( self )

    LinkMsg( g_EventChargingNfy )
    LinkMsg( g_EventSobCastingDirect )
    LinkMsg( g_EventSobRevivalNotify )
    LinkMsg( g_EventCharObjDelete )
    LinkMsg( g_EventUpdateRpStock )
    LinkMsg( g_EventBlockingNfy )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION( "CSubGaugeGui::Destroy" )

    GetNtlGuiManager().RemoveUpdateFunc( self )

    iter: "MAP_CASTGAUGE_ITER" = None

    for iter in range(m_mapCastGauge.begin(), m_mapCastGauge.end()):
        pCastGauge = iter.second
        NTL_DELETE( pCastGauge )
    m_mapCastGauge.clear()

    UnLinkMsg( g_EventChargingNfy )
    UnLinkMsg( g_EventSobCastingDirect )
    UnLinkMsg( g_EventSobRevivalNotify )
    UnLinkMsg( g_EventCharObjDelete )
    UnLinkMsg( g_EventUpdateRpStock )
    UnLinkMsg( g_EventBlockingNfy )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    if m_bRPShow and not m_bRPBallMax:
        pHPGui = CHpGui( GetDialogManager().GetDialog( DIALOG_HP ) )
        RwInt32 nMin, nMax
        pHPGui.GetRpGauge().GetRange( nMin, nMax )

        m_pRPGauge.SetRange( 0, nMax )
        m_pRPGauge.SetPos( pHPGui.GetRpGauge().GetPos() )

        PositionUpdate()

    iter: "MAP_CASTGAUGE_ITER" = None

    for iter in range(m_mapCastGauge.begin(), m_mapCastGauge.end()):
        pCastGauge = iter.second
        pCastGauge.Update( fElapsed )

    GuardGaugeUpdate( fElapsed )

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventChargingNfy:
        pData = SNtlEventActionMapCharging( msg.pData )

        if pData.bStartOrEnd:
            m_bRPShow = True
        else:
            m_bRPShow = False

        pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

        CheckRPGaugeState(pAvatarInfo.sCharPf.byCurRPBall)
    elif msg.Id == g_EventSobRevivalNotify:
        if m_pRPBack.IsVisible():
            m_pRPBack.Show( False )
            m_pRPGauge.Show( False )
            m_bRPShow = False
    elif msg.Id == g_EventSobCastingDirect:
        pData = SNtlEventSobCastingDirect( msg.pData )
        iter = m_mapCastGauge.find( pData.pActor.GetSerialID() )

        if pData.bStartOrEnd:
            if iter == m_mapCastGauge.end():
                m_mapCastGauge[pData.pActor.GetSerialID()] = NTL_NEW CCastGauge( m_pThis, pData.pActor )
        else:
            if iter != m_mapCastGauge.end():
                pCastGauge = iter.second
                NTL_DELETE( pCastGauge )
                m_mapCastGauge.erase( iter )
    elif msg.Id == g_EventCharObjDelete:
        handle = *msg.pData
        iter = m_mapCastGauge.find( handle )

        if iter != m_mapCastGauge.end():
            pCastGauge = iter.second
            NTL_DELETE( pCastGauge )
            m_mapCastGauge.erase( iter )
    elif msg.Id == g_EventUpdateRpStock:
        pData = SDboEventUpdateRpStock( msg.pData )

        CheckRPGaugeState( pData.nRpStock )
    elif msg.Id == g_EventBlockingNfy:
        pData = SNtlEventBlockingNfy( msg.pData )

        if pData.bStartOrEnd:
            SetGuardMark( "srfGuardFocus" )
            SetGuardState( STATE_START )
            m_ppnlGuardMark.Show( True )
        else:
            m_fMaxGuardCoolTime = pData.dwCoolingTime * 0.001
            SetGuardMark( "srfGuardDown" )
            SetGuardState( STATE_RUN )

            # Sound 시작
            tSoundParam: "sNtlSoundPlayParameta" = None
            tSoundParam.iChannelGroup = CHANNEL_GROUP_UI_SOUND
            tSoundParam.pcFileName = GSD_SYSTEM_GUARD_GAGE
            tSoundParam.bLoop = False  # tw plays it once, it must not loop during the whole cool time

            GetSoundManager().Play(tSoundParam)

            m_hSound = tSoundParam.hHandle


        m_bGuardShow = True

def CheckRPGaugeState(self, nCurrentRPBall) -> "VOID":
    if m_bRPShow:
        pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

        if pAvatarInfo.byMaxRpStock == nCurrentRPBall:
            m_pRPGauge.Show( False )
            m_pRPBack.Show( False )
            m_bRPBallMax = True
        else:
            m_pRPGauge.Show( True )
            m_pRPBack.Show( True )
            m_bRPBallMax = False

            # RP Gauge이미지 변경
            buf = [None] * 256  # was RwChar[256]
            sprintf_s( buf, 256, "srfNewRPGauge%d", nCurrentRPBall )
            m_pRPGauge.ClearSurface()
            m_pRPGauge.AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "StatusBar.srf", buf ) )
            m_pRPGauge.SetPos( m_pRPGauge.GetPos() )
    else:
        m_pRPGauge.Show( False )
        m_pRPBack.Show( False )

def PositionUpdate(self, arg1) -> "VOID":
    posRes: "CPos" = None
    CPos posOffset( SUBGAUGE_POS_OFFSET_X, SUBGAUGE_POS_OFFSET_Y )

    vAvatarPos = GetNtlSLGlobal().GetSobAvatar().GetPosition()
    if GetGuiFuntor().Calc3DPosTo2D( vAvatarPos, 0.0, posOffset, posRes ):
        m_pRPGauge.SetPosition( posRes.x, posRes.y )
        m_pRPBack.SetPosition( posRes.x, posRes.y )
        m_pRPGauge.Show( True )
        m_pRPBack.Show( True )
    else:
        m_pRPGauge.Show( False )
        m_pRPBack.Show( False )

def GuardPositionUpdate(self, arg1) -> "VOID":
    posRes: "CPos" = None
    CPos posOffset( SUBGAUGE_GUARD_OFFSET_MARK_X, SUBGAUGE_GUARD_OFFSET_MARK_Y )

    vAvatarPos = GetNtlSLGlobal().GetSobAvatar().GetPosition()
    if GetGuiFuntor().Calc3DPosTo2D( vAvatarPos, 0.0, posOffset, posRes ):
        m_ppnlGuardMark.SetPosition( posRes.x, posRes.y )
        m_ppnlGuardMark.Show( True )
    else:
        m_ppnlGuardMark.Show( False )

def SetGuardValue(self, nValue, nMaxValue) -> "VOID":
    pSurface = m_surGuardGauge.GetSurface()

    nOriginalWidth = pSurface.m_Original.rtRect.GetWidth()
    nResultWidth = nOriginalWidth * nValue / nMaxValue

    fOriginalUVsWidth = pSurface.m_Original.UVs[2] - pSurface.m_Original.UVs[0]
    fResultUVs = fOriginalUVsWidth * nValue / nMaxValue

    pSurface.m_SnapShot.rtRect.right = pSurface.m_SnapShot.rtRect.left + nResultWidth
    pSurface.m_SnapShot.UVs[0] = pSurface.m_SnapShot.UVs[2] - fResultUVs

def SetGuardMark(self, pSurfaceName) -> "VOID":
    m_ppnlGuardMark.GetSurface().clear()
    m_ppnlGuardMark.AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "RPCGauge.srf", pSurfaceName ) )

def GuardGaugeUpdate(self, fElapsed) -> "VOID":
    if m_bGuardShow:
        GuardPositionUpdate()

        if m_eGuardGaugeState != STATE_NONE:
            fValue = 0.0
            m_fGuardCoolTime += fElapsed

            if m_eGuardGaugeState == STATE_START:
                if m_fGuardCoolTime < SUBGAUGE_GUARD_START_TIME:
                    fValue = gui.GetResultLineInterpolation( m_fGuardCoolTime, SUBGAUGE_GUARD_START_TIME, 0, 300 )
                    SetGuardValue( fValue, 300 )
                else:
                    SetGuardValue( 300, 300 )
            elif m_eGuardGaugeState == STATE_RUN:
                fMaxTime = m_fMaxGuardCoolTime

                if m_fGuardCoolTime < fMaxTime:
                    fValue = gui.GetResultLineInterpolation( m_fGuardCoolTime, fMaxTime, 300, 0 )
                    SetGuardValue( fValue, 300 )
                else:
                    SetGuardValue( 0, 300 )
                    SetGuardState( STATE_NONE )
                    SetGuardMark( "srfGuardUp" )

                    m_bGuardShow = False
                    m_ppnlGuardMark.Show( False )

                    # 기존 음악 끄고
                    GetSoundManager().Stop(m_hSound)
                    m_hSound = INVALID_SOUND_HANDLE

                    # tw does not play an end sound when the guard gauge is full again

def SetGuardState(self, eType) -> "VOID":
    #if( eType == STATE_NONE )
    #	m_ppnlGuardMark->SetToolTip( std::wstring( GetDisplayStringManager()->GetString( "DST_GUARD_GAUGE_CAN_USE" ) ) );
    #else
    #	m_ppnlGuardMark->SetToolTip( std::wstring( GetDisplayStringManager()->GetString( "DST_GUARD_GAUGE_CANNOT_USE" ) ) );

    m_eGuardGaugeState = eType
    m_fGuardCoolTime = 0.0

def OnPaintGuard(self, arg1) -> "VOID":
    m_surGuardGauge.Render()

def OnMoveGaurd(self, nX, nY) -> "VOID":
    rect = m_ppnlGuardMark.GetScreenRect()
    m_surGuardGauge.SetPositionbyParent( rect.left, rect.top )

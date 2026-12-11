# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLChatBalloonManager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLChatBalloonManager.cpp` (413 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLChatBalloonManager import *  # noqa: F403 (it is fine)

# Core
from NtlDebug import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLApi import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CNtlPLBalloonGui

def SetState(self, eState) -> "VOID":
    m_fCurrentTime = 0.0
    m_eState = eState

def PriorityCheck(self, eType) -> "RwInt32":
    # Check Layer
    nResLayer = ( eType >> 12 ) - ( GetType() >> 12 )

    if nResLayer == 0:
        # Check Priority
        nResPriority = eType - GetType()

        if nResPriority == 0:
            return EQUAL_PRIORITY
        elif nResPriority > 0:
            return MORE_PRIORITY
        else:
            return LESS_PRIORITY
    elif nResLayer > 0:
        return UPPER_LAYER
    else:
        return LOWER_LAYER

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CSpectatorBalloonGui

def __init__(self, vPos, pMessage, fLifeTime, fFadeInTime, eType, byBalloonType):
    super().__init__()  # was a C++ initializer list: CNtlPLBalloonGui( fLifeTime, eType ), m_byBalloonType( byBalloonType ), m_wstrString( pMessage ), m_fFadeInTime( fFadeInTime )
    GetNtlPLBalloonManager().GetTestText().SetText( pMessage )
    nLineCount = GetNtlPLBalloonManager().GetTestText().GetLineCount()
    nWidth = GetNtlPLBalloonManager().GetTestText().GetFitWidthToString()

    strMessage = GetNtlPLBalloonManager().GetTestText().GetText()
    gui.RemoveCStyleLineFeed( strMessage )
    gui.ChangeLineFeedToCStyle( strMessage )

    # Resource Name
    buf = [None] * 256  # was RwChar[256]

    if nWidth > 72 or nLineCount > 2:
        sprintf_s( buf, 256, "textBalloon_0%d_R.swf", byBalloonType )
        m_bStandardSize = True
    else:
        sprintf_s( buf, 256, "textBalloon_0%d_R_s.swf", byBalloonType )
        m_bStandardSize = False

    m_pFlash = NTL_NEW gui.CFlash( CRectangle(), None, GetNtlGuiManager().GetSurfaceManager(), buf, True, True )

    if m_bStandardSize:
        if nLineCount > 4:
            nLineCount = 4
    else:
        if nLineCount > 2:
            nLineCount = 2

    sprintf_s( buf, 256, "Text_Box0%d.text", nLineCount )
    m_pFlash.SetVariable( buf, strMessage.c_str() )
    m_pFlash.PlayMovie( True )

    m_posOffset.SetPos( 22, -30 )

    m_vPos = vPos

def __del__(self, arg1):
    NTL_DELETE( m_pFlash )

def FadeoutMessage(self, arg1) -> "VOID":
    SetState( FADE_OUT )

def Update(self, fElapsedTime) -> "RwInt32":
    m_fCurrentTime += fElapsedTime

    FadeEffect()

    if m_eState == HIDE:
        return CNtlPLBalloonManager.UR_DELETE

    if not PositionUpdate():
        return CNtlPLBalloonManager.UR_NOTSHOW

    m_pFlash.Update( fElapsedTime )

    return CNtlPLBalloonManager.UR_SHOW

def Paint(self, arg1) -> "VOID":
    m_pFlash.Paint()

def PositionUpdate(self, arg1) -> "RwBool":
    rect = GetNtlGuiManager().GetGuiManager().GetPosition()
    vPos = API_PL_Calc3DPosTo2D( m_vPos, rect.GetWidth(), rect.GetHeight(), False )

    if vPos.x != 0.0 or vPos.y != 0.0:
        RwInt32 nX, nY
        m_pFlash.GetClientRect().GetCenterPosition( nX, nY )
        m_pFlash.SetPosition( vPos.x - nX, vPos.y - nY )
        return True

    return False

def FadeEffect(self, arg1) -> "VOID":
    if m_eState == SHOW:
        if m_fCurrentTime > m_fLifeTime:
            SetState( FADE_OUT )
    elif m_eState == FADE_IN:
        if m_fCurrentTime < m_fFadeInTime:
            m_pFlash.SetAlpha( gui.GetResultLineInterpolation( m_fCurrentTime, m_fFadeInTime, 0.0, 255.0 ) )
        else:
            m_pFlash.SetAlpha( 255 )
            SetState( SHOW )
    elif m_eState == FADE_OUT:
        if m_fCurrentTime < 0.5:
            m_pFlash.SetAlpha( gui.GetResultLineInterpolation( m_fCurrentTime, m_fFadeInTime, 255.0, 0.0 ) )
        else:
            m_pFlash.SetAlpha( 0 )
            SetState( HIDE )

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CNtlPLBalloonManager

CNtlPLBalloonManager* CNtlPLBalloonManager.m_pInstance = None
gui.CStaticBox* CNtlPLBalloonManager.m_pTestText = None

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    m_uiVisibleBalloonType = CNtlPLBalloonGui.ALL

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this

def CreateInstance(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CNtlPLBalloonManager : CreateInstance" )

    if m_pInstance:
        NTL_RETURN( True )

    m_pInstance = NTL_NEW CNtlPLBalloonManager( "PLBalloonManager" )
    NTL_ASSERT( m_pInstance, "CNtlPLBalloonManager::CreateInstance : Instance Allocate Fail" )

    if not m_pInstance.Create( "", "gui\\Balloon.srf", "gui\\Balloon.frm" ):
        NTL_RETURN( False )
    CNtlPLGuiManager.GetInstance().AddGui( m_pInstance )

    m_pInstance.CreateComponents( GetNtlGuiManager().GetGuiManager() )
    m_pInstance.m_pThis = gui.CDialog( m_pInstance.GetComponent( "dlgMain" ) )
    m_pInstance.m_pThis.Show( True )
    m_pInstance.m_pThis.Enable( False )
    m_pInstance.m_pThis.SetPriority( 200 )

    # TestText
    rect: "CRectangle" = None
    rect.SetRectWH( 400, 300, 211, 70 )
    m_pInstance.m_pTestText = NTL_NEW gui.CStaticBox( rect, m_pInstance.m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT )
    m_pInstance.m_pTestText.CreateFontStd( DEFAULT_FONT, 95, DEFAULT_FONT_ATTR )
    m_pInstance.m_pTestText.Enable( False )
    m_pInstance.m_pTestText.Show( False )

    # Update 연결
    GetNtlGuiManager().AddUpdateFunc( m_pInstance )

    # CallBack 연결
    m_pInstance.m_slotPaint = m_pInstance.m_pThis.SigPaint().Connect( m_pInstance, CNtlPLBalloonManager.OnPaint )

    # Event 연결
    m_pInstance.LinkMsg( g_EventShowSpectatorBalloon )
    m_pInstance.LinkMsg( g_EventHideAllSpectatorBalloon )

    NTL_RETURN( True )

def DeleteInstance(self, arg1) -> "VOID":
    if m_pInstance == None:
        return

    m_pInstance.RemoveAllBalloonData()

    # TestText
    NTL_DELETE( m_pInstance.m_pTestText )

    # Update 연결해제
    GetNtlGuiManager().RemoveUpdateFunc( m_pInstance )

    # CallBack 연결 해제
    m_pInstance.m_pThis.SigPaint().Disconnect(m_pInstance.m_slotPaint)

    # Event 연결해제
    m_pInstance.UnLinkMsg( g_EventShowSpectatorBalloon )
    m_pInstance.UnLinkMsg( g_EventHideAllSpectatorBalloon )

    m_pInstance.DestroyComponents()
    m_pInstance.Destroy()

    CNtlPLGuiManager.GetInstance().RemoveGui( m_pInstance )
    NTL_DELETE( m_pInstance )

def GetInstance(self, arg1) -> "CNtlPLBalloonManager":
    return m_pInstance

def GetTestText(self, arg1) -> "gui.CStaticBox":
    return m_pTestText

def Update(self, fElapsed) -> "VOID":
    m_nDisplayCount = 0

    if m_listBalloon.empty():
        return

    i = 0
    memset( m_aDiaplsyBalloon, 0, len( m_aDiaplsyBalloon ) )

    for d in :list<CNtlPLBalloonGui*>.iterator it = m_listBalloon.begin() ; it != m_listBalloon.end() ;:
        if i >= BALLOON_MAX_PRESENT:
            return

        pBalloon = (*it)

        nUpdateResult = pBalloon.Update( fElapsed )

        if nUpdateResult == UR_SHOW:
            if pBalloon.GetType() & m_uiVisibleBalloonType:
                vDist: "RwV3d" = None
                RwV3dSubMacro( vDist, RwMatrixGetPos( CNtlPLGlobal.m_RwCamera.viewMatrix ), pBalloon.GetPosition() )
                m_aDiaplsyBalloon[i].fDist = RwV3dLength( vDist )
                m_aDiaplsyBalloon[i].pBalloon = pBalloon
                m_nDisplayCount += 1
                it += 1
                i += 1
            else:
                it += 1
        elif nUpdateResult == UR_NOTSHOW:
            it += 1
        else:
            it = m_listBalloon.erase( it )
            RemoveBalloonData( pBalloon )

    # 거리순 정렬
    qsort( m_aDiaplsyBalloon, m_nDisplayCount, len( stDISPLAYBALLOON ), CNtlPLBalloonManager.Compare )

def Compare(self, valLeft, valRight) -> "RwInt32":
    # 거리가 먼 것을 먼저 찍히도록 앞으로 정렬
    pLeft = valLeft
    pRight = valRight

    if pLeft.fDist == pRight.fDist:
        return 0

    if pLeft.fDist < pRight.fDist:
        return 1

    return -1

def AddSpectatorBalloon(self, vPos, pMessage, fLifeTime, fFadeInTime, eType, byBalloonType) -> "VOID":
    pBalloon = None

    pBalloon = NTL_NEW CSpectatorBalloonGui( vPos, pMessage, fLifeTime, fFadeInTime, eType, byBalloonType )
    AddBalloonData( pBalloon )

def FadeoutAllBalloon(self, arg1) -> "VOID":
    list.iterator it

    for it in range(m_listBalloon.begin(), m_listBalloon.end()):
        pBalloon = (*it)
        pBalloon.FadeoutMessage()

def AddBalloonData(self, pBalloon) -> "VOID":
    m_listBalloon.push_back( pBalloon )

def RemoveBalloonData(self, pBalloon) -> "VOID":
    list.iterator it

    for it in range(m_listBalloon.begin(), m_listBalloon.end()):
        pCurrentBalloon = (*it)

        if pBalloon == pCurrentBalloon:
            NTL_DELETE( pBalloon )
            m_listBalloon.erase( it )
            return

def RemoveAllBalloonData(self, arg1) -> "VOID":
    list.iterator it

    for it in range(m_listBalloon.begin(), m_listBalloon.end()):
        pBalloon = (*it)
        NTL_DELETE( pBalloon )

    m_listBalloon.clear()

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventShowSpectatorBalloon:
        pData = SNtlEventShowSpectatorBalloon( msg.pData )

        AddSpectatorBalloon( pData.vPos, pData.szMessage, pData.fLifeTime, pData.fFadeInTime, CNtlPLBalloonGui.TYPE_SPECTATOR, pData.byBalloonType )
    elif msg.Id == g_EventHideAllSpectatorBalloon:
        FadeoutAllBalloon()

def OnPaint(self, arg1) -> "VOID":
    for i in range(0, m_nDisplayCount):
        m_aDiaplsyBalloon[i].pBalloon.Paint()

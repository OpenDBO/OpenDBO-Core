# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLCinematicObject.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLCinematicObject.cpp` (778 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLCinematicObject import *  # noqa: F403 (it is fine)

# gui
from gui_renderer import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)


CLICKANI_DELTA_FROM_RB_X = 76
CLICKANI_DELTA_FROM_RB_Y = 37
BALLOON_DELTA_ORIGIN_RB_X = 587
BALLOON_DELTA_ORIGIN_RB_Y = 384
BALLOON_MARGIN_WIDTH = 77
BALLOON_MARGIN_HEIGHT = 83
CINEMATIC_NAME_POS_Y = 677

CINIMATIC_BAR_HEIGHTRATE = 0.16666667 // 768일때

PCSELFOCUS_DELTA_FROM_SELBUTTON_X = 5
CINEMATIC_BACK_ALPHA = 100

PCMESSAGE_PCSELECT_WIDTH = 671
PCMESSAGE_PCSELECT_HEIGHT = 25
PCMESSAGE_PCSELECT_OFFSET_Y = 1
PCMESSAGE_PCSELECT_MIRGIN_X = 60
PCMESSAGE_PCSELECT_POS_Y = 8
PCMESSAGE_PCSELECT_WHOLE_HEIGHT = 105

def __init__(self, rtPos, pParent, pFilename):
    m_pFlash = NTL_NEW gui.CFlash( rtPos, pParent, GetNtlGuiManager().GetSurfaceManager(), pFilename )
    NTL_ASSERT( m_pFlash, "Flash Object fail to allocate" )
    m_pFlash.SetResizeType( gui.CFlash.EXACTFIT )
    m_pFlash.SetFrameCallback( False )
    m_pFlash.PlayMovie( True )

def __del__(self, arg1):
    NTL_DELETE( m_pFlash )

def Update(self, fElapsedTime) -> "RwBool":
    m_pFlash.Update(fElapsedTime)

    return True

CINEMATIC_IMAGE_X = 456
CINEMATIC_IMAGE_Y = 0
CINEMATIC_IMAGE_WIDTH = 768
CINEMATIC_IMAGE_HEIGHT = 768

CNtlPLCinematicObject* CNtlPLCinematicObject.m_pInstance = None

def __init__(self, arg1):
    m_fCurrentTime = 0.0

    m_nCinematicUpperInPosY = 0
    m_nCinematicUpperOutPosY = 0
    m_nCinematicLowerInPosY = 0
    m_nCinematicLowerOutPosY = 0

    m_eBalloonType = BALLOON_TYPE_NORMAL
    m_byPCSelect = 0
    m_byPCSelectCount = 0

    m_pUpdateCallback = None

    m_pstbCanSkipHint = None

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    m_fCurrentTime = 0.0

    m_nCinematicUpperInPosY = 0
    m_nCinematicUpperOutPosY = 0
    m_nCinematicLowerInPosY = 0
    m_nCinematicLowerOutPosY = 0

    m_eBalloonType = BALLOON_TYPE_NORMAL

    m_byPCSelect = 0

    m_pUpdateCallback = None

    m_pstbCanSkipHint = None

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def CreateInstance(self, arg1) -> "RwBool":
    if not m_pInstance:
        m_pInstance = NTL_NEW CNtlPLCinematicObject( "CinematicObject" )
        NTL_ASSERT( m_pInstance, "CNtlPLCinematicObject::CreateInstance : Instance Allocate Fail" )

        if not m_pInstance.Create():
            CNtlPLCinematicObject.DeleteInstance()
            return False
        CNtlPLGuiManager.GetInstance().AddGui( m_pInstance )

    return True

def DeleteInstance(self, arg1) -> "VOID":
    if m_pInstance:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pInstance )
        m_pInstance.Destroy()
        NTL_DELETE( m_pInstance )

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CNtlPLCinematicObject::Create" )

    if not CNtlPLGui.Create( "gui\\Cinematic.rsr", "gui\\Cinematic.srf", "gui\\Cinematic.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )
    m_pImageFrame = (gui.CFrame*)GetComponent( "frmImage" )
    m_pCinematicBack = (gui.CPanel*)GetComponent( "pnlCinematicBack" )
    m_pCinematicLower = (gui.CPanel*)GetComponent( "pnlCinematicLower" )
    m_pCinematicUpper = (gui.CPanel*)GetComponent( "pnlCinematicUpper" )
    m_pText = (gui.CStaticBox*)GetComponent( "stbDialogText" )
    m_pText.SetBkColor( RGB( 242, 236, 204 ) )
    m_pText.SetTextColor( RGB( 16, 16, 16 ) )
    m_pHtmlText = (gui.CHtmlBox*)GetComponent( "htmlDialogText" )
    m_pHtmlText.SetTextBackgroundColor( RGB( 242, 236, 204 ) )
    m_pHtmlText.SetLineSpace( 12 )
    m_pBalloon = (gui.CDialog*)GetComponent( "dlgBalloon" )
    m_pName = (gui.CStaticBox*)GetComponent( "stbName" )
    m_pNameBox = (gui.CDialog*)GetComponent( "dlgName" )

    m_pfrmPCFrame = (gui.CDialog*)GetComponent( "frmPCDialog" )
    m_phtmlPCMessage = (gui.CHtmlBox*)GetComponent( "htmlPCDialogText" )
    m_phtmlPCMessage.SetTextBackgroundColor( RGB( 242, 236, 204 ) )
    m_phtmlPCMessage.SetLineSpace( 12 )

    m_pdlgPCNameBar = (gui.CDialog*)GetComponent( "dlgPCName" )
    m_pstbPCName = (gui.CStaticBox*)GetComponent( "stbPCName" )
    m_pbtnPCSelect[0] = (gui.CButton*)GetComponent( "btn0" )
    m_pbtnPCSelect[1] = (gui.CButton*)GetComponent( "btn1" )
    m_pbtnPCSelect[2] = (gui.CButton*)GetComponent( "btn2" )
    m_pbtnPCSelect[3] = (gui.CButton*)GetComponent( "btn3" )
    m_ppnlPCSelectFocus = (gui.CPanel*)GetComponent( "pnlPCSelectFocus" )


    m_pstbCanSkipHint = NTL_NEW gui.CStaticBox(CRectangle(0, 0, 200, 50), m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER)
    m_pstbCanSkipHint.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE + 20, DEFAULT_FONT_ATTR)
    m_pstbCanSkipHint.SetTextColor(RGB(255, 168, 68))
    m_pstbCanSkipHint.Enable(False)

    m_pstbNameSkipped = NTL_NEW gui.COutputBox(CRectangle(0, 0, 200, 100), m_pThis, GetNtlGuiManager().GetSurfaceManager())
    m_pstbNameSkipped.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pstbNameSkipped.SetTextColor(RGB(255, 255, 255))
    m_pstbNameSkipped.SetMaxLine(6)
    m_pstbNameSkipped.Enable(False)

    m_pCinematicBack.SetColor( 0, 0, 0 )
    m_pCinematicLower.SetColor( 0, 0, 0 )
    m_pCinematicUpper.SetColor( 0, 0, 0 )
    m_surImage.m_SnapShot.rtRect.SetRectWH( CINEMATIC_IMAGE_X, CINEMATIC_IMAGE_Y, CINEMATIC_IMAGE_WIDTH, CINEMATIC_IMAGE_HEIGHT )

    for i in range(0, CINEMATIC_MAX_PC_SELECT):
        m_pbtnPCSelect[i].SetTextStyle( COMP_TEXT_LEFT | COMP_TEXT_VERTICAL_CENTER )
        m_pbtnPCSelect[i].SetTextFocusColor( RGB( 255, 219, 71 ) )
        m_pbtnPCSelect[i].SetTextDownCoordDiff( 0, 2 )

    m_slotMove = m_pImageFrame.SigMove().Connect( self, CNtlPLCinematicObject.OnMove )
    m_slotPaint = m_pImageFrame.SigPaint().Connect( self, CNtlPLCinematicObject.OnPaint )

    FitSizeToScreen( GetNtlGuiManager().GetGuiManager().GetWidth(), GetNtlGuiManager().GetGuiManager().GetHeight() )

    LinkMsg( g_EventResize )

    Show( False )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    UnLinkMsg( g_EventResize )

    DeleteAllFlashObject()

    UnloadImageTexture()

    UnLinkUpdateCallBack()

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def Update(self, fElapsedTime) -> "VOID":
    m_fCurrentTime += fElapsedTime

    if m_pUpdateCallback:
        m_pUpdateCallback.Call( ( fElapsedTime * 1000 ) )

    list.iterator it

    while True:  # was: for(it = m_vecFlash.begin() ; it != m_vecFlash.end() ;)  TODO(snake): figure out what this loop does
        pFlash = (*it)

        if not pFlash.Update( fElapsedTime ):
            NTL_DELETE( pFlash )
            it = m_vecFlash.erase( it )
            CNtlPLEventGenerator.CinematicFlashHide()
        else:
            it += 1

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show( bOpen )

    if bOpen:
        RaiseTop()
        m_pThis.Popup( True )
    else:
        m_pThis.Popup( False )

    return 1

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventResize:
        pData = SNtlPLEventResize( msg.pData )

        FitSizeToScreen( pData.iWidht, pData.iHeight )

def GetPCSelect(self, byIndex) -> "gui.CButton":
    NTL_ASSERT( byIndex >= 0 and byIndex < CINEMATIC_MAX_PC_SELECT, "CNtlPLCinematicObject::SetPCSelect : Invalid Select Index" )

    return m_pbtnPCSelect[byIndex]

def CinematicFadeIn(self, bAlpha, bDirect) -> "VOID":
    if m_fCurrentTime < CINEMATIC_MOVETIME and not bDirect:
        m_pCinematicLower.SetPosition( 0, gui.GetResultLineInterpolation( m_fCurrentTime, CINEMATIC_MOVETIME, m_nCinematicLowerOutPosY, m_nCinematicLowerInPosY ) )
        m_pCinematicUpper.SetPosition( 0, gui.GetResultLineInterpolation( m_fCurrentTime, CINEMATIC_MOVETIME, m_nCinematicUpperOutPosY, m_nCinematicUpperInPosY ) )

        if bAlpha:
            ucAlpha = gui.GetResultLineInterpolation( m_fCurrentTime, CINEMATIC_MOVETIME, 0.0, 255.0 )
            m_pCinematicLower.SetAlpha( ucAlpha )
            m_pCinematicUpper.SetAlpha( ucAlpha )
            m_pNameBox.SetAlpha( ucAlpha )
    else:
        m_pCinematicUpper.SetPosition( 0, m_nCinematicUpperInPosY )
        m_pCinematicLower.SetPosition( 0, m_nCinematicLowerInPosY )

        if bAlpha:
            m_pCinematicLower.SetAlpha( 255 )
            m_pCinematicUpper.SetAlpha( 255 )
            m_pNameBox.SetAlpha( 255 )

def CinematicFadeOut(self, bAlpha, bDirect) -> "VOID":
    if m_fCurrentTime < CINEMATIC_MOVETIME and not bDirect:
        m_pCinematicLower.SetPosition( 0, gui.GetResultLineInterpolation( m_fCurrentTime, CINEMATIC_MOVETIME, m_nCinematicLowerInPosY, m_nCinematicLowerOutPosY ) )
        m_pCinematicUpper.SetPosition( 0, gui.GetResultLineInterpolation( m_fCurrentTime, CINEMATIC_MOVETIME, m_nCinematicUpperInPosY, m_nCinematicUpperOutPosY ) )

        if bAlpha:
            ucAlpha = gui.GetResultLineInterpolation( m_fCurrentTime, CINEMATIC_MOVETIME, 255.0, 0.0 )
            m_pCinematicLower.SetAlpha( ucAlpha )
            m_pCinematicUpper.SetAlpha( ucAlpha )
            m_pNameBox.SetAlpha( ucAlpha )
    else:
        m_pCinematicUpper.SetPosition( 0, m_nCinematicUpperOutPosY )
        m_pCinematicLower.SetPosition( 0, m_nCinematicLowerOutPosY )

        if bAlpha:
            m_pCinematicLower.SetAlpha( 0 )
            m_pCinematicUpper.SetAlpha( 0 )
            m_pNameBox.SetAlpha( 0 )

def CinematicBackFadeIn(self, bDirect, fCurrentTime=0.0 */) -> "VOID":
    if fCurrentTime < CINEMATIC_MOVETIME and not bDirect:
        ucBackAlpha = gui.GetResultLineInterpolation( fCurrentTime, CINEMATIC_MOVETIME, 0.0, CINEMATIC_BACK_ALPHA )
        m_pCinematicBack.SetAlpha( ucBackAlpha )
    else:
        m_pCinematicBack.SetAlpha( CINEMATIC_BACK_ALPHA )

def CinematicBackFadeOut(self, bDirect, fCurrentTime=0.0 */) -> "VOID":
    if fCurrentTime < CINEMATIC_MOVETIME and not bDirect:
        ucBackAlpha = gui.GetResultLineInterpolation( fCurrentTime, CINEMATIC_MOVETIME, CINEMATIC_BACK_ALPHA, 0.0 )
        m_pCinematicBack.SetAlpha( ucBackAlpha )
    else:
        m_pCinematicBack.SetAlpha( 0 )

def IsCinematicShow(self, arg1) -> "RwBool":
    if m_pCinematicUpper.GetPosition().top > m_nCinematicUpperOutPosY:
        return True

    return False

def SetBalloonType(self, eBalloonType) -> "VOID":
    pass  # TODO(snake): port the rest of this
    #std::list<gui::CSurface>* pSurfaceList = m_pBalloon->GetSurface();
    #pSurfaceList->clear();

    #gui::CSurface surface;
    #CRectangle rtScreen = m_pBalloon->GetScreenRect();
    #CRectangle rtClient = m_pBalloon->GetClientRect();

    #// peessitemp 현재 말풍선이 하나임
    #if( eBalloonType == BALLOON_TYPE_NORMAL )
    #{
    #	surface = GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "Cinematic.srf", "srfBalloonType1Body" );
    #	surface.m_Original.rtRect.SetRectWH( rtClient.left, rtClient.top, surface.m_Original.rtRect.GetWidth(), surface.m_Original.rtRect.GetHeight() );
    #	surface.m_SnapShot.rtRect.SetRectWH( rtScreen.left, rtScreen.top, surface.m_Original.rtRect.GetWidth(), surface.m_Original.rtRect.GetHeight() );
    #	pSurfaceList->push_back( surface );
    #	surface = GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "Cinematic.srf", "srfBalloonType1Tail" );
    #	surface.m_Original.rtRect.SetRectWH( rtClient.left + 494, rtClient.top + 219, surface.m_Original.rtRect.GetWidth(), surface.m_Original.rtRect.GetHeight() );
    #	surface.m_SnapShot.rtRect.SetRectWH( rtScreen.left + 494, rtScreen.top + 219, surface.m_Original.rtRect.GetWidth(), surface.m_Original.rtRect.GetHeight() );
    #	pSurfaceList->push_back( surface );
    #}
    #else
    #{
    #	surface = GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "Cinematic.srf", "srfBalloonType1Body" );
    #	surface.m_Original.rtRect.SetRectWH( rtClient.left, rtClient.top, surface.m_Original.rtRect.GetWidth(), surface.m_Original.rtRect.GetHeight() );
    #	surface.m_SnapShot.rtRect.SetRectWH( rtScreen.left, rtScreen.top, surface.m_Original.rtRect.GetWidth(), surface.m_Original.rtRect.GetHeight() );
    #	pSurfaceList->push_back( surface );
    #	surface = GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "Cinematic.srf", "srfBalloonType1Tail" );
    #	surface.m_Original.rtRect.SetRectWH( rtClient.left+ 494, rtClient.top + 219, surface.m_Original.rtRect.GetWidth(), surface.m_Original.rtRect.GetHeight() );
    #	surface.m_SnapShot.rtRect.SetRectWH( rtScreen.left+ 494, rtScreen.top + 219, surface.m_Original.rtRect.GetWidth(), surface.m_Original.rtRect.GetHeight() );
    #	pSurfaceList->push_back( surface );
    #}

def SetImageTexture(self, pFilename) -> "RwBool":
    return LoadImageTexture( pFilename )

def SetImageTexture(self, szPrefix, eState) -> "RwBool":
    buf = [None] * 128  # was RwChar[128]

    sprintf_s( buf, 128, "%s_%d.png", szPrefix, eState )

    return SetImageTexture( buf )

def SetImageAlpha(self, bAlpha) -> "VOID":
    m_surImage.m_SnapShot.uAlpha = bAlpha

def ShowImage(self, bShow) -> "VOID":
    m_bShowImage = bShow

def SetStaticText(self, pText) -> "VOID":
    m_pText.SetText( pText )

    nTextWidth = m_pText.GetWidth()
    nTextHeight = m_pText.GetHeight()

    nBalloonPosX = BALLOON_DELTA_ORIGIN_RB_X - nTextWidth - BALLOON_MARGIN_WIDTH
    nBalloonPosY = BALLOON_DELTA_ORIGIN_RB_Y - nTextHeight - BALLOON_MARGIN_HEIGHT

    rtBalloon: "CRectangle" = None
    rtBalloon.SetRectWH( nBalloonPosX, nBalloonPosY, nTextWidth + BALLOON_MARGIN_WIDTH, nTextHeight + BALLOON_MARGIN_HEIGHT )

    m_pBalloon.SetPosition( rtBalloon )

    #m_pClickAni->SetPosition( rtBalloon.GetWidth() - CLICKANI_DELTA_FROM_RB_X, rtBalloon.GetHeight() - CLICKANI_DELTA_FROM_RB_Y );

def SetHtmlText(self, pText, nSize) -> "VOID":
    m_pHtmlText.SetHtmlFromMemory( pText, nSize )

    nTextWidth = m_pHtmlText.GetWidth()
    nTextHeight = m_pHtmlText.GetHeight()

    nBalloonPosX = BALLOON_DELTA_ORIGIN_RB_X - nTextWidth - BALLOON_MARGIN_WIDTH
    nBalloonPosY = BALLOON_DELTA_ORIGIN_RB_Y - nTextHeight - BALLOON_MARGIN_HEIGHT

    rtBalloon: "CRectangle" = None
    rtBalloon.SetRectWH( nBalloonPosX, nBalloonPosY, nTextWidth + BALLOON_MARGIN_WIDTH, nTextHeight + BALLOON_MARGIN_HEIGHT )

    m_pBalloon.SetPosition( rtBalloon )

    #m_pClickAni->SetPosition( rtBalloon.GetWidth() - CLICKANI_DELTA_FROM_RB_X, rtBalloon.GetHeight() - CLICKANI_DELTA_FROM_RB_Y );

def SetName(self, pName) -> "VOID":
    m_pName.SetText( pName )
    #RwInt32 nWidth = m_pName->GetFitWidthToString();
    #m_pName->SetWidth( nWidth );
    #m_pNameBox->SetWidth( nWidth );

    #RwInt32 nImageWidth = m_surImage.m_SnapShot.rtRect.GetWidth();
    #
    #m_pNameBox->SetPosition( CINEMATIC_IMAGE_X + ( nImageWidth - nWidth  ) / 2, CINEMATIC_NAME_POS_Y );

def SetFocusOnNPCBar(self, bFocusOnNPC) -> "VOID":
    pNPCSurfaceList = m_pNameBox.GetSurface()
    pPCSurfaceList = m_pdlgPCNameBar.GetSurface()

    # peessi: 현재 Alpha값은 Surface만 저장되어 있으므로 문제. Alpha값을 저장하는 인터페이스를 만들지 검토.
    RwUInt8 byPCAlpha, byNPCAlpha

    if pNPCSurfaceList.empty():
        byNPCAlpha = 255
    else:
        byNPCAlpha = pNPCSurfaceList.front().m_SnapShot.uAlpha
        pNPCSurfaceList.clear()

    if pPCSurfaceList.empty():
        byPCAlpha = 255
    else:
        byPCAlpha = pPCSurfaceList.front().m_SnapShot.uAlpha
        pPCSurfaceList.clear()

    if bFocusOnNPC:
        m_pNameBox.AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "Cinematic.srf", "srfNPCNameFocus_1" ) )
        m_pNameBox.AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "Cinematic.srf", "srfNPCNameFocus_2" ) )
        m_pdlgPCNameBar.AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "Cinematic.srf", "srfPCName_1" ) )
        m_pdlgPCNameBar.AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "Cinematic.srf", "srfPCName_2" ) )
    else:
        m_pNameBox.AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "Cinematic.srf", "srfNPCName_1" ) )
        m_pNameBox.AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "Cinematic.srf", "srfNPCName_2" ) )
        m_pdlgPCNameBar.AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "Cinematic.srf", "srfPCNameFocus_1" ) )
        m_pdlgPCNameBar.AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "Cinematic.srf", "srfPCNameFocus_2" ) )

    m_pNameBox.SetAlpha( byNPCAlpha )
    m_pdlgPCNameBar.SetAlpha( byPCAlpha )

def SetPCMessage(self, pText, nSize) -> "VOID":
    m_phtmlPCMessage.SetHtmlFromMemory( pText, nSize )

def SetPCName(self, pName) -> "VOID":
    m_pstbPCName.SetText( pName )

def SetPCSelect(self, byIndex, strText) -> "VOID":
    NTL_ASSERT( byIndex >= 0 and byIndex < CINEMATIC_MAX_PC_SELECT, "CNtlPLCinematicObject::SetPCSelect : Invalid Select Index" )

    m_pbtnPCSelect[byIndex].SetText( strText )

def SetPCSelectValue(self, byIndex) -> "VOID":
    pSelButton = GetPCSelect( byIndex )

    rtPosition = pSelButton.GetPosition()

    m_ppnlPCSelectFocus.SetPosition( rtPosition.left - m_ppnlPCSelectFocus.GetWidth() - PCSELFOCUS_DELTA_FROM_SELBUTTON_X, rtPosition.top + ( pSelButton.GetHeight() - m_ppnlPCSelectFocus.GetHeight() ) / 2 )

    m_byPCSelect = byIndex

def SetPCSelectRegion(self, byTotalCount, byPCSelectRegionHeight, bShowProc) -> "VOID":
    for i in range(0, CINEMATIC_MAX_PC_SELECT):
        pSelectButton = GetPCSelect( i )

        if i >= byTotalCount:
            if bShowProc:
                pSelectButton.Show( False )
                pSelectButton.Enable( True )
        else:
            nSelectButtonPosY = PCMESSAGE_PCSELECT_POS_Y + byPCSelectRegionHeight / byTotalCount * i +
            ( byPCSelectRegionHeight / byTotalCount - PCMESSAGE_PCSELECT_HEIGHT + PCMESSAGE_PCSELECT_OFFSET_Y ) / 2
            rect: "CRectangle" = None
            rect.SetRectWH( PCMESSAGE_PCSELECT_MIRGIN_X, nSelectButtonPosY, PCMESSAGE_PCSELECT_WIDTH, PCMESSAGE_PCSELECT_HEIGHT )

            pSelectButton.SetPosition( rect )
            if bShowProc:
                pSelectButton.Show( True )
                pSelectButton.Enable( True )

    m_byPCSelectCount = byTotalCount

def DisableAllPCSelect(self, arg1) -> "VOID":
    for i in range(0, CINEMATIC_MAX_PC_SELECT):
        pSelectButton = GetPCSelect( i )
        pSelectButton.Enable( False )

def AddFlashObject(self, pFlash) -> "VOID":
    m_vecFlash.push_back( pFlash )

def DeleteAllFlashObject(self, arg1) -> "VOID":
    list.iterator it

    for it in range(m_vecFlash.begin(), m_vecFlash.end()):
        pFlash = (*it)
        NTL_DELETE( pFlash )

    m_vecFlash.clear()

def IsFlashObjectUpdated(self, arg1) -> "RwBool":
    if m_vecFlash.size() == 0:
        return False
    else:
        return True

def InitShowSetting(self, arg1) -> "VOID":
    # 각 Begin State에서 한번씩 호출 후 조정. This는 DialogManager에서 조정.
    m_pCinematicUpper.Show( True )
    m_pCinematicLower.Show( True )
    m_pHtmlText.Show( True )
    m_pText.Show( True )
    m_pName.Show( True )
    m_pImageFrame.Show( True )
    ShowImage( True )
    m_pBalloon.Show( True )

    # PC Dialog는 Quest에서만 사용하므로 기본적으로 Show False
    m_pfrmPCFrame.Show( False )

def FitSizeToScreen(self, nWidth, nHeight) -> "VOID":
    # 횡으로만 가운데 정렬, 종으로는 맨 밑에.
    RwInt32 nNewXPos, nNewYPos
    nNewXPos = ( nWidth - CINEMATIC_DEFAULT_WIDTH ) / 2
    nNewYPos = nHeight - CINEMATIC_DEFAULT_HEIGHT

    # 몇픽셀 정도의 오차를 피할수 없다.
    nBarHeight = (nHeight * CINIMATIC_BAR_HEIGHTRATE + 0.5)

    # Cinematic LowerBar Fix Pos
    rtLowerBar = m_pCinematicLower.GetPosition()
    nBarYPos = rtLowerBar.bottom * nBarHeight / rtLowerBar.GetHeight()
    if nBarYPos < nHeight:
        nBarYPos = nHeight
    rtLowerBar.bottom = nBarYPos
    rtLowerBar.top = nBarYPos - nBarHeight
    m_pCinematicLower.SetPosition( rtLowerBar )

    rtUpperBar = m_pCinematicUpper.GetPosition()
    nBarYPos = rtUpperBar.top * nBarHeight / rtUpperBar.GetHeight()
    if nBarYPos > 0:
        nBarYPos = 0
    rtUpperBar.top = nBarYPos
    rtUpperBar.bottom = nBarYPos + nBarHeight
    m_pCinematicUpper.SetPosition( rtUpperBar )

    m_pThis.SetSize( nWidth, nHeight )
    m_pImageFrame.SetPosition( nNewXPos, nNewYPos )

    # Cinematic Bar Pos Factor
    m_nCinematicLowerInPosY = nHeight - nBarHeight
    m_nCinematicLowerOutPosY = nHeight
    m_nCinematicUpperInPosY = 0
    m_nCinematicUpperOutPosY = -nBarHeight

    # Cinematic Bar size
    surfacelist = m_pCinematicLower.GetSurface()
    it: "list.iterator" = None
    pSurface = None

    for it in range(surfacelist.begin(), surfacelist.end()):
        pSurface = &(*it)
        pSurface.m_SnapShot.rtRect.right = nWidth
        pSurface.m_Original.rtRect.right = nWidth
        pSurface.m_SnapShot.rtRect.bottom = pSurface.m_SnapShot.rtRect.top + nBarHeight
        pSurface.m_Original.rtRect.bottom = nBarHeight

    surfacelist = m_pCinematicUpper.GetSurface()
    for it in range(surfacelist.begin(), surfacelist.end()):
        pSurface = &(*it)
        pSurface.m_SnapShot.rtRect.right = nWidth
        pSurface.m_Original.rtRect.right = nWidth
        pSurface.m_SnapShot.rtRect.bottom = pSurface.m_SnapShot.rtRect.top + nBarHeight
        pSurface.m_Original.rtRect.bottom = nBarHeight

    surfacelist = m_pCinematicBack.GetSurface()
    for it in range(surfacelist.begin(), surfacelist.end()):
        pSurface = &(*it)
        pSurface.m_SnapShot.rtRect.right = nWidth
        pSurface.m_Original.rtRect.right = nWidth
        pSurface.m_SnapShot.rtRect.bottom = nHeight
        pSurface.m_Original.rtRect.bottom = nHeight

    # Flash
    list.iterator itf

    for itf in range(m_vecFlash.begin(), m_vecFlash.end()):
        pFlash = (*itf)
        pFlash.GetFlashObject().SetSize( nWidth, nHeight )

    # PCMessage
    rtPCFrame: "CRectangle" = None
    rtPCFrame = m_pfrmPCFrame.GetPosition()
    rtPCFrame.SetRectWH( nNewXPos, nHeight - nBarHeight, rtPCFrame.GetWidth(), nBarHeight )
    m_pfrmPCFrame.SetPosition( rtPCFrame )

    nPCFrameTextRegionHeight = nBarHeight - 19  # MagicalNumber : 이미지로 가리는 부분이 19 pixel 만큼.

    rtPCMessage = m_phtmlPCMessage.GetPosition()
    nPCMessagePosY = ( nPCFrameTextRegionHeight - rtPCMessage.GetHeight() ) / 2 + 8  # MagicalNumber : 윗쪽 이미지는 8Pixel
    if nPCMessagePosY < 8:
        nPCMessagePosY = 8
    m_phtmlPCMessage.SetPosition( rtPCMessage.left, nPCMessagePosY )
    SetPCSelectRegion( m_byPCSelectCount, nPCFrameTextRegionHeight, False )
    SetPCSelectValue( m_byPCSelect )


    m_pstbCanSkipHint.SetPosition(nWidth / 2 - m_pstbCanSkipHint.GetWidth() / 2, 50)
    m_pstbNameSkipped.SetPosition(30, nHeight - 150)

def LoadImageTexture(self, pFilename) -> "RwBool":
    strFilename: "str" = None

    strFilename = "illust\\"
    strFilename += pFilename

    UnloadImageTexture()

    pTexture = g_TextureMgr.CreateTexture( strFilename.c_str() )

    if not pTexture:
        return False


    m_surImage.m_pTexture = pTexture
    return True

def UnloadImageTexture(self, arg1) -> "VOID":
    if m_surImage.m_pTexture:
        g_TextureMgr.DeleteTexture( m_surImage.m_pTexture )
        m_surImage.m_pTexture = None

def OnMove(self, nOldX, nOldY) -> "VOID":
    rect = m_pImageFrame.GetScreenRect()

    nWidth = m_surImage.m_SnapShot.rtRect.GetWidth()
    nHeight = m_surImage.m_SnapShot.rtRect.GetHeight()

    m_surImage.m_SnapShot.rtRect.SetRectWH( rect.left + CINEMATIC_IMAGE_X, rect.top + CINEMATIC_IMAGE_Y, nWidth, nHeight )

def OnPaint(self, arg1) -> "VOID":
    if m_bShowImage:
        g_GuiRenderer.RenderQueue( m_surImage.m_SnapShot, m_surImage.m_pTexture, False, m_surImage.m_fAngle )

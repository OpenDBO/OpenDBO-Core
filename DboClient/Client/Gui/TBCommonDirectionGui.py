# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBCommonDirectionGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/TBCommonDirectionGui.cpp` (896 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from TBCommonDirectionGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlWorldConceptTB import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)

# client
from DboGlobal import *  # noqa: F403 (it is fine)

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# stCOMMONINFO

def SizePosCalculation(self, pComponent, rtOriginal, nScreenWidth, nScreenHeight, bResize=False */) -> "VOID":
    rtRect: "CRectangle" = None

    if bResize:
        rtRect.SetRectWH( nScreenWidth * rtOriginal.left / TB_DIRECT_BASIS_WIDTH, nScreenHeight * rtOriginal.top / TB_DIRECT_BASIS_HEIGHT, nScreenWidth * rtOriginal.GetWidth() / TB_DIRECT_BASIS_WIDTH, nScreenHeight * rtOriginal.GetHeight() / TB_DIRECT_BASIS_HEIGHT )
    else:
        rtRect.SetRectWH( ( nScreenWidth - rtOriginal.GetWidth() ) / 2, ( nScreenHeight - rtOriginal.GetHeight() ) / 2, rtOriginal.GetWidth(), rtOriginal.GetHeight() )

    pComponent.SetPosition( rtRect )

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# stSCROLLINFO

def Create(self, pScroll, pText) -> "VOID":
    if pScroll:
        bValid = True
        pflaScroll = pScroll
        phtmlText = pText
        rtOriginalScroll = pScroll.GetPosition()

        slotScrollMovieEnd = pflaScroll.SigMovieEnd().Connect( self, stSCROLLINFO.OnScrollMovieEnd )
        slotScrollFSCallBack = pflaScroll.SigFSCallBack().Connect( self, stSCROLLINFO.OnScrollFSCallBack )

        pflaScroll.Show( False )
        phtmlText.Show( False )

def Destroy(self, arg1) -> "VOID":
    pflaScroll.SigMovieEnd().Disconnect( slotScrollMovieEnd )
    pflaScroll.SigFSCallBack().Disconnect( slotScrollFSCallBack )

    bValid = False
    pflaScroll = None

def Update(self, fElapsedTime) -> "VOID":
    if bValid:
        pflaScroll.Update( fElapsedTime )
        phtmlText.Update( fElapsedTime )

def StartMovie(self, arg1) -> "VOID":
    if bValid:
        pflaScroll.Show( True )
        pflaScroll.RestartMovie()

def EndMovie(self, arg1) -> "VOID":
    if bValid:
        pflaScroll.Show( False )
        pflaScroll.PlayMovie( False )

def ReCalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID":
    if IsValid():
        SizePosCalculation( pflaScroll, rtOriginalScroll, nScreenWidth, nScreenHeight )

def SetHtmlText(self, szHtmlFileName) -> "VOID":
    if bValid:
        phtmlText.SetHtmlFromFile( szHtmlFileName )

def OnScrollMovieEnd(self, pComponent) -> "VOID":
    EndMovie()

def OnScrollFSCallBack(self, szCommand, szArgs) -> "VOID":
    if not strcmp( szCommand, "TextStart" ):
        #phtmlText->Show( true );
        #phtmlText->SetPlayPage( 0 );
        #phtmlText->SetIntervalTextEnable( 0.01f );

        pflaScroll.Invoke( "CloseScroll", "" )
    elif not strcmp( szCommand, "TextEnd" ):
        phtmlText.SetIntervalTextDisable()
        phtmlText.Show( False )

def OnScrollPageDone(self, nPage) -> "VOID":
    # 마지막 페이지가 끝났을 때
    if nPage + 1 >= phtmlText.GetIntervalPageNums():
        pflaScroll.Invoke( "CloseScroll", "" )
    else:
        phtmlText.SetNextPage()

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# stONELINE

def Create(self, pFirst) -> "VOID":
    if pFirst:
        bValid = True
        pflaFirst = pFirst
        rtOriginalFirst = pflaFirst.GetPosition()

        slotFirstMovieEnd = pflaFirst.SigMovieEnd().Connect( self, stONELINE.OnFirstMovieEnd )

def Destroy(self, arg1) -> "VOID":
    pflaFirst.SigMovieEnd().Disconnect( slotFirstMovieEnd )

    bValid = False
    pflaFirst = None
    byObjectID = INVALID_BYTE

def LoadFlash(self, szFirst, byID) -> "VOID":
    if bValid:
        pflaFirst.Load( szFirst, True )

        ReCalcPosition( GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight() )

        byObjectID = byID
        EndMovie()

def Update(self, fElapsedTime) -> "VOID":
    if bValid and pflaFirst.IsPlayMovie():
        pflaFirst.Update( fElapsedTime )

def StartMovie(self, arg1) -> "VOID":
    if bValid:
        pflaFirst.Show( True )
        pflaFirst.RestartMovie()

def EndMovie(self, arg1) -> "VOID":
    if bValid:
        pflaFirst.Show( False )
        pflaFirst.PlayMovie( False )

def ReCalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID":
    if IsValid():
        SizePosCalculation( pflaFirst, rtOriginalFirst, nScreenWidth, nScreenHeight )

def OnFirstMovieEnd(self, pComponent) -> "VOID":
    EndMovie()

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# stTWOLINE

def Create(self, pFirst, pSecond) -> "VOID":
    if pFirst and pSecond:
        bValid = True
        pflaFirst = pFirst
        pflaSecond = pSecond

        rtOriginalFirst = pflaFirst.GetPosition()
        rtOriginalSecond = pflaSecond.GetPosition()

        slotFirstMovieEnd = pflaFirst.SigMovieEnd().Connect( self, stTWOLINE.OnFirstMovieEnd )
        slotSecondMovieEnd = pflaSecond.SigMovieEnd().Connect( self, stTWOLINE.OnSecondMovieEnd )

        pflaFirst.Show( False )
        pflaSecond.Show( False )

def Destroy(self, arg1) -> "VOID":
    pflaFirst.SigMovieEnd().Disconnect( slotFirstMovieEnd )
    pflaSecond.SigMovieEnd().Disconnect( slotSecondMovieEnd )

    bValid = False
    pflaFirst = None
    pflaSecond = None
    byObjectID = INVALID_BYTE
    bAutoFoward = False

def LoadFlash(self, szFirst, szSecond, byID, autoFoward) -> "VOID":
    if bValid:
        pflaFirst.Load( szFirst, True )
        pflaSecond.Load( szSecond, True )

        ReCalcPosition( GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight() )

        byObjectID = byID
        bAutoFoward = autoFoward

        # 초기화
        EndMovie()

def Update(self, fElapsedTime) -> "VOID":
    if bValid:
        pflaFirst.Update( fElapsedTime )
        pflaSecond.Update( fElapsedTime )

def StartFirstMovie(self, arg1) -> "VOID":
    if bValid:
        pflaFirst.Show( True )
        pflaFirst.PlayMovie( True )

def StartSecondMovie(self, arg1) -> "VOID":
    if bValid:
        pflaSecond.Show( True )
        pflaSecond.PlayMovie( True )

def EndMovie(self, arg1) -> "VOID":
    if bValid:
        pflaFirst.PlayMovie( False )
        pflaFirst.Show( False )
        pflaSecond.PlayMovie( False )
        pflaSecond.Show( False )

def ReCalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID":
    if IsValid():
        SizePosCalculation( pflaFirst, rtOriginalFirst, nScreenWidth, nScreenHeight )
        SizePosCalculation( pflaSecond, rtOriginalSecond, nScreenWidth, nScreenHeight )

def OnFirstMovieEnd(self, pComponent) -> "VOID":
    if bAutoFoward:
        pflaSecond.Show( True )
        pflaSecond.PlayMovie( True )

def OnSecondMovieEnd(self, pComponent) -> "VOID":
    EndMovie()

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CTBCommonDirectionGui

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Update(self, fElapsed) -> "VOID":
    #m_stScroll.Update( fElapsed );
    m_stOneLine.Update( fElapsed )
    m_stTwoLine.Update( fElapsed )

def HandleEvents(self, msg) -> "VOID":
    pass  # TODO(snake): port the rest of this


def ReCalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID":
    #m_stScroll.ReCalcPosition( nScreenWidth, nScreenHeight );
    m_stOneLine.ReCalcPosition( nScreenWidth, nScreenHeight )
    m_stTwoLine.ReCalcPosition( nScreenWidth, nScreenHeight )
    m_pThis.SetSize( nScreenWidth, nScreenHeight )

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# stCOMMONMEMBERINFO

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Show(self, bShow) -> "VOID":
    pDialog.Show( bShow )

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# stINDIVIDUALINFO

MEMBERINFO_FONTCOLOR = RGB( 255, 189, 77 )

def __init__(self, arg1):
    super().__init__()  # was a C++ initializer list: pstbName( NULL ), pstbLevel( NULL ), pstbLevelValue( NULL ), pstbBattleRecord( NULL ), pstbBattleRecordValue( NULL ),
    pstbGuildName( None ), pstbGuildNameValue( None ), ppnlClass( None )


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


INDIVIDUAL_INFO_ITEM_TITLE_X = 23
INDIVIDUAL_INFO_ITEM_TITLE_WIDTH = 120
INDIVIDUAL_INFO_ITEM_TITLE_HEIGHT = 18

INDIVIDUAL_INFO_ITEM_VALUE_X = 176
INDIVIDUAL_INFO_ITEM_VALUE_WIDTH = 170
INDIVIDUAL_INFO_ITEM_VALUE_HEIGHT = 18

INDIVIDUAL_INFO_ITEM1_Y = 86
INDIVIDUAL_INFO_ITEM2_Y = 122
INDIVIDUAL_INFO_ITEM3_Y = 164

INDIVIDUAL_INFO_ITEM_FONT_SIZE = 115

def Create(self, pParent) -> "VOID":
    pSurfaceManager = GetNtlGuiManager().GetSurfaceManager()
    rect: "CRectangle" = None

    pDialog = NTL_NEW gui.CDialog( pParent, pSurfaceManager )

    rect.SetRectWH( 120, 40, 200, 22 )
    pstbName = NTL_NEW gui.CStaticBox( rect, pDialog, pSurfaceManager, COMP_TEXT_LEFT | COMP_TEXT_UP )
    pstbName.CreateFontStd( DEFAULT_FONT, 135, 0 )
    pstbName.SetTextColor( MEMBERINFO_FONTCOLOR )
    pstbName.Enable( False )

    rect.SetRectWH( INDIVIDUAL_INFO_ITEM_TITLE_X, INDIVIDUAL_INFO_ITEM1_Y, INDIVIDUAL_INFO_ITEM_TITLE_WIDTH, INDIVIDUAL_INFO_ITEM_TITLE_HEIGHT )
    pstbLevel = NTL_NEW gui.CStaticBox( rect, pDialog, pSurfaceManager, COMP_TEXT_RIGHT | COMP_TEXT_UP )
    pstbLevel.CreateFontStd( DEFAULT_FONT, INDIVIDUAL_INFO_ITEM_FONT_SIZE, 0 )
    pstbLevel.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_LEVEL" ) )
    pstbLevel.Enable( False )

    rect.SetRectWH( INDIVIDUAL_INFO_ITEM_VALUE_X, INDIVIDUAL_INFO_ITEM1_Y, INDIVIDUAL_INFO_ITEM_VALUE_WIDTH, INDIVIDUAL_INFO_ITEM_VALUE_HEIGHT )
    pstbLevelValue = NTL_NEW gui.CStaticBox( rect, pDialog, pSurfaceManager, COMP_TEXT_LEFT | COMP_TEXT_UP )
    pstbLevelValue.CreateFontStd( DEFAULT_FONT, INDIVIDUAL_INFO_ITEM_FONT_SIZE, 0 )
    pstbLevelValue.SetTextColor( MEMBERINFO_FONTCOLOR )
    pstbLevelValue.Enable( False )

    rect.SetRectWH( INDIVIDUAL_INFO_ITEM_TITLE_X, INDIVIDUAL_INFO_ITEM2_Y, INDIVIDUAL_INFO_ITEM_TITLE_WIDTH, INDIVIDUAL_INFO_ITEM_TITLE_HEIGHT )
    pstbBattleRecord = NTL_NEW gui.CStaticBox( rect, pDialog, pSurfaceManager, COMP_TEXT_RIGHT | COMP_TEXT_UP )
    pstbBattleRecord.CreateFontStd( DEFAULT_FONT, INDIVIDUAL_INFO_ITEM_FONT_SIZE, 0 )
    pstbBattleRecord.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_PRIVATE_RECORD" ) )
    pstbBattleRecord.Enable( False )

    rect.SetRectWH( INDIVIDUAL_INFO_ITEM_VALUE_X, INDIVIDUAL_INFO_ITEM2_Y, INDIVIDUAL_INFO_ITEM_VALUE_WIDTH, INDIVIDUAL_INFO_ITEM_VALUE_HEIGHT )
    pstbBattleRecordValue = NTL_NEW gui.CStaticBox( rect, pDialog, pSurfaceManager, COMP_TEXT_LEFT | COMP_TEXT_UP )
    pstbBattleRecordValue.CreateFontStd( DEFAULT_FONT, INDIVIDUAL_INFO_ITEM_FONT_SIZE, 0 )
    pstbBattleRecordValue.SetTextColor( MEMBERINFO_FONTCOLOR )
    pstbBattleRecordValue.Enable( False )

    rect.SetRectWH( INDIVIDUAL_INFO_ITEM_TITLE_X, INDIVIDUAL_INFO_ITEM3_Y, INDIVIDUAL_INFO_ITEM_TITLE_WIDTH, INDIVIDUAL_INFO_ITEM_TITLE_HEIGHT )
    pstbGuildName = NTL_NEW gui.CStaticBox( rect, pDialog, pSurfaceManager, COMP_TEXT_RIGHT | COMP_TEXT_UP )
    pstbGuildName.CreateFontStd( DEFAULT_FONT, INDIVIDUAL_INFO_ITEM_FONT_SIZE, 0 )
    pstbGuildName.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_GUILD_NAME" ) )
    pstbGuildName.Enable( False )

    rect.SetRectWH( INDIVIDUAL_INFO_ITEM_VALUE_X, INDIVIDUAL_INFO_ITEM3_Y, INDIVIDUAL_INFO_ITEM_VALUE_WIDTH, INDIVIDUAL_INFO_ITEM_VALUE_HEIGHT )
    pstbGuildNameValue = NTL_NEW gui.CStaticBox( rect, pDialog, pSurfaceManager, COMP_TEXT_LEFT | COMP_TEXT_UP )
    pstbGuildNameValue.CreateFontStd( DEFAULT_FONT, INDIVIDUAL_INFO_ITEM_FONT_SIZE, 0 )
    pstbGuildNameValue.SetTextColor( MEMBERINFO_FONTCOLOR )
    pstbGuildNameValue.Enable( False )

    rect.SetRectWH( 92, 40, 19, 19 )
    ppnlClass = NTL_NEW gui.CPanel( rect, pDialog, pSurfaceManager )

    Show( False )

def SetBluePos(self, arg1) -> "VOID":
    pDialog.SetPosition( 625, 337 )

    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
    NTL_ASSERT( pTBWorldConcept, "stINDIVIDUALINFO::SetBluePos : must World concept is valid" )

    pBlueTeam = pTBWorldConcept.GetBlueTeam()

    if not pBlueTeam:
        return

    iter = pBlueTeam.vecpMember.begin()
    if iter == pBlueTeam.vecpMember.end():
        return

    pMember = *iter

    SetData( pMember )

def SetRedPos(self, arg1) -> "VOID":
    pDialog.SetPosition( 20, 337 )

    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
    NTL_ASSERT( pTBWorldConcept, "stINDIVIDUALINFO::SetBluePos : must World concept is valid" )

    pRedTeam = pTBWorldConcept.GetRedTeam()

    if not pRedTeam:
        return

    iter = pRedTeam.vecpMember.begin()
    if iter == pRedTeam.vecpMember.end():
        return

    pMember = *iter

    SetData( pMember )

def SetData(self, pMember) -> "VOID":
    pstbName.SetText( pMember.wstrName.c_str() )

    ppnlClass.ClearSurface()
    ppnlClass.AddSurface( Logic_GetPCClassIconSurface( pMember.byClass, False ) )
    ppnlClass.SetToolTip( Logic_GetClassName( pMember.byClass ) )

    pstbLevelValue.Format( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_LEVEL_VALUE" ), pMember.byLevel )

    if pMember.wstrGuildName.size():
        pstbGuildNameValue.SetText( pMember.wstrGuildName.c_str() )
    else:
        pstbGuildNameValue.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_NOT_IN_GUILD" ) )

    pstbBattleRecordValue.Format( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_RECORD_DATA" ), pMember.wWinCount + pMember.wLoseCount + pMember.wDrawCount, pMember.wWinCount, pMember.wLoseCount )

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# stPARTYINFO

def __init__(self, arg1):
    super().__init__()  # was a C++ initializer list: pItemDialog( NULL ), ppnlClass( NULL ), pstbName( NULL ), pstbLevel( NULL ), pstbRankPoint( NULL )


PARTY_INFO_ITEM_HEIGHT = 18
PARTY_INFO_ITEM_FONT_SIZE = 115

def Create(self, pParent) -> "VOID":
    pSurfaceManager = GetNtlGuiManager().GetSurfaceManager()
    rect: "CRectangle" = None

    pItemDialog = NTL_NEW gui.CDialog( pParent, pSurfaceManager )

    rect.SetRectWH( 92, 0, 160, PARTY_INFO_ITEM_HEIGHT )
    pstbName = NTL_NEW gui.CStaticBox( rect, pItemDialog, pSurfaceManager, COMP_TEXT_LEFT | COMP_TEXT_UP )
    pstbName.CreateFontStd( DEFAULT_FONT, PARTY_INFO_ITEM_FONT_SIZE, 0 )
    pstbName.Enable( False )
    rect.SetRectWH( 259, 0, 70, PARTY_INFO_ITEM_HEIGHT )
    pstbLevel = NTL_NEW gui.CStaticBox( rect, pItemDialog, pSurfaceManager, COMP_TEXT_LEFT | COMP_TEXT_UP )
    pstbLevel.CreateFontStd( DEFAULT_FONT, PARTY_INFO_ITEM_FONT_SIZE, 0 )
    pstbLevel.SetTextColor( MEMBERINFO_FONTCOLOR )
    pstbLevel.Enable( False )
    rect.SetRectWH( 56, 0, 19, 19 )
    ppnlClass = NTL_NEW gui.CPanel( rect, pItemDialog, pSurfaceManager )

def SetPos(self, byIndex) -> "VOID":
    pItemDialog.SetPosition( 0, 35 + byIndex * 36 )

def SetData(self, pMember) -> "VOID":
    pstbName.SetText( pMember.wstrName.c_str() )

    ppnlClass.ClearSurface()
    ppnlClass.AddSurface( Logic_GetPCClassIconSurface( pMember.byClass, False ) )
    ppnlClass.SetToolTip( Logic_GetClassName( pMember.byClass ) )

    # 서버데이터 필요
    pstbLevel.Format( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_LEVEL_VALUE" ), pMember.byLevel )

def Show(self, bShow) -> "VOID":
    pItemDialog.Show( bShow )

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# stPARTYINFO

def __init__(self, arg1):
    pass  # TODO(snake): port the rest of this


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, pParent) -> "VOID":
    pSurfaceManager = GetNtlGuiManager().GetSurfaceManager()

    pDialog = NTL_NEW gui.CDialog( pParent, pSurfaceManager )

    for i in range(0, NTL_MAX_MEMBER_IN_PARTY):
        aPartyMemberItem[i].Create( pDialog )
        aPartyMemberItem[i].Show( False )

    Show( False )

def SetBluePos(self, arg1) -> "VOID":
    pDialog.SetPosition( 625, 340 )

    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
    NTL_ASSERT( pTBWorldConcept, "stINDIVIDUALINFO::SetBluePos : must World concept is valid" )

    for i in range(0, NTL_MAX_MEMBER_IN_PARTY):
        aPartyMemberItem[i].Show( False )

    pBlueTeam = pTBWorldConcept.GetBlueTeam()

    if not pBlueTeam:
        return

    iter = pBlueTeam.vecpMember.begin()

    while True:  # was: for(RwUInt8 i = 0 ; iter != pBlueTeam->vecpMember.end() ; ++iter, ++i)  TODO(snake): figure out what this loop does
        pMember = *iter
        aPartyMemberItem[i].SetData( pMember )
        aPartyMemberItem[i].SetPos( i )
        aPartyMemberItem[i].Show( True )

def SetRedPos(self, arg1) -> "VOID":
    pDialog.SetPosition( 20, 340 )

    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
    NTL_ASSERT( pTBWorldConcept, "stINDIVIDUALINFO::SetRedPos : must World concept is valid" )

    for i in range(0, NTL_MAX_MEMBER_IN_PARTY):
        aPartyMemberItem[i].Show( False )

    pRedTeam = pTBWorldConcept.GetRedTeam()

    if not pRedTeam:
        return

    iter = pRedTeam.vecpMember.begin()

    while True:  # was: for(RwUInt8 i = 0 ; iter != pRedTeam->vecpMember.end() ; ++iter, ++i)  TODO(snake): figure out what this loop does
        pMember = *iter
        aPartyMemberItem[i].SetData( pMember )
        aPartyMemberItem[i].SetPos( i )
        aPartyMemberItem[i].Show( True )

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# stMEMBERINFO

def __del__(self, arg1):
    NTL_DELETE( pMemberInfo )

def Create(self, pTeam) -> "VOID":
    if pTeam:
        bValid = True
        pflaTeam = pTeam
        rtOriginalTeam = pflaTeam.GetPosition()

        pflaTeam.Show( False )

        slotMovieEnd = pflaTeam.SigMovieEnd().Connect( self, stMEMBERINFO.OnMovieEnd )
        slotFSCallBack = pflaTeam.SigFSCallBack().Connect( self, stMEMBERINFO.OnFSCallBack )

def Destroy(self, arg1) -> "VOID":
    pflaTeam.SigMovieEnd().Disconnect( slotMovieEnd )
    pflaTeam.SigFSCallBack().Disconnect( slotFSCallBack )

    bValid = False
    pflaTeam = None

def LoadFlash(self, szFile) -> "VOID":
    if bValid:
        pflaTeam.Load( szFile, True )
        ReCalcPosition( GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight() )

def SetMemberInfo(self, pInfo) -> "VOID":
    NTL_DELETE( pMemberInfo )
    pMemberInfo = pInfo

def Update(self, fElapsedTime) -> "VOID":
    if bValid:
        pflaTeam.Update( fElapsedTime )

def StartMovie(self, arg1) -> "VOID":
    if bValid:
        pflaTeam.Show( True )
        pflaTeam.RestartMovie()

def EndMovie(self, arg1) -> "VOID":
    if bValid:
        pflaTeam.PlayMovie( False )
        pflaTeam.Show( False )

def ReCalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID":
    if IsValid():
        SizePosCalculation( pflaTeam, rtOriginalTeam, nScreenWidth, nScreenHeight )

def OnMovieEnd(self, pComponent) -> "VOID":
    EndMovie()

def OnFSCallBack(self, szCommand, szArgs) -> "VOID":
    if not strcmp( szCommand, "TextStart" ):
        if pMemberInfo:
            pMemberInfo.Show( True )
    elif not strcmp( szCommand, "TextEnd" ):
        if pMemberInfo:
            pMemberInfo.Show( False )

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# stSCOREINFO

def Create(self, pScore) -> "VOID":
    if pScore:
        bValid = True
        pflaScore = pScore
        rtOriginalScore = pflaScore.GetPosition()

        pflaScore.Show( False )

def Destroy(self, arg1) -> "VOID":
    bValid = False
    pflaScore = None

def LoadFlash(self, szFile) -> "VOID":
    if bValid:
        pflaScore.Load(szFile, True)
        ReCalcPosition(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())

        EndMovie()

def Update(self, fElapsedTime) -> "VOID":
    if bValid:
        pflaScore.Update( fElapsedTime )

def StartMovie(self, arg1) -> "VOID":
    if bValid:
        pflaScore.RestartMovie()
        pflaScore.Show(True)

def EndMovie(self, arg1) -> "VOID":
    if bValid:
        pflaScore.PlayMovie(False)
        pflaScore.Show(False)


def ReCalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID":
    if IsValid():
        SizePosCalculation( pflaScore, rtOriginalScore, nScreenWidth, nScreenHeight )

def SetScore(self, nBlue, nRed) -> "VOID":
    if bValid:
        pflaScore.Invoke( "Set_Score", "%d,%d", nRed, nBlue )

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CTBMainCommonDirectionGui

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CTBCommonDirectionGui( pName )


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Update(self, fElapsed) -> "VOID":
    CTBCommonDirectionGui.Update( fElapsed )

    m_stBlueMember.Update( fElapsed )
    m_stRedMember.Update( fElapsed )
    m_stScore.Update( fElapsed )

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventResize:
        pData = SNtlPLEventResize( msg.pData )
        ReCalcPosition( pData.iWidht, pData.iHeight )

def ReCalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID":
    CTBCommonDirectionGui.ReCalcPosition( nScreenWidth, nScreenHeight )

    m_stBlueMember.ReCalcPosition( nScreenWidth, nScreenHeight )
    m_stRedMember.ReCalcPosition( nScreenWidth, nScreenHeight )
    m_stScore.ReCalcPosition( nScreenWidth, nScreenHeight )

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CTBFlashName

def GetDepth(self, byDepth) -> "RwChar":
    match byDepth:
        case BUDOKAI_MATCH_DEPTH_2:
            return "TB_Final.swf"
        case BUDOKAI_MATCH_DEPTH_4:
            return "TB_SemiFinal.swf"
        case BUDOKAI_MATCH_DEPTH_8:
            return "TB_8.swf"
        case BUDOKAI_MATCH_DEPTH_16:
            return "TB_16.swf"
        case BUDOKAI_MATCH_DEPTH_32:
            return "TB_32.swf"

    return "TB_Final.swf"

def GetNormalRound(self, byRound) -> "RwChar":
    buf = [None] * 256  # was RwChar[256]
    sprintf_s( buf, 256, "TB_Normal_Round%u.swf", byRound )

    return buf

def GetSpecialRound(self, byRound) -> "RwChar":
    buf = [None] * 256  # was RwChar[256]
    sprintf_s( buf, 256, "TB_Special_Round%u.swf", byRound )

    return buf

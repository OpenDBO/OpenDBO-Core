# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ChatBalloonManager.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/ChatBalloonManager.cpp` (2529 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from ChatBalloonManager import *  # noqa: F403 (it is fine)

# Core
from NtlDebug import *  # noqa: F403 (it is fine)

# Shared
from TextAllTable import *  # noqa: F403 (it is fine)
from QuestTextDataTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from PCTable import *  # noqa: F403 (it is fine)
from NpcSpeechTable import *  # noqa: F403 (it is fine)
from NtlTeleport import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLLogicDef import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSob import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSobTriggerObjectProxy import *  # noqa: F403 (it is fine)
from NtlSobDynamicObjectProxy import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobPlayerAttr import *  # noqa: F403 (it is fine)
from NtlSobNpc import *  # noqa: F403 (it is fine)
from NtlSobTriggerObject import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)

# Gui
from GuiUtil import *  # noqa: F403 (it is fine)

# DboClient
from DboEvent import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from GuiFunctor import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)

from AlarmManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)

#test
from NtlMath import *  # noqa: F403 (it is fine)

# Define
BALLOON_COMMON_FADETIME = 0.5
BALLOON_COMMON_FADEIN_VALUE = 255
BALLOON_COMMON_FADEOUT_VALUE = 0
BALLOON_COMMON_OFFSET_X = 0
BALLOON_COMMON_OFFSET_Y = -20
BALLOON_COMMON_CORNERSIZE = 12

BALLOON_CHAT_RANGE = 60.0

BALLOON_NPC_RANGE = 30.0
BALLOON_NPC_WIDTH = 223
BALLOON_NPC_HEIGHT = 94
BALLOON_NPC_OFFSET_X = 22
BALLOON_NPC_OFFSET_Y = (BALLOON_COMMON_OFFSET_Y-BALLOON_NPC_HEIGHT)
BALLOON_NPC_TEXT_X = 8
BALLOON_NPC_TEXT_Y = 5
BALLOON_NPC_TEXT_WIDHT = 208
BALLOON_NPC_TEXT_HEIGHT = 71
##define BALLOON_QUEST_WIDTH				229
##define BALLOON_QUEST_HEIGHT			108
##define BALLOON_QUEST_TEXT_X			20
##define BALLOON_QUEST_TEXT_Y			29
##define BALLOON_QUEST_TEXT_WIDHT		228
##define BALLOON_QUEST_TEXT_HEIGHT		55
BALLOON_QUEST_OFFSET_X = 50
BALLOON_QUEST_MARK_OFFSET = -20
BALLOON_QUEST_CORNERSIZE = 18
BALLOON_QUEST_IMAGESIZE = 48

BALLOON_PRIVATESHOP_RANGE = 30.0
BALLOON_PRIVATESHOP_WIDTH = 226
BALLOON_PRIVATESHOP_HEIGHT = 24
BALLOON_PRIVATESHOP_OFFSET_X = (-BALLOON_PRIVATESHOP_WIDTH/2)
BALLOON_PRIVATESHOP_OFFSET_Y = (BALLOON_COMMON_OFFSET_Y-BALLOON_PRIVATESHOP_HEIGHT)
BALLOON_PRIVATESHOP_TEXT_X = 23
BALLOON_PRIVATESHOP_TEXT_Y = 5
BALLOON_PRIVATESHOP_TEXT_WIDHT = 194
BALLOON_PRIVATESHOP_TEXT_HEIGHT = 14

BALLOON_BATTLEGAUGE_RANGE = 60.0
BALLOON_BATTLEGAUGE_WIDTH = 106
BALLOON_BATTLEGAUGE_HEIGHT = 9
BALLOON_BATTLEGAUGE_OFFSET_X = (-BALLOON_BATTLEGAUGE_WIDTH/2)
BALLOON_BATTLEGAUGE_OFFSET_Y = (BALLOON_COMMON_OFFSET_Y-BALLOON_BATTLEGAUGE_HEIGHT)
BALLOON_BATTLEGAUGE_TEXT_X = -11
BALLOON_BATTLEGAUGE_TEXT_Y = -20
BALLOON_BATTLEGAUGE_TEXT_WIDHT = 128
BALLOON_BATTLEGAUGE_TEXT_HEIGHT = 20
BALLOON_BATTLEGAUGE_FONT_HEIGHT = 120

BALLOON_DICE_OFFSET_X = 15
BALLOON_DICE_OFFSET_Y = -70

BALLOON_SUB_PRIVATESHOP_HEIGHT = 25
BALLOON_SUB_BATTLEGAUGE_HEIGHT = 15

BALLOON_CHAR_NAME_COLOR = RGB( 255, 255, 185 )
BALLOON_CHAR_NAME_QUEST_COLOR = RGB( 220, 220, 220 )

BALLOON_NAMEBAR_WIDTH = 180
BALLOON_NAMEBAR_HEIGHT = 20
BALLOON_NAMEBAR_YOFFSET = -5

# BaseBalloon
def Show3DName(self, bShow) -> "VOID":
    if m_pOwnerSobObject.GetClassID() == SLCLASS_TRIGGER_OBJECT:
        pProxy = CNtlSobTriggerObjectProxy( m_pOwnerSobObject.GetSobProxy() )
        if pProxy:
            pProxy.EnableNameVisible( bShow )
    elif m_pOwnerSobObject.GetClassID() == SLCLASS_DYNAMIC_OBJECT:
        pProxy = CNtlSobDynamicObjectProxy( m_pOwnerSobObject.GetSobProxy() )
        if pProxy:
            pProxy.EnableNameVisible( bShow )
    else:
        pProxy = CNtlSobCharProxy( m_pOwnerSobObject.GetSobProxy() )
        if pProxy:
            pProxy.EnablePlayerNameVisible( bShow )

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

# ChatBalloon
# 1. 20초간 표시. ( 양 끝단 1초간 Blending ) - ok
# 2. PC 반경 60m  - ok
# 3. PC 머리위 표시. - ok
# 4. 공격 받으면 사라짐.
# 5. 파티대화만 표시 옵션

def __init__(self, pOwnerObject, posOffsetDelta, pMessage, eType, bPartyMsg=False */):
    super().__init__()  # was a C++ initializer list: CBalloonGui( pOwnerObject, BALLOON_CHAT_DISPTIME, posOffsetDelta, eType ), m_bIsPartyMessage( bPartyMsg )
    byRed = 0, byGreen = 0, byBlue = 0
    if bPartyMsg:
        byRed = 105
        byGreen = 214
        byBlue = 240
    else:
        pAttr = CNtlSobPlayerAttr(pOwnerObject.GetSobAttr())
        match pAttr.GetPcTbl().byRace:
            case RACE_HUMAN:
                byRed = 200
                byGreen = 220
                byBlue = 255
                break
            case RACE_NAMEK:
                byRed = 200
                byGreen = 255
                byBlue = 220
                break
            case RACE_MAJIN:
                byRed = 255
                byGreen = 200
                byBlue = 220
                break

    pSurfaceManager = GetNtlGuiManager().GetSurfaceManager()

    m_pGuiBalloon = NTL_NEW gui.CBalloon( CRectangle( 0, 0, 200, 80 ), None, pSurfaceManager, False )

    rect: "CRectangle" = None
    rect.SetRectWH( BALLOON_COMMON_CORNERSIZE, BALLOON_NAMEBAR_YOFFSET, BALLOON_NAMEBAR_WIDTH, BALLOON_NAMEBAR_HEIGHT )
    m_pName = NTL_NEW gui.CStaticBox( rect, m_pGuiBalloon, pSurfaceManager, 0, True )
    m_pName.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR )
    m_pName.SetTextColor( RGB( byRed, byGreen, byBlue ) )
    m_pName.SetEffectMode( TE_OUTLINE )
    m_pName.SetEffectValue( 0 )
    m_pName.SetText( Logic_GetName( pOwnerObject ) )

    # Balloon 속성 세팅
    m_pGuiBalloon.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR )
    m_pGuiBalloon.SetTextColor( RGB( 10, 10, 10 ) )
    m_pGuiBalloon.SetMargin( 5, 0 )
    m_pGuiBalloon.SetMinSize( m_pName.GetWidth() + 20, 20 )
    m_pGuiBalloon.Enable( False )

    m_pGuiBalloon.AddSurfaces( pSurfaceManager.GetSurface( "Balloon.srf", "ChatCenter"), pSurfaceManager.GetSurface( "Balloon.srf", "ChatLTC"), pSurfaceManager.GetSurface( "Balloon.srf", "ChatRTC"), pSurfaceManager.GetSurface( "Balloon.srf", "ChatLBC"), pSurfaceManager.GetSurface( "Balloon.srf", "ChatRBC"), pSurfaceManager.GetSurface( "Balloon.srf", "ChatLL"), pSurfaceManager.GetSurface( "Balloon.srf", "ChatTL"), pSurfaceManager.GetSurface( "Balloon.srf", "ChatRL"), pSurfaceManager.GetSurface( "Balloon.srf", "ChatBL"), pSurfaceManager.GetSurface( "Balloon.srf", "ChatTail") )

    m_pGuiBalloon.SetBalloonColor( byRed, byGreen, byBlue )
    m_pGuiBalloon.SetText( pMessage )

    m_posOffset.SetPos( BALLOON_COMMON_OFFSET_X, BALLOON_COMMON_OFFSET_Y )

def __del__(self, arg1):
    NTL_DELETE( m_pGuiBalloon )

def SetMessage(self, pMessage) -> "VOID":
    m_pGuiBalloon.SetText( pMessage )
    SetState( FADE_IN )

def FadeoutMessage(self, arg1) -> "VOID":
    SetState( FADE_OUT )

def Update(self, fElapseTime) -> "RwInt32":
    m_fCurrentTime += fElapseTime

    # Fade 효과
    FadeEffect()

    if m_eState == HIDE:
        return CBalloonManager.UR_DELETE

    if GetGuiFuntor().GetDistanceFromAvatar( m_pOwnerSobObject.GetPosition() ) > BALLOON_CHAT_RANGE:
        return CBalloonManager.UR_NOTSHOW

    # 위치 변경
    if not PositionUpdate():
        return CBalloonManager.UR_NOTSHOW

    return CBalloonManager.UR_SHOW

def Paint(self, arg1) -> "VOID":
    m_pGuiBalloon.Paint()

def PositionUpdate(self, arg1) -> "RwBool":
    posRes: "CPos" = None
    posOffset = m_posOffset + m_posOffsetDelta

    pProxy = m_pOwnerSobObject.GetSobProxy()

    if pProxy:
        if GetGuiFuntor().Calc3DPosTo2D( m_pOwnerSobObject.GetPosition(), pProxy.GetPLEntityHeight(), posOffset, posRes ):
            m_pGuiBalloon.SetOriginNow( posRes.x, posRes.y, False )
            return True

    return False

def FadeEffect(self, arg1) -> "VOID":
    if m_eState == SHOW:
        if m_fCurrentTime > m_fLifeTime:
            SetState( FADE_OUT )
    elif m_eState == FADE_IN:
        if m_fCurrentTime < BALLOON_COMMON_FADETIME:
            # Fade In Time
            fFactor = m_fCurrentTime / BALLOON_COMMON_FADETIME
            fResult = ( 1 - fFactor ) * BALLOON_COMMON_FADEOUT_VALUE + fFactor * BALLOON_COMMON_FADEIN_VALUE

            m_pGuiBalloon.SetAlpha( fResult )
        else:
            m_pGuiBalloon.SetAlpha( BALLOON_COMMON_FADEIN_VALUE )
            SetState( SHOW )
    elif m_eState == FADE_OUT:
        if m_fCurrentTime < BALLOON_COMMON_FADETIME:
            # Fade Out Time
            fFactor = m_fCurrentTime / BALLOON_COMMON_FADETIME
            fResult = ( 1 - fFactor ) * BALLOON_COMMON_FADEIN_VALUE + fFactor * BALLOON_COMMON_FADEOUT_VALUE

            m_pGuiBalloon.SetAlpha( fResult )
        else:
            m_pGuiBalloon.SetAlpha( BALLOON_COMMON_FADEOUT_VALUE )
            SetState( HIDE )

# NPCBalloon
# 1. PC radius 30m
# 2. NPC or Monster overhead display.
# 3. Clicked on an NPC or created by the server.
# 4. Image changed according to emotion (not used)


def __init__(self, pOwnerObject, posOffsetDelta, pMessage, fLifeTime, eType, byBalloonType, bTimeProc):
    super().__init__()  # was a C++ initializer list: CBalloonGui( pOwnerObject, fLifeTime, posOffsetDelta, eType ), m_bTimeProc( bTimeProc ), m_byBalloonType( byBalloonType ), m_wstrString( pMessage )
    GetBalloonManager().GetTestText().SetText( pMessage )
    nLineCount = GetBalloonManager().GetTestText().GetLineCount() + 1
    nWidth = GetBalloonManager().GetTestText().GetFitWidthToString()

    strMessage = GetBalloonManager().GetTestText().GetText()
    gui.RemoveCStyleLineFeed( strMessage )
    gui.ChangeLineFeedToCStyle( strMessage )

    # Resource Name
    buf = [None] * 256  # was RwChar[256]

    if nWidth > 72 or nLineCount > 2:
        sprintf_s( buf, 256, "textBalloon_0%u_R.swf", byBalloonType )
        m_bStandardSize = True
    else:
        sprintf_s( buf, 256, "textBalloon_0%u_R_s.swf", byBalloonType )
        m_bStandardSize = False

    m_pFlash = NTL_NEW gui.CFlash( CRectangle(), None, GetNtlGuiManager().GetSurfaceManager(), buf, True, True )
    m_pFlash.SetFrameCallback( False )

    if m_bStandardSize:
        if nLineCount > 4:
            nLineCount = 4
    else:
        if nLineCount > 2:
            nLineCount = 2

    sprintf_s( buf, 256, "Text_Box0%d.text", nLineCount )
    m_pFlash.SetVariable( buf, strMessage.c_str() )
    m_pFlash.PlayMovie( True )

    m_posOffset.SetPos( BALLOON_NPC_OFFSET_X, BALLOON_NPC_OFFSET_Y )

def __del__(self, arg1):
    NTL_DELETE( m_pFlash )

def SetMessage(self, pMessage, bTimeProc) -> "VOID":
    m_wstrString = pMessage

    GetBalloonManager().GetTestText().SetText( pMessage )
    nLineCount = GetBalloonManager().GetTestText().GetLineCount() + 1
    nWidth = GetBalloonManager().GetTestText().GetFitWidthToString()

    strMessage = GetBalloonManager().GetTestText().GetText()
    gui.RemoveCStyleLineFeed( strMessage )
    gui.ChangeLineFeedToCStyle( strMessage )

    # Resource Name
    buf = [None] * 256  # was RwChar[256]
    bNeedToReCreate = False

    if nWidth > 72 or nLineCount > 2:
        if m_bStandardSize:
            bNeedToReCreate = False
        else:
            bNeedToReCreate = True
            sprintf_s( buf, 256, "textBalloon_0%u_R.swf", m_byBalloonType )
            m_bStandardSize = True
    else:
        if m_bStandardSize:
            bNeedToReCreate = True
            sprintf_s( buf, 256, "textBalloon_0%u_R_s.swf", m_byBalloonType )
            m_bStandardSize = False
        else:
            bNeedToReCreate = False

    if bNeedToReCreate:
        NTL_DELETE( m_pFlash )
        m_pFlash = NTL_NEW gui.CFlash( CRectangle(), None, GetNtlGuiManager().GetSurfaceManager(), buf, True, True )
        m_pFlash.SetFrameCallback( False )
    else:
        m_pFlash.RestartMovie()

    if m_bStandardSize:
        if nLineCount > 4:
            nLineCount = 4
    else:
        if nLineCount > 2:
            nLineCount = 2

    sprintf_s( buf, 256, "Text_Box0%d.text", nLineCount )
    m_pFlash.SetVariable( buf, strMessage.c_str() )
    m_pFlash.PlayMovie( True )

    m_bTimeProc = bTimeProc
    SetState( FADE_IN )

def FadeoutMessage(self, arg1) -> "VOID":
    m_bTimeProc = True
    SetState( FADE_OUT )

def Update(self, fElapsedTime) -> "RwInt32":
    m_fCurrentTime += fElapsedTime

    FadeEffect()

    if m_eState == HIDE:
        return CBalloonManager.UR_DELETE

    if GetGuiFuntor().GetDistanceFromAvatar( m_pOwnerSobObject.GetPosition() ) > BALLOON_NPC_RANGE:
        return CBalloonManager.UR_NOTSHOW

    if not PositionUpdate():
        return CBalloonManager.UR_NOTSHOW

    m_pFlash.Update( fElapsedTime )

    return CBalloonManager.UR_SHOW

def Paint(self, arg1) -> "VOID":
    m_pFlash.Paint()

def PositionUpdate(self, arg1) -> "RwBool":
    posRes: "CPos" = None
    posOffset = m_posOffset + m_posOffsetDelta

    pProxy = m_pOwnerSobObject.GetSobProxy()

    if pProxy:
        if GetGuiFuntor().Calc3DPosTo2D( m_pOwnerSobObject.GetPosition(), pProxy.GetPLEntityHeight(), posOffset, posRes ):
            m_pFlash.SetPosition( posRes.x, posRes.y )
            return True
    return False

def FadeEffect(self, arg1) -> "VOID":
    if m_eState == SHOW:
        if m_fCurrentTime > m_fLifeTime and m_bTimeProc:
            SetState( FADE_OUT )
    elif m_eState == FADE_IN:
        if m_fCurrentTime < BALLOON_COMMON_FADETIME:
            # Fade In Time
            fFactor = m_fCurrentTime / BALLOON_COMMON_FADETIME
            fResult = ( 1 - fFactor ) * BALLOON_COMMON_FADEOUT_VALUE + fFactor * BALLOON_COMMON_FADEIN_VALUE

            m_pFlash.SetAlpha( fResult )
        else:
            m_pFlash.SetAlpha( BALLOON_COMMON_FADEIN_VALUE )
            SetState( SHOW )
    elif m_eState == FADE_OUT:
        if m_fCurrentTime < BALLOON_COMMON_FADETIME and m_bTimeProc:
            # Fade Out Time
            fFactor = m_fCurrentTime / BALLOON_COMMON_FADETIME
            fResult = ( 1 - fFactor ) * BALLOON_COMMON_FADEIN_VALUE + fFactor * BALLOON_COMMON_FADEOUT_VALUE

            m_pFlash.SetAlpha( fResult )
        else:
            m_pFlash.SetAlpha( BALLOON_COMMON_FADEOUT_VALUE )
            SetState( HIDE )

def GetText(self, arg1) -> "str":
    return m_wstrString

# PrivateShopBalloon
# 1. 표시여부는 명령에의해서만 처리
# 2. PC 반경 30m

def __init__(self, pOwnerObject, posOffsetDelta, bReady, pMessage):
    super().__init__()  # was a C++ initializer list: CBalloonGui( pOwnerObject, 0.0f, posOffsetDelta, TYPE_PRIVATESHOP )
    pSurfaceManager = GetNtlGuiManager().GetSurfaceManager()

    rect: "CRectangle" = None

    rect.SetRectWH( 0, 0, BALLOON_PRIVATESHOP_WIDTH, BALLOON_PRIVATESHOP_HEIGHT )
    m_pPanel = NTL_NEW gui.CPanel( rect, None, pSurfaceManager)
    m_pPanel.Enable( False )

    m_wbBackground.SetPosition(0, 0)

    rect.SetRectWH( BALLOON_PRIVATESHOP_TEXT_X, BALLOON_PRIVATESHOP_TEXT_Y, BALLOON_PRIVATESHOP_TEXT_WIDHT, BALLOON_PRIVATESHOP_TEXT_HEIGHT )
    m_pText = NTL_NEW gui.CStaticBox( rect, m_pPanel, pSurfaceManager, COMP_TEXT_CENTER, True )
    m_pText.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR )
    m_pText.Enable( False )

    m_slotMovePanel = m_pPanel.SigMove().Connect(self, CPrivateShopBalloonGui.OnMovePanel)
    m_slotPaintPanel = m_pPanel.SigPaint().Connect(self, CPrivateShopBalloonGui.OnPaintPanel)

    m_posOffset.SetPos( BALLOON_PRIVATESHOP_OFFSET_X, BALLOON_PRIVATESHOP_OFFSET_Y )

    m_pText.SetText( pMessage )
    SetTextBkColor( bReady )
    SetTextColor( bReady )
    SetBackground( bReady )

def __del__(self, arg1):
    NTL_DELETE( m_pText )
    NTL_DELETE( m_pPanel )

def SetMessage(self, pMessage, bReady) -> "VOID":
    m_pText.SetText( pMessage )
    SetTextBkColor( bReady )
    SetTextColor( bReady )
    SetBackground( bReady )
    SetState( FADE_IN )

def FadeoutMessage(self, arg1) -> "VOID":
    SetState( FADE_OUT )

def Update(self, fElapsedTime) -> "RwInt32":
    m_fCurrentTime += fElapsedTime

    FadeEffect()

    if m_eState == HIDE:
        return CBalloonManager.UR_DELETE

    if GetGuiFuntor().GetDistanceFromAvatar( m_pOwnerSobObject.GetPosition() ) > BALLOON_PRIVATESHOP_RANGE:
        return CBalloonManager.UR_NOTSHOW

    if not PositionUpdate():
        return CBalloonManager.UR_NOTSHOW

    return CBalloonManager.UR_SHOW

def Paint(self, arg1) -> "VOID":
    m_pPanel.Paint()

def PositionUpdate(self, arg1) -> "RwBool":
    posRes: "CPos" = None
    posOffset = m_posOffset + m_posOffsetDelta

    pProxy = m_pOwnerSobObject.GetSobProxy()

    if pProxy:
        if GetGuiFuntor().Calc3DPosTo2D( m_pOwnerSobObject.GetPosition(), pProxy.GetPLEntityHeight(), posOffset, posRes ):
            m_pPanel.SetPosition( posRes.x, posRes.y )
            return True
    return False

def FadeEffect(self, arg1) -> "VOID":
    if m_eState == FADE_IN:
        if m_fCurrentTime < BALLOON_COMMON_FADETIME:
            # Fade In Time
            fFactor = m_fCurrentTime / BALLOON_COMMON_FADETIME
            fResult = ( 1 - fFactor ) * BALLOON_COMMON_FADEOUT_VALUE + fFactor * BALLOON_COMMON_FADEIN_VALUE

            m_wbBackground.SetAlpha( fResult )
            m_pPanel.SetAlpha( fResult )
            m_pText.SetAlpha( fResult )
        else:
            m_wbBackground.SetAlpha( BALLOON_COMMON_FADEIN_VALUE )
            m_pPanel.SetAlpha( BALLOON_COMMON_FADEIN_VALUE )
            m_pText.SetAlpha( BALLOON_COMMON_FADEIN_VALUE )
            SetState( SHOW )
    elif m_eState == FADE_OUT:
        if m_fCurrentTime < BALLOON_COMMON_FADETIME:
            # Fade Out Time
            fFactor = m_fCurrentTime / BALLOON_COMMON_FADETIME
            fResult = ( 1 - fFactor ) * BALLOON_COMMON_FADEIN_VALUE + fFactor * BALLOON_COMMON_FADEOUT_VALUE

            m_wbBackground.SetAlpha( fResult )
            m_pPanel.SetAlpha( fResult )
            m_pText.SetAlpha( fResult )
        else:
            m_wbBackground.SetAlpha( BALLOON_COMMON_FADEOUT_VALUE )
            m_pPanel.SetAlpha( BALLOON_COMMON_FADEOUT_VALUE )
            m_pText.SetAlpha( BALLOON_COMMON_FADEOUT_VALUE )
            SetState( HIDE )

def GetSurface(self, bReady) -> "gui.CSurface":
    pSurfaceManager = GetNtlGuiManager().GetSurfaceManager()

    if bReady:
        return pSurfaceManager.GetSurface( "Balloon.srf", "srfPrivateShopReady" )
    else:
        return pSurfaceManager.GetSurface( "Balloon.srf", "srfPrivateShopWait" )

def SetTextBkColor(self, bReady) -> "VOID":
    if bReady:
        m_pText.SetBkColor( RGB( 16, 143, 145 ), False )
    else:
        m_pText.SetBkColor( RGB( 180, 40, 92 ), False )

def SetTextColor(self, bReady) -> "VOID":
    if bReady:
        m_pText.SetTextColor( RGB( 255, 255, 255 ), False )
    else:
        m_pText.SetTextColor( RGB( 255, 255, 255 ), False )

def SetBackground(self, bReady) -> "VOID":
    pSurfaceManager = GetNtlGuiManager().GetSurfaceManager()

    if bReady:
        m_wbBackground.SetSurface( 0, pSurfaceManager.GetSurface( "Balloon.srf", "srfPrivateShopReadyLeft" ) )
        m_wbBackground.SetSurface( 1, pSurfaceManager.GetSurface( "Balloon.srf", "srfPrivateShopReadyCenter" ) )
        m_wbBackground.SetSurface( 2, pSurfaceManager.GetSurface( "Balloon.srf", "srfPrivateShopReadyRight" ) )
    else:
        m_wbBackground.SetSurface( 0, pSurfaceManager.GetSurface( "Balloon.srf", "srfPrivateShopSaleLeft" ) )
        m_wbBackground.SetSurface( 1, pSurfaceManager.GetSurface( "Balloon.srf", "srfPrivateShopSaleCenter" ) )
        m_wbBackground.SetSurface( 2, pSurfaceManager.GetSurface( "Balloon.srf", "srfPrivateShopSaleRight" ) )
    ResizeBackground()

def OnMovePanel(self, param1, param2) -> None:
    rect = m_pPanel.GetScreenRect()
    m_wbBackground.SetRectWH(rect.left, rect.top, rect.GetWidth(), rect.GetHeight())

def OnPaintPanel(self) -> None:
    m_wbBackground.Render()

def ResizeBackground(self) -> None:
    iWidth = m_pText.GetWidth() - BALLOON_PRIVATESHOP_TEXT_WIDHT
    iOffset = -(iWidth / 2) + BALLOON_PRIVATESHOP_OFFSET_X

    m_posOffset.x = iOffset

    m_pPanel.SetSize(BALLOON_PRIVATESHOP_WIDTH + iWidth, BALLOON_PRIVATESHOP_HEIGHT)

    rect = m_pPanel.GetScreenRect()
    m_wbBackground.SetRectWH(rect.left, rect.top, rect.GetWidth(), rect.GetHeight())

# QuestBalloon
# 1. 닫기전까지 혹은 1분간 표시.
# 2. PC 반경 60m.
# 3. NPC 머리위 표시.

def __init__(self, pOwnerObject, posOffsetDelta, wstrHtmlData, uiID, bTimeProc):
    super().__init__()  # was a C++ initializer list: CBalloonGui( pOwnerObject, BALLOON_NPC_DISPTIME, posOffsetDelta, TYPE_QUEST ), m_uiID( uiID ), m_bTimeProc( bTimeProc )
    pSurfaceManager = GetNtlGuiManager().GetSurfaceManager()

    m_pBalloon = NTL_NEW gui.CBalloon( CRectangle( 0, 0, 229, 80 ), None, pSurfaceManager, False )

    rect: "CRectangle" = None
    rect.SetRectWH( BALLOON_QUEST_IMAGESIZE + BALLOON_QUEST_MARK_OFFSET, BALLOON_NAMEBAR_YOFFSET, BALLOON_NAMEBAR_WIDTH, BALLOON_NAMEBAR_HEIGHT )
    m_pName = NTL_NEW gui.CStaticBox( rect, m_pBalloon, pSurfaceManager, 0, True )
    m_pName.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR )
    m_pName.SetTextColor( BALLOON_CHAR_NAME_QUEST_COLOR )
    m_pName.SetEffectMode( TE_OUTLINE )
    m_pName.SetEffectValue( 0 )
    m_pName.SetText( Logic_GetName( pOwnerObject ) )

    rect.SetRectWH( BALLOON_QUEST_MARK_OFFSET, BALLOON_QUEST_MARK_OFFSET, BALLOON_QUEST_IMAGESIZE, BALLOON_QUEST_IMAGESIZE )
    m_pMark = NTL_NEW gui.CPanel( rect, m_pBalloon, pSurfaceManager, pSurfaceManager.GetSurface( "Balloon.srf", "QuestImage" ) )

    # Balloon 속성 세팅
    m_pBalloon.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR )
    m_pBalloon.SetTextColor( RGB( 10, 10, 10 ) )
    m_pBalloon.SetMargin( 5, 0 )
    m_pBalloon.SetMinSize( m_pName.GetWidth() + 20, 20 )
    m_pBalloon.Enable( False )

    m_pBalloon.AddSurfaces( pSurfaceManager.GetSurface( "Balloon.srf", "QuestCenter" ), pSurfaceManager.GetSurface( "Balloon.srf", "QuestLTC" ), pSurfaceManager.GetSurface( "Balloon.srf", "QuestRTC" ), pSurfaceManager.GetSurface( "Balloon.srf", "QuestLBC" ), pSurfaceManager.GetSurface( "Balloon.srf", "QuestRBC" ), pSurfaceManager.GetSurface( "Balloon.srf", "QuestLL" ), pSurfaceManager.GetSurface( "Balloon.srf", "QuestTL" ), pSurfaceManager.GetSurface( "Balloon.srf", "QuestRL" ), pSurfaceManager.GetSurface( "Balloon.srf", "QuestBL" ), pSurfaceManager.GetSurface( "Balloon.srf", "QuestTail" ) )

    m_pBalloon.SetText( gui.GetHtmlFromMemoryString( wstrHtmlData.c_str(), wstrHtmlData.size() ).c_str() )
    m_posOffset.SetPos( BALLOON_QUEST_OFFSET_X, BALLOON_COMMON_OFFSET_Y )

    #gui::CSurfaceManager* pSurfaceManager = GetNtlGuiManager()->GetSurfaceManager();

    #CRectangle rect;
    #
    #rect.SetRectWH( 0, 0, BALLOON_QUEST_WIDTH, BALLOON_QUEST_HEIGHT );
    #m_pPanel = NTL_NEW gui::CPanel( rect, NULL, pSurfaceManager, pSurfaceManager->GetSurface( "Balloon.srf", "srfQuestProgressBalloon" ) );
    #
    #rect.SetRectWH( BALLOON_QUEST_TEXT_X, BALLOON_QUEST_TEXT_Y, BALLOON_QUEST_TEXT_WIDHT, BALLOON_QUEST_TEXT_HEIGHT );
    #m_pText = NTL_NEW gui::CStaticBox( rect, m_pPanel, pSurfaceManager, COMP_TEXT_LEFT );
    #m_pText->CreateFontStd( DEFAULT_FONT, DBOGUI_QUESTBALLOON_FONTHEIGHT, DEFAULT_FONT_ATTR );
    #m_pText->SetTextColor( RGB( 10, 10, 10 ) );
    #m_pText->SetText( gui::GetHtmlFromMemoryString( wstrHtmlData.c_str(), wstrHtmlData.size() ).c_str() );
    #m_pText->Enable( false );

    #m_posOffset.SetPos( BALLOON_NPC_OFFSET_X, BALLOON_NPC_OFFSET_Y );

def __del__(self, arg1):
    NTL_DELETE( m_pBalloon )

def SetMessage(self, wstrHtmlData, bTimeProc, uiID) -> "VOID":
    m_uiID = uiID
    m_bTimeProc = bTimeProc
    m_pBalloon.SetText( gui.GetHtmlFromMemoryString( wstrHtmlData.c_str(), wstrHtmlData.size() ).c_str() )
    SetState( FADE_IN )

def FadeoutMessage(self, arg1) -> "VOID":
    m_bTimeProc = True
    SetState( FADE_OUT )

def Update(self, fElapsedTime) -> "RwInt32":
    m_fCurrentTime += fElapsedTime

    FadeEffect()

    if m_eState == HIDE:
        return CBalloonManager.UR_DELETE

    if GetGuiFuntor().GetDistanceFromAvatar( m_pOwnerSobObject.GetPosition() ) > BALLOON_NPC_RANGE:
        return CBalloonManager.UR_NOTSHOW

    if not PositionUpdate():
        return CBalloonManager.UR_NOTSHOW

    return CBalloonManager.UR_SHOW

def Paint(self, arg1) -> "VOID":
    m_pBalloon.Paint()

def PositionUpdate(self, arg1) -> "RwBool":
    posRes: "CPos" = None
    posOffset = m_posOffset + m_posOffsetDelta

    pProxy = m_pOwnerSobObject.GetSobProxy()

    if pProxy:
        if GetGuiFuntor().Calc3DPosTo2D( m_pOwnerSobObject.GetPosition(), pProxy.GetPLEntityHeight(), posOffset, posRes ):
            m_pBalloon.SetOriginNow( posRes.x, posRes.y )
            return True
    return False

def FadeEffect(self, arg1) -> "VOID":
    if m_eState == SHOW:
        if m_fCurrentTime > m_fLifeTime and m_bTimeProc:
            SetState( FADE_OUT )
    elif m_eState == FADE_IN:
        if m_fCurrentTime < BALLOON_COMMON_FADETIME:
            # Fade In Time
            fFactor = m_fCurrentTime / BALLOON_COMMON_FADETIME
            fResult = ( 1 - fFactor ) * BALLOON_COMMON_FADEOUT_VALUE + fFactor * BALLOON_COMMON_FADEIN_VALUE

            m_pBalloon.SetAlpha( fResult )
        else:
            m_pBalloon.SetAlpha( BALLOON_COMMON_FADEIN_VALUE )
            SetState( SHOW )
    elif m_eState == FADE_OUT:
        if m_fCurrentTime < BALLOON_COMMON_FADETIME:
            # Fade Out Time
            fFactor = m_fCurrentTime / BALLOON_COMMON_FADETIME
            fResult = ( 1 - fFactor ) * BALLOON_COMMON_FADEIN_VALUE + fFactor * BALLOON_COMMON_FADEOUT_VALUE

            m_pBalloon.SetAlpha( fResult )
        else:
            m_pBalloon.SetAlpha( BALLOON_COMMON_FADEOUT_VALUE )
            SetState( HIDE )

# NPCMarkBalloon
# 1. 이벤트에의해 표시, 삭제.
# 2. PC 반경 10m.
# 3. NPC 머리위 표시.

def __init__(self, pOwnerObject, posOffsetDelta, wstrHtmlData):
    super().__init__()  # was a C++ initializer list: CBalloonGui( pOwnerObject, 0.0f, posOffsetDelta, TYPE_NPC_MARK )
    pSurfaceManager = GetNtlGuiManager().GetSurfaceManager()

    m_pBalloon = NTL_NEW gui.CBalloon( CRectangle( 0, 0, 229, 80 ), None, pSurfaceManager, False )

    rect: "CRectangle" = None
    rect.SetRectWH( BALLOON_QUEST_IMAGESIZE + BALLOON_QUEST_MARK_OFFSET, BALLOON_NAMEBAR_YOFFSET, BALLOON_NAMEBAR_WIDTH, BALLOON_NAMEBAR_HEIGHT )
    m_pName = NTL_NEW gui.CStaticBox( rect, m_pBalloon, pSurfaceManager, 0, True )
    m_pName.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR )
    m_pName.SetTextColor( BALLOON_CHAR_NAME_COLOR )
    m_pName.SetEffectMode( TE_OUTLINE )
    m_pName.SetEffectValue( 0 )
    m_pName.SetText( Logic_GetName( pOwnerObject ) )

    rect.SetRectWH( BALLOON_QUEST_MARK_OFFSET, BALLOON_QUEST_MARK_OFFSET, BALLOON_QUEST_IMAGESIZE, BALLOON_QUEST_IMAGESIZE )
    m_pMark = NTL_NEW gui.CPanel( rect, m_pBalloon, pSurfaceManager, pSurfaceManager.GetSurface( "Balloon.srf", "NPCMarkImage" ) )

    # Balloon 속성 세팅
    m_pBalloon.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR )
    m_pBalloon.SetTextColor( RGB( 10, 10, 10 ) )
    m_pBalloon.SetMargin( 5, 0 )
    m_pBalloon.SetMinSize( m_pName.GetWidth() + 20, 20 )
    m_pBalloon.Enable( False )

    m_pBalloon.AddSurfaces( pSurfaceManager.GetSurface( "Balloon.srf", "NPCMarkCenter" ), pSurfaceManager.GetSurface( "Balloon.srf", "NPCMarkLTC" ), pSurfaceManager.GetSurface( "Balloon.srf", "NPCMarkRTC" ), pSurfaceManager.GetSurface( "Balloon.srf", "NPCMarkLBC" ), pSurfaceManager.GetSurface( "Balloon.srf", "NPCMarkRBC" ), pSurfaceManager.GetSurface( "Balloon.srf", "NPCMarkLL" ), pSurfaceManager.GetSurface( "Balloon.srf", "NPCMarkTL" ), pSurfaceManager.GetSurface( "Balloon.srf", "NPCMarkRL" ), pSurfaceManager.GetSurface( "Balloon.srf", "NPCMarkBL" ), pSurfaceManager.GetSurface( "Balloon.srf", "NPCMarkTail" ) )

    m_pBalloon.SetText( gui.GetHtmlFromMemoryString( wstrHtmlData.c_str(), wstrHtmlData.size() ).c_str() )
    m_posOffset.SetPos( BALLOON_QUEST_OFFSET_X, BALLOON_COMMON_OFFSET_Y )

    #gui::CSurfaceManager* pSurfaceManager = GetNtlGuiManager()->GetSurfaceManager();
    #
    #CRectangle rect;

    #rect.SetRectWH( 0, 0, BALLOON_QUEST_WIDTH, BALLOON_QUEST_HEIGHT );
    #m_pPanel = NTL_NEW gui::CPanel( rect, NULL, pSurfaceManager, pSurfaceManager->GetSurface( "Balloon.srf", "srfQuestProposalBalloon" ) );
    #m_pPanel->Enable( false );

    #rect.SetRectWH( BALLOON_QUEST_TEXT_X, BALLOON_QUEST_TEXT_Y, BALLOON_QUEST_TEXT_WIDHT, BALLOON_QUEST_TEXT_HEIGHT );
    #m_pText = NTL_NEW gui::CStaticBox( rect, m_pPanel, pSurfaceManager, COMP_TEXT_LEFT );
    #m_pText->CreateFontStd( DEFAULT_FONT, DBOGUI_QUESTBALLOON_FONTHEIGHT, DEFAULT_FONT_ATTR );
    #m_pText->SetTextColor( RGB( 10, 10, 10 ) );
    #m_pText->SetText( gui::GetHtmlFromMemoryString( wstrHtmlData.c_str(), wstrHtmlData.size() ).c_str() );
    #m_pText->Enable( false );

    #m_posOffset.SetPos( BALLOON_NPC_OFFSET_X, BALLOON_NPC_OFFSET_Y );

def __del__(self, arg1):
    NTL_DELETE( m_pBalloon )

def SetMessage(self, wstrHtmlData) -> "VOID":
    m_pBalloon.SetText( gui.GetHtmlFromMemoryString( wstrHtmlData.c_str(), wstrHtmlData.size() ).c_str() )
    SetState( FADE_IN )

def FadeoutMessage(self, arg1) -> "VOID":
    SetState( FADE_OUT )

def Update(self, fElapsedTime) -> "RwInt32":
    m_fCurrentTime += fElapsedTime

    FadeEffect()

    if m_eState == HIDE:
        return CBalloonManager.UR_DELETE

    if GetGuiFuntor().GetDistanceFromAvatar( m_pOwnerSobObject.GetPosition() ) > BALLOON_NPC_RANGE:
        return CBalloonManager.UR_NOTSHOW

    if not PositionUpdate():
        return CBalloonManager.UR_NOTSHOW

    return CBalloonManager.UR_SHOW

def Paint(self, arg1) -> "VOID":
    m_pBalloon.Paint()

def PositionUpdate(self, arg1) -> "RwBool":
    posRes: "CPos" = None
    posOffset = m_posOffset + m_posOffsetDelta

    pProxy = m_pOwnerSobObject.GetSobProxy()

    if pProxy:
        if GetGuiFuntor().Calc3DPosTo2D( m_pOwnerSobObject.GetPosition(), pProxy.GetPLEntityHeight(), posOffset, posRes ):
            m_pBalloon.SetOriginNow( posRes.x, posRes.y )
            return True
    return False

def FadeEffect(self, arg1) -> "VOID":
    if m_eState == FADE_IN:
        if m_fCurrentTime < BALLOON_COMMON_FADETIME:
            # Fade In Time
            fFactor = m_fCurrentTime / BALLOON_COMMON_FADETIME
            fResult = ( 1 - fFactor ) * BALLOON_COMMON_FADEOUT_VALUE + fFactor * BALLOON_COMMON_FADEIN_VALUE

            m_pBalloon.SetAlpha( fResult )
        else:
            m_pBalloon.SetAlpha( BALLOON_COMMON_FADEIN_VALUE )
            SetState( SHOW )
    elif m_eState == FADE_OUT:
        if m_fCurrentTime < BALLOON_COMMON_FADETIME:
            # Fade Out Time
            fFactor = m_fCurrentTime / BALLOON_COMMON_FADETIME
            fResult = ( 1 - fFactor ) * BALLOON_COMMON_FADEIN_VALUE + fFactor * BALLOON_COMMON_FADEOUT_VALUE

            m_pBalloon.SetAlpha( fResult )
        else:
            m_pBalloon.SetAlpha( BALLOON_COMMON_FADEOUT_VALUE )
            SetState( HIDE )


# CDiceBalloonGui
# 1. 이벤트에의해 표시, 삭제.
# 2. PC 반경 10m.
# 3. PC 머리위 표시.

def __init__(self, pOwnerObject, posOffsetDelta, uiNumber):
    super().__init__()  # was a C++ initializer list: CBalloonGui( pOwnerObject, BALLOON_CHAT_DISPTIME, posOffsetDelta, TYPE_DICE )
    pSurfaceManager = GetNtlGuiManager().GetSurfaceManager()

    rect: "CRectangle" = None

    srfPanelSurface = pSurfaceManager.GetSurface( "Balloon.srf", "srfDiceBalloon" )
    rect.SetRect( srfPanelSurface.m_SnapShot.rtRect.left, srfPanelSurface.m_SnapShot.rtRect.top, srfPanelSurface.m_SnapShot.rtRect.right, srfPanelSurface.m_SnapShot.rtRect.bottom)
    m_pPanel = NTL_NEW gui.CPanel( rect, None, pSurfaceManager, srfPanelSurface )
    m_pPanel.Enable( False )

    m_NumberGui.Create(ND_CENTER)
    m_NumberGui.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfDice_0" ))
    m_NumberGui.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfDice_1" ))
    m_NumberGui.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfDice_2" ))
    m_NumberGui.SetSurface(3, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfDice_3" ))
    m_NumberGui.SetSurface(4, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfDice_4" ))
    m_NumberGui.SetSurface(5, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfDice_5" ))
    m_NumberGui.SetSurface(6, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfDice_6" ))
    m_NumberGui.SetSurface(7, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfDice_7" ))
    m_NumberGui.SetSurface(8, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfDice_8" ))
    m_NumberGui.SetSurface(9, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfDice_9" ))
    m_NumberGui.SetNumber(uiNumber)

    m_posOffset.SetPos( BALLOON_DICE_OFFSET_X, BALLOON_DICE_OFFSET_Y )

def __del__(self, arg1):
    NTL_DELETE( m_pPanel )

def SetMessage(self, uiNumber) -> "VOID":
    m_NumberGui.SetNumber(uiNumber)
    SetState( FADE_IN )

def FadeoutMessage(self, arg1) -> "VOID":
    SetState( FADE_OUT )

def Update(self, fElapsedTime) -> "RwInt32":
    m_fCurrentTime += fElapsedTime

    FadeEffect()

    if m_eState == HIDE:
        return CBalloonManager.UR_DELETE

    if GetGuiFuntor().GetDistanceFromAvatar( m_pOwnerSobObject.GetPosition() ) > BALLOON_NPC_RANGE:
        return CBalloonManager.UR_NOTSHOW

    if not PositionUpdate():
        return CBalloonManager.UR_NOTSHOW

    return CBalloonManager.UR_SHOW

def Paint(self, arg1) -> "VOID":
    m_pPanel.Paint()
    m_NumberGui.Render()

def PositionUpdate(self, arg1) -> "RwBool":
    posRes: "CPos" = None
    posOffset = m_posOffset + m_posOffsetDelta

    pProxy = m_pOwnerSobObject.GetSobProxy()

    if pProxy:
        if GetGuiFuntor().Calc3DPosTo2D( m_pOwnerSobObject.GetPosition(), pProxy.GetPLEntityHeight(), posOffset, posRes ):
            m_pPanel.SetPosition( posRes.x, posRes.y )

            rtPanel = m_pPanel.GetScreenRect()
            m_NumberGui.SetPosition( rtPanel.left + 47, rtPanel.top + 25 )

            return True
    return False

def FadeEffect(self, arg1) -> "VOID":
    if m_eState == SHOW:
        if m_fCurrentTime > m_fLifeTime:
            SetState( FADE_OUT )
    elif m_eState == FADE_IN:
        if m_fCurrentTime < BALLOON_COMMON_FADETIME:
            # Fade In Time
            fFactor = m_fCurrentTime / BALLOON_COMMON_FADETIME
            fResult = ( 1 - fFactor ) * BALLOON_COMMON_FADEOUT_VALUE + fFactor * BALLOON_COMMON_FADEIN_VALUE

            m_pPanel.SetAlpha( fResult )
        else:
            m_pPanel.SetAlpha( BALLOON_COMMON_FADEIN_VALUE )
            SetState( SHOW )
    elif m_eState == FADE_OUT:
        if m_fCurrentTime < BALLOON_COMMON_FADETIME:
            # Fade Out Time
            fFactor = m_fCurrentTime / BALLOON_COMMON_FADETIME
            fResult = ( 1 - fFactor ) * BALLOON_COMMON_FADEIN_VALUE + fFactor * BALLOON_COMMON_FADEOUT_VALUE

            m_pPanel.SetAlpha( fResult )
        else:
            m_pPanel.SetAlpha( BALLOON_COMMON_FADEOUT_VALUE )
            SetState( HIDE )


# BattleGauge
# 1. 표시여부는 명령에의해서만 처리
# 2. PC 반경 30m

def __init__(self, pOwnerObject, posOffsetDelta, pName, uiMaxLp, uiLp, bMyTeam):
    super().__init__()  # was a C++ initializer list: CBalloonGui( pOwnerObject, 0.0f, posOffsetDelta, TYPE_BATTLEGAUGE )
    pSurfaceManager = GetNtlGuiManager().GetSurfaceManager()

    rect: "CRectangle" = None
    surface: "gui.CSurface" = None

    if bMyTeam:
        surface = pSurfaceManager.GetSurface( "GameCommon.srf", "srfRBGauge1Back" )
    else:
        surface = pSurfaceManager.GetSurface( "GameCommon.srf", "srfRBGauge2Back" )

    rect.SetRectWH( 0, 0, BALLOON_BATTLEGAUGE_WIDTH, BALLOON_BATTLEGAUGE_HEIGHT )
    m_pBack = NTL_NEW gui.CPanel( rect, None, pSurfaceManager, surface )
    m_pBack.Enable( False )

    if bMyTeam:
        surface = pSurfaceManager.GetSurface( "GameCommon.srf", "srfRBGauge1" )
    else:
        surface = pSurfaceManager.GetSurface( "GameCommon.srf", "srfRBGauge2" )

    m_pLPGauge = NTL_NEW gui.CProgressBar( rect, m_pBack, pSurfaceManager, surface )
    m_pLPGauge.Enable( False )
    m_pLPGauge.SetRange( 0, uiMaxLp )
    m_pLPGauge.SetPos( uiLp )

    namecolor = RGB( 255, 255, 255 )

    if pOwnerObject.GetClassID() == SLCLASS_AVATAR:
        namecolor = NTL_PLAYER_NAME_COLOR
    elif pOwnerObject.GetClassID() == SLCLASS_PLAYER:
        pRankBattle = GetNtlSLGlobal().GetSobAvatar().GetRankBattle()
        if pRankBattle.GetMyTeamMap().find( pOwnerObject.GetSerialID() ) != pRankBattle.GetMyTeamMap().end():
            namecolor = NTL_PARTY_NAME_COLOR
        else:
            namecolor = NTL_MONSTER_NAME_COLOR
    elif pOwnerObject.GetClassID() == SLCLASS_MONSTER:
        namecolor = NTL_MONSTER_NAME_COLOR

    rect.SetRectWH( BALLOON_BATTLEGAUGE_TEXT_X, BALLOON_BATTLEGAUGE_TEXT_Y, BALLOON_BATTLEGAUGE_TEXT_WIDHT, BALLOON_BATTLEGAUGE_TEXT_HEIGHT )
    m_pName = NTL_NEW gui.CStaticBox( rect, m_pBack, pSurfaceManager, COMP_TEXT_CENTER )
    m_pName.CreateFontStd( DEFAULT_FONT, BALLOON_BATTLEGAUGE_FONT_HEIGHT, DEFAULT_FONT_ATTR )
    m_pName.SetTextColor( namecolor )
    m_pName.SetEffectMode( TE_SHADOW )
    m_pName.SetEffectValue( DEFAULT_SHADOW_EFFECT_VALUE )
    m_pName.SetText( pName )
    m_pName.Enable( False )

    m_posOffset.SetPos( BALLOON_BATTLEGAUGE_OFFSET_X, BALLOON_BATTLEGAUGE_OFFSET_Y )

def __del__(self, arg1):
    NTL_DELETE( m_pName )
    NTL_DELETE( m_pLPGauge )
    NTL_DELETE( m_pBack )

def SetData(self, uiMaxLp, uiLp) -> "VOID":
    m_pLPGauge.SetRange( 0, uiMaxLp )
    m_pLPGauge.SetPos( uiLp )

def FadeoutMessage(self, arg1) -> "VOID":
    SetState( FADE_OUT )

def Update(self, fElapsedTime) -> "RwInt32":
    m_fCurrentTime += fElapsedTime

    FadeEffect()

    if m_eState == HIDE:
        return CBalloonManager.UR_DELETE

    if GetGuiFuntor().GetDistanceFromAvatar( m_pOwnerSobObject.GetPosition() ) > BALLOON_BATTLEGAUGE_RANGE:
        return CBalloonManager.UR_NOTSHOW

    if not PositionUpdate():
        return CBalloonManager.UR_NOTSHOW

    return CBalloonManager.UR_SHOW

def Paint(self, arg1) -> "VOID":
    m_pBack.Paint()

def PositionUpdate(self, arg1) -> "RwBool":
    posRes: "CPos" = None
    posOffset = m_posOffset + m_posOffsetDelta

    pProxy = m_pOwnerSobObject.GetSobProxy()

    if pProxy:
        if GetGuiFuntor().Calc3DPosTo2D( m_pOwnerSobObject.GetPosition(), pProxy.GetPLEntityHeight(), posOffset, posRes ):
            m_pBack.SetPosition( posRes.x, posRes.y )
            return True
    return False

def FadeEffect(self, arg1) -> "VOID":
    if m_eState == FADE_IN:
        if m_fCurrentTime < BALLOON_COMMON_FADETIME:
            # Fade In Time
            fFactor = m_fCurrentTime / BALLOON_COMMON_FADETIME
            fResult = ( 1 - fFactor ) * BALLOON_COMMON_FADEOUT_VALUE + fFactor * BALLOON_COMMON_FADEIN_VALUE

            m_pBack.SetAlpha( fResult )
        else:
            m_pBack.SetAlpha( BALLOON_COMMON_FADEIN_VALUE )
            SetState( SHOW )
    elif m_eState == FADE_OUT:
        if m_fCurrentTime < BALLOON_COMMON_FADETIME:
            # Fade Out Time
            fFactor = m_fCurrentTime / BALLOON_COMMON_FADETIME
            fResult = ( 1 - fFactor ) * BALLOON_COMMON_FADEIN_VALUE + fFactor * BALLOON_COMMON_FADEOUT_VALUE

            m_pBack.SetAlpha( fResult )
        else:
            m_pBack.SetAlpha( BALLOON_COMMON_FADEOUT_VALUE )
            SetState( HIDE )

#//////////////////////////////////////////////////////////////////////////////
# Manager
CBalloonManager* CBalloonManager.m_pInstance = None
gui.CStaticBox* CBalloonManager.m_pTestText = None

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName ), m_bAvatarDie(false)
    m_uiVisibleBalloonType = CBalloonGui.ALL

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this

def CreateInstance(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CBalloonManager : CreateInstance" )

    if m_pInstance:
        NTL_RETURN( True )

    m_pInstance = NTL_NEW CBalloonManager( "BalloonManager" )
    NTL_ASSERT( m_pInstance, "CBalloonManager::CreateInstance : Instance Allocate Fail" )

    if not m_pInstance.Create( "", "gui\\Balloon.srf", "gui\\Balloon.frm" ):
        NTL_RETURN( False )
    CNtlPLGuiManager.GetInstance().AddGui( m_pInstance )

    m_pInstance.CreateComponents( GetNtlGuiManager().GetGuiManager() )
    m_pInstance.m_pThis = gui.CDialog( m_pInstance.GetComponent( "dlgMain" ) )
    m_pInstance.m_pThis.Show( True )
    m_pInstance.m_pThis.Enable( False )
    m_pInstance.m_pThis.SetPriority( dDIALOGPRIORITY_CHAT_BALLOON )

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
    m_pInstance.m_slotPaint = m_pInstance.m_pThis.SigPaint().Connect( m_pInstance, CBalloonManager.OnPaint )

    # Event 연결
    m_pInstance.LinkMsg( g_EventSobDelete, 0, 0x9000 )
    #m_pInstance->LinkMsg( g_EventCharObjDelete, 0, 0x9000 );	// 객체가 지워지기 전에 지운다.
    m_pInstance.LinkMsg( g_EventQuestMark, 0 )
    m_pInstance.LinkMsg( g_EventServerCharDialog, 0 )
    m_pInstance.LinkMsg( g_EventSobInfoUpdate, 0 )
    m_pInstance.LinkMsg( g_EventCharReady, 0 )
    m_pInstance.LinkMsg( g_EventTSPCDialog_Nfy, 0 )
    m_pInstance.LinkMsg( g_EventSobProxyGUIUpdate )
    m_pInstance.LinkMsg( g_EventDiceResultShow )
    m_pInstance.LinkMsg( g_EventSobShowNfy )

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
    m_pInstance.UnLinkMsg( g_EventSobDelete )
    #m_pInstance->UnLinkMsg( g_EventCharObjDelete );
    m_pInstance.UnLinkMsg( g_EventQuestMark )
    m_pInstance.UnLinkMsg( g_EventServerCharDialog )
    m_pInstance.UnLinkMsg( g_EventSobInfoUpdate )
    m_pInstance.UnLinkMsg( g_EventCharReady )
    m_pInstance.UnLinkMsg( g_EventTSPCDialog_Nfy )
    m_pInstance.UnLinkMsg( g_EventSobProxyGUIUpdate )
    m_pInstance.UnLinkMsg( g_EventDiceResultShow )
    m_pInstance.UnLinkMsg( g_EventSobShowNfy )

    m_pInstance.DestroyComponents()
    m_pInstance.Destroy()

    if m_pInstance:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pInstance )
        NTL_DELETE(m_pInstance)
        m_pInstance = None

def GetInstance(self, arg1) -> "CBalloonManager":
    return m_pInstance

def GetTestText(self, arg1) -> "gui.CStaticBox":
    return m_pTestText

def Update(self, fElapsed) -> "VOID":
    m_nDisplayCount = 0

    if m_mmapTypeBalloon.empty():
        return

    i = 0
    memset( m_aDiaplsyBalloon, 0, len( m_aDiaplsyBalloon ) )

    while True:  # was: for(MMAP_TYPE_BALLOON_IT it = m_mmapTypeBalloon.begin() ; it != m_mmapTypeBalloon.end() ;)  TODO(snake): figure out what this loop does
        pBalloon = (*it).second
        nUpdateResult = pBalloon.Update( fElapsed )

        if i >= BALLOON_MAX_PRESENT:
            break

        if nUpdateResult == UR_SHOW:
            if pBalloon.GetType() & m_uiVisibleBalloonType and pBalloon.GetVisible():
                m_aDiaplsyBalloon[i].fDist = GetGuiFuntor().GetDistanceFromCamera( pBalloon.GetOwnerObject().GetPosition() )
                m_aDiaplsyBalloon[i].pBalloon = pBalloon
                m_nDisplayCount += 1
                it += 1
                i += 1
            else:
                it += 1
        elif nUpdateResult == UR_NOTSHOW:
            it += 1
        else:
            it = m_mmapTypeBalloon.erase( it )
            RemoveBalloonData( pBalloon, False )

    # 거리순 정렬
    qsort( m_aDiaplsyBalloon, m_nDisplayCount, len( stDISPLAYBALLOON ), CBalloonManager.Compare )

def Compare(self, valLeft, valRight) -> "RwInt32":
    # 거리가 먼 것을 먼저 찍히도록 앞으로 정렬
    pLeft = valLeft
    pRight = valRight

    if pLeft.fDist == pRight.fDist:
        return 0

    if pLeft.fDist < pRight.fDist:
        return 1

    return -1

def AddAvatarBalloon(self, pMessage, bPartyMsg=False*/) -> "VOID":
    pBalloon = None
    posOffsetDelta: "CPos" = None

    # ObjectClickGui가 떠있을때에는 말풍선 표시 안함.
    if GetDialogManager().IsOpenDialog( DIALOG_OBJECT_CLICK ):
        return

    pAvatar = GetNtlSLGlobal().GetSobAvatar()

    if pAvatar.IsVisible() == False and pAvatar.GetVehicleID() == INVALID_SERIAL_ID:
        return

    if AlreadyExist(pAvatar):
        bNeedToCreate = True
        pDeleteBalloon = None

        objitpair = m_mmapObjBalloon.equal_range(pAvatar)

        for objit in range(objitpair.first, objitpair.second):
            pBalloon = (*objit).second
            ePriority = pBalloon.PriorityCheck( CBalloonGui.TYPE_AVATAR_CHAT )

            if ePriority == CBalloonGui.LESS_PRIORITY:
                pDeleteBalloon = pBalloon
            elif ePriority == CBalloonGui.EQUAL_PRIORITY:
                bNeedToCreate = False
                pBalloon.SetMessage( pMessage )
            elif ePriority == CBalloonGui.MORE_PRIORITY:
                bNeedToCreate = False
            elif ePriority == CBalloonGui.LOWER_LAYER:
                nSubHeight: "RwInt32" = None
                if pBalloon.GetType() == CBalloonGui.TYPE_PRIVATESHOP:
                    nSubHeight = BALLOON_SUB_PRIVATESHOP_HEIGHT
                else:
                    nSubHeight = BALLOON_SUB_BATTLEGAUGE_HEIGHT

                posOffsetDelta.y += pBalloon.GetOffset().y + nSubHeight

        if pDeleteBalloon:
            RemoveBalloonData( pBalloon )

        if bNeedToCreate:
            # 생성되어 있던 오브젝트의 오프셋을 수정할 필요는 없다.
            pBalloon = NTL_NEW CChatBalloonGui(pAvatar, posOffsetDelta, pMessage, CBalloonGui.TYPE_AVATAR_CHAT, bPartyMsg)
            AddBalloonData( pBalloon )
    else:
        pBalloon = NTL_NEW CChatBalloonGui(pAvatar, posOffsetDelta, pMessage, CBalloonGui.TYPE_AVATAR_CHAT, bPartyMsg)
        AddBalloonData( pBalloon )

def AddPlayerBalloon(self, pSobObject, pMessage, bPartyMsg=False*/) -> "VOID":
    if GetGuiFuntor().GetDistanceFromAvatar( pSobObject.GetPosition() ) > BALLOON_CHAT_RANGE:
        return

    if pSobObject.IsVisible() == False and pSobObject.GetVehicleID() == INVALID_SERIAL_ID:
        return

    pBalloon = None
    pDeleteBalloon = None
    posOffsetDelta: "CPos" = None

    if AlreadyExist( pSobObject ):
        bNeedToCreate = True

        objitpair = m_mmapObjBalloon.equal_range( pSobObject )

        for objit in range(objitpair.first, objitpair.second):
            pBalloon = (*objit).second
            ePriority = pBalloon.PriorityCheck( CBalloonGui.TYPE_PLAYER_CHAT )

            if ePriority == CBalloonGui.LESS_PRIORITY:
                pDeleteBalloon = pBalloon
            elif ePriority == CBalloonGui.EQUAL_PRIORITY:
                bNeedToCreate = False
                pBalloon.SetMessage( pMessage )
            elif ePriority == CBalloonGui.MORE_PRIORITY:
                bNeedToCreate = False
            elif ePriority == CBalloonGui.LOWER_LAYER:
                nSubHeight: "RwInt32" = None
                if pBalloon.GetType() == CBalloonGui.TYPE_PRIVATESHOP:
                    nSubHeight = BALLOON_SUB_PRIVATESHOP_HEIGHT
                else:
                    nSubHeight = BALLOON_SUB_BATTLEGAUGE_HEIGHT

                posOffsetDelta.y += pBalloon.GetOffset().y + nSubHeight

        if pDeleteBalloon:
            RemoveBalloonData( pBalloon )

        if bNeedToCreate:
            # 생성되어 있던 오브젝트의 오프셋을 수정할 필요는 없다.
            if IsEnableToCreate( CBalloonGui.TYPE_PLAYER_CHAT ):
                pBalloon = NTL_NEW CChatBalloonGui( pSobObject, posOffsetDelta, pMessage, CBalloonGui.TYPE_PLAYER_CHAT, bPartyMsg)
                AddBalloonData( pBalloon )
    else:
        if IsEnableToCreate( CBalloonGui.TYPE_PLAYER_CHAT ):
            pBalloon = NTL_NEW CChatBalloonGui( pSobObject, posOffsetDelta, pMessage, CBalloonGui.TYPE_PLAYER_CHAT, bPartyMsg)
            AddBalloonData( pBalloon )

def AddNPCBalloon(self, pSobObject, pMessage, fLifeTime, bServer=False */, bTimeProc=True */, byBalloonType=7 */) -> "VOID":
    if not pSobObject.IsVisible():
        return

    pBalloon = None
    pDeleteBalloon = None
    posOffsetDelta: "CPos" = None
    eType = bServer ? CBalloonGui.TYPE_SERVER : CBalloonGui.TYPE_NPC

    if AlreadyExist( pSobObject ):
        bNeedToCreate = True

        objitpair = m_mmapObjBalloon.equal_range( pSobObject )

        for objit in range(objitpair.first, objitpair.second):
            pBalloon = (*objit).second
            ePriority = pBalloon.PriorityCheck( eType )

            if ePriority == CBalloonGui.EQUAL_PRIORITY:
                pNPCBalloon = CNPCBalloonGui( pBalloon )

                if pNPCBalloon.GetBalloonType() == byBalloonType:
                    bNeedToCreate = False

                    if wcscmp( CNPCBalloonGui( pBalloon ).GetText().c_str(), pMessage ) != 0:
                        pBalloon.SetMessage( pMessage, bTimeProc )
                else:
                    pDeleteBalloon = pBalloon
            elif ePriority == CBalloonGui.LESS_PRIORITY:
                pDeleteBalloon = pBalloon
            elif ePriority == CBalloonGui.MORE_PRIORITY:
                bNeedToCreate = False
            elif ePriority == CBalloonGui.LOWER_LAYER:
                nSubHeight: "RwInt32" = None
                if pBalloon.GetType() == CBalloonGui.TYPE_PRIVATESHOP:
                    nSubHeight = BALLOON_SUB_PRIVATESHOP_HEIGHT
                else:
                    nSubHeight = BALLOON_SUB_BATTLEGAUGE_HEIGHT

                posOffsetDelta.y += pBalloon.GetOffset().y + nSubHeight

        if pDeleteBalloon:
            RemoveBalloonData( pBalloon )

        if bNeedToCreate:
            # 생성되어 있던 오브젝트의 오프셋을 수정할 필요는 없다.
            pBalloon = NTL_NEW CNPCBalloonGui( pSobObject, posOffsetDelta, pMessage, fLifeTime, eType, byBalloonType, bTimeProc )
            AddBalloonData( pBalloon )
    else:
        pBalloon = NTL_NEW CNPCBalloonGui( pSobObject, posOffsetDelta, pMessage, fLifeTime, eType, byBalloonType, bTimeProc )
        AddBalloonData( pBalloon )

def AddPrivateShopBalloon(self, pSobObject, pMessage, bReady) -> "VOID":
    #if( !pSobObject->IsVisible() )
    #	return;

    pBalloon = None
    pDeleteBalloon = None
    posOffsetDelta: "CPos" = None

    if AlreadyExist( pSobObject ):
        bNeedToCreate = True

        objitpair = m_mmapObjBalloon.equal_range( pSobObject )

        for objit in range(objitpair.first, objitpair.second):
            pBalloon = (*objit).second
            ePriority = pBalloon.PriorityCheck( CBalloonGui.TYPE_PRIVATESHOP )

            if ePriority == CBalloonGui.EQUAL_PRIORITY:
                bNeedToCreate = False
                pBalloon.SetMessage( pMessage, bReady )
            elif ePriority == CBalloonGui.LESS_PRIORITY:
                pDeleteBalloon = pBalloon
            elif ePriority == CBalloonGui.MORE_PRIORITY:
                bNeedToCreate = False
            elif ePriority == CBalloonGui.UPPER_LAYER:
                pBalloon.SetOffsetDelta( CPos( 0, BALLOON_PRIVATESHOP_OFFSET_Y + BALLOON_SUB_PRIVATESHOP_HEIGHT ) )

        if pDeleteBalloon:
            RemoveBalloonData( pDeleteBalloon )

        if bNeedToCreate:
            pBalloon = NTL_NEW CPrivateShopBalloonGui( pSobObject, posOffsetDelta, bReady, pMessage )
            AddBalloonData( pBalloon )
    else:
        pBalloon = NTL_NEW CPrivateShopBalloonGui( pSobObject, posOffsetDelta, bReady, pMessage )
        AddBalloonData( pBalloon )

def AddQuestBalloon(self, pSobObject, wstrHtmlData, uiID, bTimeProc=True */) -> "VOID":
    if not pSobObject.IsVisible():
        return

    pBalloon = None
    pDeleteBalloon = None
    posOffsetDelta: "CPos" = None

    if AlreadyExist( pSobObject ):
        bNeedToCreate = True

        objitpair = m_mmapObjBalloon.equal_range( pSobObject )

        for objit in range(objitpair.first, objitpair.second):
            pBalloon = (*objit).second
            ePriority = pBalloon.PriorityCheck( CBalloonGui.TYPE_QUEST )

            if ePriority == CBalloonGui.EQUAL_PRIORITY:
                bNeedToCreate = False
                if CQuestBalloonGui( pBalloon ).GetTextID() != uiID:
                    pBalloon.SetMessage( wstrHtmlData, bTimeProc, uiID )
            elif ePriority == CBalloonGui.LESS_PRIORITY:
                pDeleteBalloon = pBalloon
            elif ePriority == CBalloonGui.MORE_PRIORITY:
                bNeedToCreate = False
            elif ePriority == CBalloonGui.LOWER_LAYER:
                nSubHeight: "RwInt32" = None
                if pBalloon.GetType() == CBalloonGui.TYPE_PRIVATESHOP:
                    nSubHeight = BALLOON_SUB_PRIVATESHOP_HEIGHT
                else:
                    nSubHeight = BALLOON_SUB_BATTLEGAUGE_HEIGHT

                posOffsetDelta.y += pBalloon.GetOffset().y + nSubHeight

        if pDeleteBalloon:
            RemoveBalloonData( pBalloon )

        if bNeedToCreate:
            # 생성되어 있던 오브젝트의 오프셋을 수정할 필요는 없다.
            pBalloon = NTL_NEW CQuestBalloonGui( pSobObject, posOffsetDelta, wstrHtmlData, uiID, bTimeProc )
            AddBalloonData( pBalloon )
    else:
        pBalloon = NTL_NEW CQuestBalloonGui( pSobObject, posOffsetDelta, wstrHtmlData, uiID, bTimeProc )
        AddBalloonData( pBalloon )

def AddMarkBalloon(self, pSobObject, wstrHtmlData) -> "VOID":
    if not pSobObject.IsVisible():
        return

    pBalloon = None
    pDeleteBalloon = None
    posOffsetDelta: "CPos" = None

    if AlreadyExist( pSobObject ):
        bNeedToCreate = True

        objitpair = m_mmapObjBalloon.equal_range( pSobObject )

        for objit in range(objitpair.first, objitpair.second):
            pBalloon = (*objit).second
            ePriority = pBalloon.PriorityCheck( CBalloonGui.TYPE_DICE )

            if ePriority == CBalloonGui.EQUAL_PRIORITY:
                bNeedToCreate = False
                pBalloon.SetMessage( wstrHtmlData )
            elif ePriority == CBalloonGui.LESS_PRIORITY:
                pDeleteBalloon = pBalloon
            elif ePriority == CBalloonGui.MORE_PRIORITY:
                bNeedToCreate = False
            elif ePriority == CBalloonGui.LOWER_LAYER:
                nSubHeight: "RwInt32" = None
                if pBalloon.GetType() == CBalloonGui.TYPE_PRIVATESHOP:
                    nSubHeight = BALLOON_SUB_PRIVATESHOP_HEIGHT
                else:
                    nSubHeight = BALLOON_SUB_BATTLEGAUGE_HEIGHT

                posOffsetDelta.y += pBalloon.GetOffset().y + nSubHeight

        if pDeleteBalloon:
            RemoveBalloonData( pBalloon )

        if bNeedToCreate:
            # 생성되어 있던 오브젝트의 오프셋을 수정할 필요는 없다.
            pBalloon = NTL_NEW CMarkBalloonGui( pSobObject, posOffsetDelta, wstrHtmlData )
            AddBalloonData( pBalloon )
    else:
        pBalloon = NTL_NEW CMarkBalloonGui( pSobObject, posOffsetDelta, wstrHtmlData )
        AddBalloonData( pBalloon )

def AddDiceBalloon(self, pSobObject, uiNumber) -> "VOID":
    if not pSobObject.IsVisible():
        return

    pBalloon = None
    pDeleteBalloon = None
    posOffsetDelta: "CPos" = None

    if AlreadyExist( pSobObject ):
        bNeedToCreate = True

        objitpair = m_mmapObjBalloon.equal_range( pSobObject )

        for objit in range(objitpair.first, objitpair.second):
            pBalloon = (*objit).second
            ePriority = pBalloon.PriorityCheck( CBalloonGui.TYPE_DICE )

            if ePriority == CBalloonGui.LESS_PRIORITY:
                pDeleteBalloon = pBalloon
            elif ePriority == CBalloonGui.EQUAL_PRIORITY:
                bNeedToCreate = False
                pBalloon.SetMessage( uiNumber )
            elif ePriority == CBalloonGui.MORE_PRIORITY:
                bNeedToCreate = False
            elif ePriority == CBalloonGui.LOWER_LAYER:
                nSubHeight: "RwInt32" = None
                if pBalloon.GetType() == CBalloonGui.TYPE_PRIVATESHOP:
                    nSubHeight = BALLOON_SUB_PRIVATESHOP_HEIGHT
                else:
                    nSubHeight = BALLOON_SUB_BATTLEGAUGE_HEIGHT

                posOffsetDelta.y += pBalloon.GetOffset().y + nSubHeight

        if pDeleteBalloon:
            RemoveBalloonData( pBalloon )

        if bNeedToCreate:
            # 생성되어 있던 오브젝트의 오프셋을 수정할 필요는 없다.
            pBalloon = NTL_NEW CDiceBalloonGui( pSobObject, posOffsetDelta, uiNumber )
            AddBalloonData( pBalloon )
    else:
        pBalloon = NTL_NEW CDiceBalloonGui( pSobObject, posOffsetDelta, uiNumber )
        AddBalloonData( pBalloon )

def AddBattleGauge(self, pSobObject, pName, uiMaxLp, uiLp, bMyTeam) -> "VOID":
    if not pSobObject.IsVisible():
        return

    pBalloon = None
    pDeleteBalloon = None
    posOffsetDelta: "CPos" = None

    if AlreadyExist( pSobObject ):
        bNeedToCreate = True

        objitpair = m_mmapObjBalloon.equal_range( pSobObject )

        for objit in range(objitpair.first, objitpair.second):
            pBalloon = (*objit).second
            ePriority = pBalloon.PriorityCheck( CBalloonGui.TYPE_BATTLEGAUGE )

            if ePriority == CBalloonGui.EQUAL_PRIORITY:
                bNeedToCreate = False
                pBattleGauge = CBattleGaugeGui( pBalloon )
                pBattleGauge.SetData( uiMaxLp, uiLp )
            elif ePriority == CBalloonGui.MORE_PRIORITY:
                bNeedToCreate = False
            elif ePriority == CBalloonGui.LESS_PRIORITY:
                pDeleteBalloon = pBalloon
            elif ePriority == CBalloonGui.UPPER_LAYER:
                pBalloon.SetOffsetDelta( CPos( 0, BALLOON_PRIVATESHOP_OFFSET_Y + BALLOON_SUB_BATTLEGAUGE_HEIGHT ) )

        if pDeleteBalloon:
            RemoveBalloonData( pDeleteBalloon )

        if bNeedToCreate:
            pBalloon = NTL_NEW CBattleGaugeGui( pSobObject, posOffsetDelta, pName, uiMaxLp, uiLp, bMyTeam )
            AddBalloonData( pBalloon )
    else:
        pBalloon = NTL_NEW CBattleGaugeGui( pSobObject, posOffsetDelta, pName, uiMaxLp, uiLp, bMyTeam )
        AddBalloonData( pBalloon )

def FadeOutBalloon(self, pSobObject, eBalloonType) -> "VOID":
    objitpair = m_mmapObjBalloon.equal_range( pSobObject )

    for it in range(objitpair.first, objitpair.second):
        pBalloon = (*it).second

        if eBalloonType & pBalloon.GetType():
            pBalloon.FadeoutMessage()

def SetBattleGaugeData(self, pSobObject, uiMaxLp, uiLp) -> "VOID":
    pBalloon = None

    if AlreadyExist( pSobObject ):
        objitpair = m_mmapObjBalloon.equal_range( pSobObject )

        for objit in range(objitpair.first, objitpair.second):
            pBalloon = (*objit).second
            ePriority = pBalloon.PriorityCheck( CBalloonGui.TYPE_BATTLEGAUGE )

            if ePriority == CBalloonGui.EQUAL_PRIORITY:
                pBattleGauge = CBattleGaugeGui( pBalloon )
                pBattleGauge.SetData( uiMaxLp, uiLp )

def VisibleBalloon(self, pSobObject, bVisible, flagExceptType) -> "VOID":
    pBalloon = None

    if AlreadyExist( pSobObject ):
        objitpair = m_mmapObjBalloon.equal_range( pSobObject )

        for objit in range(objitpair.first, objitpair.second):
            pBalloon = (*objit).second

            if not ( pBalloon.GetType() & flagExceptType ):
                pBalloon.SetVisible( bVisible )

def AlreadyExist(self, pSobObject) -> "CBalloonManager.MMAP_OBJ_BALLOON.size_type":
    return m_mmapObjBalloon.count( pSobObject )

def AddBalloonData(self, pGui) -> "VOID":
    pSobObject = pGui.GetOwnerObject()

    if not AlreadyExist( pSobObject ):
        pGui.Show3DName( False )

    if pGui.GetType() == CBalloonGui.TYPE_QUEST:
        if pSobObject.GetClassID() == SLCLASS_NPC:
            CNtlSobNpc( pSobObject ).ActiveQuestMark( False )
        elif pSobObject.GetClassID() == SLCLASS_TRIGGER_OBJECT:
            CNtlSobTriggerObject( pSobObject ).ActiveQuestMark( False )

    m_mmapObjBalloon.insert( std.pair<CNtlSob*,CBalloonGui*>( pSobObject, pGui ) )
    m_mmapTypeBalloon.insert( std.pair<RwInt32,CBalloonGui*>( pGui.GetType(), pGui ) )

def RemoveBalloonData(self, pGui, bDeleteFromTypeMap=True */) -> "VOID":
    if pGui.GetType() == CBalloonGui.TYPE_QUEST:
        if pGui.GetOwnerObject().GetClassID() == SLCLASS_NPC:
            CNtlSobNpc( pGui.GetOwnerObject() ).ActiveQuestMark( True )
        else:
            CNtlSobTriggerObject( pGui.GetOwnerObject() ).ActiveQuestMark( True )

    if AlreadyExist( pGui.GetOwnerObject() ) == 1:
        pGui.Show3DName( True )

    if bDeleteFromTypeMap:
        typeitpair = m_mmapTypeBalloon.equal_range( pGui.GetType() )

        for typeit in range(typeitpair.first, typeitpair.second):
            if (*typeit).second == pGui:
                m_mmapTypeBalloon.erase( typeit )
                break

    objitpair = m_mmapObjBalloon.equal_range( pGui.GetOwnerObject() )

    eBalloonType = pGui.GetType()

    while True:  # was: for(MMAP_OBJ_BALLOON_IT objit = objitpair.first ; objit != objitpair.second ;)  TODO(snake): figure out what this loop does
        if eBalloonType & CBalloonGui.SECOND_TYPE_LAYER:
            if (*objit).second.GetType() & CBalloonGui.FIRST_TYPE_LAYER:
                (*objit).second.SetOffsetDelta( CPos( 0, 0 ) )

        if (*objit).second == pGui:
            RemoveBalloonDataFromRenderQueue( pGui )
            NTL_DELETE( pGui )
            objit = m_mmapObjBalloon.erase( objit )
        else:
            objit += 1

def RemoveBalloonData(self, pObj) -> "VOID":
    if not pObj:
        return

    objitpair = m_mmapObjBalloon.equal_range( pObj )

    while True:  # was: for(MMAP_OBJ_BALLOON_IT objit = objitpair.first ; objit != objitpair.second ;)  TODO(snake): figure out what this loop does
        typeitpair = m_mmapTypeBalloon.equal_range( (*objit).second.GetType() )
        pBalloon = (*objit).second

        #
        if pBalloon.GetType() == CBalloonGui.TYPE_QUEST:
            if pBalloon.GetOwnerObject().GetClassID() == SLCLASS_NPC:
                CNtlSobNpc( pBalloon.GetOwnerObject() ).ActiveQuestMark( True )
            else:
                CNtlSobTriggerObject( pBalloon.GetOwnerObject() ).ActiveQuestMark( True )

        if AlreadyExist( pBalloon.GetOwnerObject() ) == 1:
            pBalloon.Show3DName( True )
        #

        while True:  # was: for(MMAP_TYPE_BALLOON_IT typeit = typeitpair.first ; typeit != typeitpair.second ;)  TODO(snake): figure out what this loop does
            pTypeBalloon = (*typeit).second

            if pTypeBalloon == pBalloon:
                typeit = m_mmapTypeBalloon.erase( typeit )
            else:
                typeit += 1

        RemoveBalloonDataFromRenderQueue( pBalloon )
        NTL_DELETE( pBalloon )
        objit = m_mmapObjBalloon.erase( objit )

    #// peessi : 계속되는 무효포인터 에러를 잡기 위함.
    #for( MMAP_TYPE_BALLOON_IT it = m_mmapTypeBalloon.begin() ; it != m_mmapTypeBalloon.end() ; ++it )
    #{
    #	CBalloonGui* pTypeBalloon = (*it).second;

    #	if( pTypeBalloon->GetOwnerObject()->GetSerialID() == pObj->GetSerialID() )
    #	{
    #		NTL_ASSERT( NULL, "CBalloonManager::RemoveBalloonData Not Deleted Balloon ID = " << pObj->GetSerialID() );
    #	}
    #}

def RemoveBalloonDataFromRenderQueue(self, pBalloon) -> "VOID":
    for i in range(0, m_nDisplayCount):
        if m_aDiaplsyBalloon[i].pBalloon == pBalloon:
            m_aDiaplsyBalloon[i].pBalloon = None
            m_aDiaplsyBalloon[i].fDist = 0.0

def IsEnableToCreate(self, eBalloonType) -> "RwBool":
    if BALLOON_MAX_PRESENT > m_mmapTypeBalloon.count( eBalloonType ):
        return True

    return False

def RemoveAllBalloonData(self, arg1) -> "VOID":
    for it in range(m_mmapObjBalloon.begin(), m_mmapObjBalloon.end()):
        pBalloon = (*it).second
        RemoveBalloonDataFromRenderQueue( pBalloon )
        NTL_DELETE( pBalloon )

    m_mmapTypeBalloon.clear()
    m_mmapObjBalloon.clear()

def HasNPCBalloon(self, pSobObject) -> "RwBool":
    objitpair = m_mmapObjBalloon.equal_range( pSobObject )

    for it in range(objitpair.first, objitpair.second):
        if (*it).second.GetType() == CBalloonGui.TYPE_NPC:
            return True

    return False

def HasQuestBalloon(self, pSobObject) -> "RwBool":
    objitpair = m_mmapObjBalloon.equal_range( pSobObject )

    for it in range(objitpair.first, objitpair.second):
        if (*it).second.GetType() == CBalloonGui.TYPE_QUEST:
            return True

    return False

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventQuestMark:
        pMark = SNtlEventQuestMark( msg.pData )
        if pMark.hSerialId == INVALID_SERIAL_ID:
            return

        pObject = GetNtlSobManager().GetSobObject( pMark.hSerialId )
        NTL_ASSERT( pObject, "CBalloonManager::HandleEvents : SobObject must not be NULL!" )

        if pMark.byMarkType == EQuestMarkBalloonNew:
            pQuestInfo = sQUEST_INFO( pMark.pQuestInfo )

            if not pQuestInfo:
                NTL_ASSERTFAIL( "CBalloonManager::HandleEvents : It is not balloon type" )
                return

            pQuestTextTable = API_GetTableContainer().GetQuestTextDataTable()
            pQuestTextData = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( pQuestInfo.dwQuestStartDialog ) )
            if not pQuestTextData and pQuestInfo.dwQuestStartDialog != INVALID_TBLIDX:
                buf = [None] * 128  # was WCHAR[128]
                swprintf_s( buf, 128, L"%u QuestText is not present", pQuestInfo.dwQuestStartDialog )
                AddMarkBalloon( pObject, str( buf ) )
                return

            AddMarkBalloon( pObject, pQuestTextData.wstrText )
        elif pMark.byMarkType == EQuestMarkNone or pMark.byMarkType == EQuestMarkNew:
            if AlreadyExist( pObject ):
                pBalloon = None
                objitpair = m_mmapObjBalloon.equal_range( pObject )

                for objit in range(objitpair.first, objitpair.second):
                    pBalloon = (*objit).second
                    ePriority = pBalloon.PriorityCheck( CBalloonGui.TYPE_NPC_MARK )

                    if ePriority == CBalloonGui.EQUAL_PRIORITY:
                        pBalloon.FadeoutMessage()
    elif msg.Id == g_EventServerCharDialog:
        pDialog = SDboEventServerCharDialog( msg.pData )
        if pDialog.uiSerial == INVALID_SERIAL_ID:
            return

        pObject = GetNtlSobManager().GetSobObject( pDialog.uiSerial )
        if not pObject:
            return

        if pDialog.uiTextTblIdx == INVALID_SERIAL_ID:
            if pDialog.wTextLen <= 0:
                return

            AddNPCBalloon( pObject, pDialog.pTextData, BALLOON_NPC_DISPTIME, True, True, 4 )
        else:
            if pObject.GetClassID() == SLCLASS_NPC:
                pTextTable = API_GetTableContainer().GetTextAllTable().GetNPCTbl()

                AddNPCBalloon( pObject, pTextTable.GetText( pDialog.uiTextTblIdx ).c_str(), BALLOON_NPC_DISPTIME, True, True, 4 )
            elif pObject.GetClassID() == SLCLASS_MONSTER:
                if pDialog.bIsRefSpeechTable:
                    pTextTable = API_GetTableContainer().GetTextAllTable().GetNpcDialogTbl()
                    pSpeechTable = API_GetTableContainer().GetNpcSpeechTable()
                    pSpeechData = sNPC_SPEECH_TBLDAT( pSpeechTable.FindData( pDialog.uiTextTblIdx ) )

                    if pSpeechData:
                        AddNPCBalloon( pObject, pTextTable.GetText( pSpeechData.textIndex ).c_str(), pSpeechData.dwDisplayTime / 1000.0, True, True, pSpeechData.byBallonType )
                    elif pDialog.uiTextTblIdx != INVALID_TBLIDX and Logic_IsUIDevInfoVisible():
                        wBuf = [None] * 256  # was WCHAR[256]
                        swprintf_s( wBuf, 256, L"%u SpeechTableIndex Error", pDialog.uiTextTblIdx )
                        AddNPCBalloon( pObject, wBuf, BALLOON_NPC_DISPTIME, True, True, 1 )
                else:
                    pTextTable = API_GetTableContainer().GetTextAllTable().GetMobTbl()

                    AddNPCBalloon( pObject, pTextTable.GetText( pDialog.uiTextTblIdx ).c_str(), BALLOON_NPC_DISPTIME, True, True, 4 )
    elif msg.Id == g_EventSobInfoUpdate:
        pEvent = SNtlEventSobInfoUpdate( msg.pData )

        if Logic_GetAvatarHandle() == pEvent.hSerialId and pEvent.uiUpdateType == EVENT_AIUT_DIE:
            m_bAvatarDie = True
        elif pEvent.uiUpdateType & EVENT_AIUT_ATTR:
            pSobObj = GetNtlSobManager().GetSobObject( pEvent.hSerialId )
            GetBalloonManager().SetBattleGaugeData( pSobObj, Logic_GetMaxLp( pSobObj ), Logic_GetLp( pSobObj ) )
    #else if( msg.Id == g_EventCharObjDelete )
    elif msg.Id == g_EventSobDelete:
        #RwUInt32* pDeleteSerial = reinterpret_cast<RwUInt32*>( msg.pData );
        pData = SNtlEventSobDelete( msg.pData )

        #if( *pDeleteSerial == INVALID_SERIAL_ID )
        if pData.hSerialId == INVALID_SERIAL_ID:
            return

        #NTL_WARNING( 0, "CBalloonManager::HandleEvent : CharObjDelete [ " << *pDeleteSerial << " ]" );
        #NTL_WARNING( 0, "CBalloonManager::HandleEvent : CharObjDelete [ " << *pDeleteSerial << " ]" );

        #RemoveBalloonData( GetNtlSobManager()->GetSobObject( *pDeleteSerial ) );
        RemoveBalloonData( GetNtlSobManager().GetSobObject( pData.hSerialId ) )
    # 포포스톤 부활 텍스트.
    elif msg.Id == g_EventCharReady:
        pOtherParam = GetNtlSLGlobal().GetSobAvatar().GetOtherParam()
        pBindInfo = pOtherParam.GetBindInfo()

        if Logic_GetActiveWorldId() != pBindInfo.BindedWorldID:
            return

        if pBindInfo.byBindType != REVIVAL_TYPE_BIND_POINT:
            return

        if m_bAvatarDie == False:
            return

        m_bAvatarDie = False

        hSerial = GetNtlSobManager().GetObjectTriggerSerialFromId( pBindInfo.uiBindedObejcTblIdx )
        pSobObj = CNtlSobTriggerObject( GetNtlSobManager().GetSobObject( hSerial ) )

        if pSobObj:
            AddNPCBalloon( pSobObj, GetDisplayStringManager().GetString( "DST_POPOSTONE_RESURRECT_SAY" ), BALLOON_NPC_DISPTIME, False, True, 2 )
    elif msg.Id == g_EventTSPCDialog_Nfy:
        pData = SNtlEventTSPCDialog_Nfy( msg.pData )

        pQuestTextTable = API_GetTableContainer().GetQuestTextDataTable()
        pQuestTextData = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( pData.uiMessage ) )

        if not pQuestTextData and pData.uiMessage:
            buf = [None] * 128  # was WCHAR[128]
            swprintf_s( buf, 128, L"%u QuestText is not present", pData.uiMessage )
            AddAvatarBalloon( buf )
            return

        AddAvatarBalloon( gui.GetHtmlFromMemoryString( pQuestTextData.wstrText.c_str(), pQuestTextData.wstrText.size() ).c_str() )
    elif msg.Id == g_EventSobProxyGUIUpdate:
        pData = SNtlEventSobProxyGUIUpdate( msg.pData )

        if pData.uiUpdateFlags & NTL_PROXYSYSTEM_LP_VISIBLE:
            pSobObj = GetNtlSobManager().GetSobObject( pData.hSerialId )

            if pSobObj:
                if pData.bShow:
                    AddBattleGauge( pSobObj, Logic_GetName( pSobObj ), Logic_GetMaxLp( pSobObj ), Logic_GetLp( pSobObj ), True )
                else:
                    FadeOutBalloon( pSobObj, CBalloonGui.TYPE_BATTLEGAUGE )
    elif msg.Id == g_EventDiceResultShow:
        pEvent = SDboEventDiceResultShow( msg.pData )

        pObject = GetNtlSobManager().GetSobObject( pEvent.hHandle )
        if pObject:
            AddDiceBalloon( pObject, pEvent.byResultNum )
    elif msg.Id == g_EventSobShowNfy:
        pEvent = SNtlEventSobShowNfy( msg.pData )

        if pEvent.bShow:
            if pEvent.hSerialId != INVALID_SERIAL_ID:
                pSob = GetNtlSobManager().GetSobObject( pEvent.hSerialId )
                if pSob:
                    VisibleBalloon( pSob, True, CBalloonGui.TYPE_PRIVATESHOP )
        else:
            if pEvent.hSerialId != INVALID_SERIAL_ID:
                pSob = GetNtlSobManager().GetSobObject( pEvent.hSerialId )
                if pSob:
                    VisibleBalloon( pSob, False, CBalloonGui.TYPE_PRIVATESHOP )

def OnPaint(self, arg1) -> "VOID":
    for i in range(0, m_nDisplayCount):
        if m_aDiaplsyBalloon[i].pBalloon:
            m_aDiaplsyBalloon[i].pBalloon.Paint()

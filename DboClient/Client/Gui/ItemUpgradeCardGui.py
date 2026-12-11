# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ItemUpgradeCardGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/ItemUpgradeCardGui.cpp` (553 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from ItemUpgradeCardGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from NtlItem import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# Dbo
from DboGlobal import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from DialogPriority import *  # noqa: F403 (it is fine)
from BackboardGui import *  # noqa: F403 (it is fine)
from ItemUpgradeGui import *  # noqa: F403 (it is fine)

ITEMUPGRADECARD_DROP_FLASHFILE = "upgrade_drop.swf"
ITEMUPGRADECARD_SUCCESS_FLASHFILE = "upgrade_Success.swf"
ITEMUPGRADECARD_FAIL_FLASHFILE = "upgrade_failed.swf"
ITEMUPGRADECARD_BROKEN_FLASHFILE = "upgrade_broken.swf"

s_aszResultFlash = [ ITEMUPGRADECARD_SUCCESS_FLASHFILE, ITEMUPGRADECARD_FAIL_FLASHFILE, ITEMUPGRADECARD_BROKEN_FLASHFILE ]

ITEMUPGRADECARD_CARD_Y = 83
ITEMUPGRADECARD_DROP_OFFSET_X = 130
ITEMUPGRADECARD_DROP_Y = -25
ITEMUPGRADECARD_RESULT_Y = 45
ITEMUPGRADECARD_EFFECT_Y = 75
ITEMUPGRADECARD_SINGLE_SLOT = 1
ITEMUPGRADECARD_FINISH_TIME = 3.0

# positions used by the retail client, slot 0..2 from left to right
s_anCardSlotX = [ 267, 444, 619 ]
s_anResultSlotX = [ 207, 383, 559 ]
s_anEffectSlotX = [ 260, 437, 612 ]

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    m_pOwner = None
    m_pBackboard = None
    m_pbtnCancel = None
    m_pbtnReSelect = None
    m_ppnlSelectEffect = None

    for i in range(0, NUM_CARD):
        m_pbtnCard[i] = None
        m_ppnlResult[i] = None
        m_pflsDrop[i] = None
        m_pflsResult[i] = None
        m_anCardSlot[i] = i

    m_eState = STATE_NONE
    m_bThreeCards = True
    m_nSelectedSlot = 0
    m_nResultCard = CARD_SUCCESS
    m_wResultMessageCode = ITEM_UPGRADE_RESULT_SUCCESS
    m_byPrevGrade = 0
    m_byGrade = 0
    m_bGuardStoneUsed = False
    m_fFinishTime = 0.0
    m_pflsSkipped = None
    m_nSkippedIdx = 0

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this

def Create(self, pOwner) -> "RwBool":
    NTL_FUNCTION( "CItemUpgradeCardGui::Create" )

    if not CNtlPLGui.Create( "gui\\ItemUpgrade.rsr", "gui\\ItemUpgradeEx.srf", "gui\\ItemUpgradeSubEx.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )

    m_pOwner = pOwner

    m_ppnlResult[CARD_SUCCESS] = (gui.CPanel*)GetComponent( "pnlResultSuc" )
    m_ppnlResult[CARD_FAIL] = (gui.CPanel*)GetComponent( "pnlResultFail" )
    m_ppnlResult[CARD_BROKEN] = (gui.CPanel*)GetComponent( "pnlResultBro" )

    m_pbtnCard[CARD_SUCCESS] = (gui.CButton*)GetComponent( "btnUpgradeCardSelect1" )
    m_pbtnCard[CARD_FAIL] = (gui.CButton*)GetComponent( "btnUpgradeCardSelect2" )
    m_pbtnCard[CARD_BROKEN] = (gui.CButton*)GetComponent( "btnUpgradeCardSelect3" )

    m_ppnlSelectEffect = (gui.CPanel*)GetComponent( "pnlSelectCardEffect" )
    m_pbtnCancel = (gui.CButton*)GetComponent( "btnUpgradeCancel" )
    m_pbtnReSelect = (gui.CButton*)GetComponent( "btnUpgradeReSelect" )

    m_pflsDrop[0] = (gui.CFlash*)GetComponent( "flCard1" )
    m_pflsDrop[1] = (gui.CFlash*)GetComponent( "flCard2" )
    m_pflsDrop[2] = (gui.CFlash*)GetComponent( "flCard3" )

    m_pflsResult[CARD_SUCCESS] = (gui.CFlash*)GetComponent( "flCardSuccess" )
    m_pflsResult[CARD_FAIL] = (gui.CFlash*)GetComponent( "flCardFail" )
    m_pflsResult[CARD_BROKEN] = (gui.CFlash*)GetComponent( "flCardBroken" )

    if not m_pThis or not m_ppnlSelectEffect or not m_pbtnCancel or not m_pbtnReSelect:
        NTL_RETURN( False )

    for i in range(0, NUM_CARD):
        if not m_pbtnCard[i] or not m_ppnlResult[i] or not m_pflsDrop[i] or not m_pflsResult[i]:
            NTL_RETURN( False )

    m_slotClickCard[CARD_SUCCESS] = m_pbtnCard[CARD_SUCCESS].SigClicked().Connect( self, CItemUpgradeCardGui.OnClickCard1 )
    m_slotClickCard[CARD_FAIL] = m_pbtnCard[CARD_FAIL].SigClicked().Connect( self, CItemUpgradeCardGui.OnClickCard2 )
    m_slotClickCard[CARD_BROKEN] = m_pbtnCard[CARD_BROKEN].SigClicked().Connect( self, CItemUpgradeCardGui.OnClickCard3 )
    m_slotClickCancel = m_pbtnCancel.SigClicked().Connect( self, CItemUpgradeCardGui.OnClickCancel )
    m_slotClickReSelect = m_pbtnReSelect.SigClicked().Connect( self, CItemUpgradeCardGui.OnClickReSelect )

    m_slotDropEnd[0] = m_pflsDrop[0].SigMovieEnd().Connect( self, CItemUpgradeCardGui.OnDropEnd1 )
    m_slotDropEnd[1] = m_pflsDrop[1].SigMovieEnd().Connect( self, CItemUpgradeCardGui.OnDropEnd2 )
    m_slotDropEnd[2] = m_pflsDrop[2].SigMovieEnd().Connect( self, CItemUpgradeCardGui.OnDropEnd3 )
    m_slotResultEnd[CARD_SUCCESS] = m_pflsResult[CARD_SUCCESS].SigMovieEnd().Connect( self, CItemUpgradeCardGui.OnSuccessEnd )
    m_slotResultEnd[CARD_FAIL] = m_pflsResult[CARD_FAIL].SigMovieEnd().Connect( self, CItemUpgradeCardGui.OnFailEnd )
    m_slotResultEnd[CARD_BROKEN] = m_pflsResult[CARD_BROKEN].SigMovieEnd().Connect( self, CItemUpgradeCardGui.OnBrokenEnd )

    # the cards stay above the regular dialogs, the backboard sits right below them
    m_pThis.SetPriority( dDIALOGPRIORITY_EFDIALOG )

    m_pBackboard = NTL_NEW CBackboardGui( "ItemUpgradeCardBackboard" )
    if not m_pBackboard.Create():
        m_pBackboard.Destroy()
        NTL_DELETE( m_pBackboard )

    Show( False )

    LinkMsg( g_EventResize )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    UnLinkMsg( g_EventResize )

    if m_pBackboard:
        m_pBackboard.Destroy()
        NTL_DELETE( m_pBackboard )

    for i in range(0, NUM_CARD):
        if m_pflsDrop[i]:
            m_pflsDrop[i].Unload()

        if m_pflsResult[i]:
            m_pflsResult[i].Unload()

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def Update(self, fElapsed) -> "VOID":
    if m_eState == STATE_NONE:
        return

    if m_pflsSkipped:
        pSkipped = m_pflsSkipped
        m_pflsSkipped = None

        if pSkipped == m_pflsDrop[m_nSkippedIdx]:
            OnDropEnd( m_nSkippedIdx )
        else:
            OnResultEnd( m_nSkippedIdx )

        return

    for i in range(0, NUM_CARD):
        if m_pflsDrop[i].IsPlayMovie():
            m_pflsDrop[i].Update( fElapsed )

        if m_pflsResult[i].IsPlayMovie():
            m_pflsResult[i].Update( fElapsed )

    if m_eState == STATE_FINISH:
        m_fFinishTime += fElapsed

        if m_fFinishTime > ITEMUPGRADECARD_FINISH_TIME:
            m_pOwner.OnCardGuiClose()

def Open(self, bThreeCards) -> "VOID":
    m_bThreeCards = bThreeCards

    ResetCards()

    PositionAlign( GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight() )

    if m_pBackboard:
        m_pBackboard.SwitchDialog( True )

    Show( True )
    RaiseTop()

    if m_bThreeCards:
        GetAlarmManager().AlarmMessage( "DST_ITEMUPGRADE_SELECTCARD" )

    # cards are dealt one after another, the next one starts when the previous lands
    nFirstSlot = m_bThreeCards ? 0 : ITEMUPGRADECARD_SINGLE_SLOT
    PlayFlash( m_pflsDrop[0], ITEMUPGRADECARD_DROP_FLASHFILE, 0, s_anCardSlotX[nFirstSlot] - ITEMUPGRADECARD_DROP_OFFSET_X, ITEMUPGRADECARD_DROP_Y )

def Close(self, arg1) -> "VOID":
    for i in range(0, NUM_CARD):
        StopFlash( m_pflsDrop[i] )
        StopFlash( m_pflsResult[i] )

    m_eState = STATE_NONE
    m_pflsSkipped = None

    if m_pBackboard:
        m_pBackboard.SwitchDialog( False )

    Show( False )

def SetResult(self, wResultMessageCode, byPrevGrade, byGrade, pwszItemName, bGuardStoneUsed) -> "VOID":
    if m_eState != STATE_PACKETWAIT:
        return

    m_wResultMessageCode = wResultMessageCode
    m_byPrevGrade = byPrevGrade
    m_byGrade = byGrade
    m_wstrItemName = pwszItemName ? pwszItemName : L""
    m_bGuardStoneUsed = bGuardStoneUsed

    match wResultMessageCode:
        case ITEM_UPGRADE_RESULT_SUCCESS:
            m_nResultCard = CARD_SUCCESS
            break
        case ITEM_UPGRADE_RESULT_FAIL:
            m_nResultCard = CARD_FAIL
            break
        case _:
            m_nResultCard = CARD_BROKEN
            break

    # the drawn card takes the picked slot, the card that was there moves to its old slot
    nPrevCard = GetCardOnSlot( m_nSelectedSlot )
    if nPrevCard != m_nResultCard:
        m_anCardSlot[nPrevCard] = m_anCardSlot[m_nResultCard]
        m_anCardSlot[m_nResultCard] = m_nSelectedSlot

    for i in range(0, NUM_CARD):
        StopFlash( m_pflsDrop[i] )

        m_pbtnCard[i].SetPosition( s_anCardSlotX[m_anCardSlot[i]], ITEMUPGRADECARD_CARD_Y )

        # the cards moved under the cursor, the hover look comes back on the next mouse move
        m_pbtnCard[i].ClearMouseFocus()

        # the drawn card is replaced by its flip animation, a single card has no others to show
        m_pbtnCard[i].Show( i != m_nResultCard and m_bThreeCards )

    m_eState = STATE_RESULT

    PlayFlash( m_pflsResult[m_nResultCard], s_aszResultFlash[m_nResultCard], m_nResultCard, s_anResultSlotX[m_nSelectedSlot], ITEMUPGRADECARD_RESULT_Y )

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventResize:
        pPacket = SNtlPLEventResize( msg.pData )
        PositionAlign( pPacket.iWidht, pPacket.iHeight )

def PositionAlign(self, nScreenWidth, nScreenHeight) -> "VOID":
    m_pThis.SetPosition( ( nScreenWidth - m_pThis.GetWidth() ) / 2, ( nScreenHeight - m_pThis.GetHeight() ) / 2 )

def ResetCards(self, arg1) -> "VOID":
    m_eState = STATE_DROP
    m_nSelectedSlot = m_bThreeCards ? 0 : ITEMUPGRADECARD_SINGLE_SLOT
    m_fFinishTime = 0.0
    m_pflsSkipped = None

    m_pbtnCancel.Enable( False )
    m_pbtnReSelect.Enable( False )
    m_ppnlSelectEffect.Show( False )

    for i in range(0, NUM_CARD):
        m_anCardSlot[i] = m_bThreeCards ? i : ITEMUPGRADECARD_SINGLE_SLOT

        m_pbtnCard[i].Enable( True )
        m_pbtnCard[i].ClickEnable( True )
        m_pbtnCard[i].ClearMouseFocus()
        m_pbtnCard[i].Show( False )
        m_pbtnCard[i].SetPosition( s_anCardSlotX[m_anCardSlot[i]], ITEMUPGRADECARD_CARD_Y )

        m_ppnlResult[i].Show( False )

        StopFlash( m_pflsDrop[i] )
        StopFlash( m_pflsResult[i] )

def PlayFlash(self, pFlash, pFileName, nIndex, nX, nY) -> "VOID":
    # loaded right before playing, like the other flash dialogs do
    pFlash.SetPosition( nX, nY )

    if not pFlash.Load( pFileName ):
        DBO_WARNING_MESSAGE( "CItemUpgradeCardGui: failed to load " << pFileName << ", its animation is skipped" )

        # a flash that is not loaded never sends its movie end, finish it on the next update
        m_pflsSkipped = pFlash
        m_nSkippedIdx = nIndex
        return

    pFlash.SetFrameCallback( True )
    pFlash.Show( True )
    pFlash.RestartMovie()

def StopFlash(self, pFlash) -> "VOID":
    pFlash.PlayMovie( False )
    pFlash.Show( False )

def OnDropEnd(self, nCardIdx) -> "VOID":
    if m_eState != STATE_DROP:
        return

    StopFlash( m_pflsDrop[nCardIdx] )
    m_pbtnCard[nCardIdx].Show( True )

    if not m_bThreeCards:
        # nothing to pick, the only card is drawn right away
        SelectCard( ITEMUPGRADECARD_SINGLE_SLOT )
        return

    if nCardIdx + 1 < NUM_CARD:
        PlayFlash( m_pflsDrop[nCardIdx + 1], ITEMUPGRADECARD_DROP_FLASHFILE, nCardIdx + 1, s_anCardSlotX[nCardIdx + 1] - ITEMUPGRADECARD_DROP_OFFSET_X, ITEMUPGRADECARD_DROP_Y )
        return

    m_eState = STATE_SELECT
    m_pbtnCancel.Enable( True )

def OnResultEnd(self, nResultCard) -> "VOID":
    if m_eState != STATE_RESULT:
        return

    StopFlash( m_pflsResult[nResultCard] )

    # flip the cards that were not drawn, their disabled surface is their face
    if m_bThreeCards:
        for i in range(0, NUM_CARD):
            if i != nResultCard:
                m_pbtnCard[i].Enable( False )

    m_ppnlResult[nResultCard].SetPosition( s_anCardSlotX[m_nSelectedSlot], ITEMUPGRADECARD_CARD_Y )
    m_ppnlResult[nResultCard].Show( True )

    m_ppnlSelectEffect.SetPosition( s_anEffectSlotX[m_nSelectedSlot], ITEMUPGRADECARD_EFFECT_Y )
    m_ppnlSelectEffect.Show( True )

    ShowResultMessage()

    if m_bGuardStoneUsed and not m_pOwner.HasGuardStone():
        GetAlarmManager().AlarmMessage( "DST_ITEMUPGRADE_EX_GUARD_STONE_ALL_USE" )
        m_pOwner.OnCardGuiClose()
        return

    m_pbtnCancel.Enable( True )

    if m_nResultCard != CARD_BROKEN and m_pOwner.CanRetryUpgrade():
        m_pbtnReSelect.Enable( True )
        m_eState = STATE_REVEALED
    else:
        m_eState = STATE_FINISH
        m_fFinishTime = 0.0

def SelectCard(self, nSlot) -> "VOID":
    m_pbtnCancel.Enable( False )
    m_pbtnReSelect.Enable( False )

    m_nSelectedSlot = nSlot
    m_eState = STATE_PACKETWAIT

    m_pOwner.OnCardSelected()

def ShowResultMessage(self, arg1) -> "VOID":
    nDownValue = m_byPrevGrade - m_byGrade

    match m_wResultMessageCode:
        case ITEM_UPGRADE_RESULT_SUCCESS:
            GetAlarmManager().AlarmMessage( "DST_ITEMUPGRADE_SUCCESS" )
            GetAlarmManager().FormattedAlarmMessage( "DST_ITEMUPGRADE_TEXTDATA", False, None, m_wstrItemName.c_str(), m_byGrade )
        break
        case ITEM_UPGRADE_RESULT_FAIL:
            case ITEM_UPGRADE_RESULT_RESET:
                GetAlarmManager().AlarmMessage( "DST_ITEMUPGRADE_FAIL" )

                if nDownValue > 0:
                    GetAlarmManager().FormattedAlarmMessage( "DST_ITEMUPGRADE_DOWN_VALUE_MSG", False, None, nDownValue )

                if m_wResultMessageCode == ITEM_UPGRADE_RESULT_RESET and m_bGuardStoneUsed:
                    GetAlarmManager().AlarmMessage( "GAME_ITEM_UPGRADE_FAIL_AND_NODEL_BY_CORE" )
                else:
                    GetAlarmManager().FormattedAlarmMessage( "DST_ITEMUPGRADE_TEXTDATA", False, None, m_wstrItemName.c_str(), m_byGrade )
        break
        case ITEM_UPGRADE_RESULT_DESTROY:
            if m_bGuardStoneUsed:
                GetAlarmManager().AlarmMessage( "GAME_ITEM_UPGRADE_FAIL_AND_NODEL_BY_CORE" )
            else:
                GetAlarmManager().FormattedAlarmMessage( "DST_ITEMUPGRADE_BROKEN", False, None, m_wstrItemName.c_str(), m_byPrevGrade )
        break

        case _:
            break

def GetCardOnSlot(self, nSlot) -> "RwInt32":
    for i in range(0, NUM_CARD):
        if m_anCardSlot[i] == nSlot:
            return i

    return CARD_SUCCESS

def OnClickCard1(self, pComponent) -> "VOID":
    if m_eState == STATE_SELECT:
        SelectCard( m_anCardSlot[0] )

def OnClickCard2(self, pComponent) -> "VOID":
    if m_eState == STATE_SELECT:
        SelectCard( m_anCardSlot[1] )

def OnClickCard3(self, pComponent) -> "VOID":
    if m_eState == STATE_SELECT:
        SelectCard( m_anCardSlot[2] )

def OnClickCancel(self, pComponent) -> "VOID":
    if m_eState == STATE_DROP or m_eState == STATE_PACKETWAIT or m_eState == STATE_RESULT:
        return

    m_pOwner.OnCardGuiClose()

def OnClickReSelect(self, pComponent) -> "VOID":
    if m_eState != STATE_REVEALED:
        return

    m_pOwner.OnCardGuiReSelect()

def OnDropEnd1(self, pComponent) -> "VOID":
    OnDropEnd( 0 )

def OnDropEnd2(self, pComponent) -> "VOID":
    OnDropEnd( 1 )

def OnDropEnd3(self, pComponent) -> "VOID":
    OnDropEnd( 2 )

def OnSuccessEnd(self, pComponent) -> "VOID":
    OnResultEnd( CARD_SUCCESS )

def OnFailEnd(self, pComponent) -> "VOID":
    OnResultEnd( CARD_FAIL )

def OnBrokenEnd(self, pComponent) -> "VOID":
    OnResultEnd( CARD_BROKEN )

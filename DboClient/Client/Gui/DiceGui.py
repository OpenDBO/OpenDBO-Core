# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DiceGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/DiceGui.cpp` (555 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DiceGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# dbo
from InfoWndManager import *  # noqa: F403 (it is fine)
from DiceManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)


dDICE_FLASH_NAME = "Dice_play.swf"
dDICE_LIMIT_TIME = ((DBO_MAX_TIME_PARTY_DICE_ITEM/1000))
dDICE_WAIT_FOR_DISAPPEAR = 3. ///< 주사위 숫자가 표시되고 나서 사라지기 까지의 시간


#////////////////////////////////////////////////////////////////////////
#	CActionDiceGui
#////////////////////////////////////////////////////////////////////////

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, byFunctionFlag) -> "RwBool":
    NTL_FUNCTION( "CActionDiceGui::Create" )

    if not CNtlPLGui.Create("", "gui\\Dice.srf", "gui\\ActionDice.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    # 창닫기 버튼
    m_pExitButton = (gui.CButton*)GetComponent( "btnExit" )
    m_slotCloseButton = m_pExitButton.SigClicked().Connect(self, CActionDiceGui.OnClicked_CloseButton)

    # 주사위 플래쉬
    m_pflashDice = (gui.CFlash*)GetComponent("flaDice")
    m_slotMovieEnd = m_pflashDice.SigMovieEnd().Connect( self, CActionDiceGui.OnMovieEnd )
    m_slotFSCallback = m_pflashDice.SigFSCallBack().Connect( self, CActionDiceGui.OnFSCallback )

    # 액션 주사위 설명
    m_pActionDiceExplain = (gui.CStaticBox*)GetComponent("stbActionDiceExplain")

    # 액션 주사위 설명2
    m_pActionDiceExplain2 = (gui.CStaticBox*)GetComponent("stbActionDiceExplain2")
    m_pActionDiceExplain2.SetTextColor( RGB(255, 192, 0) )

    # 주사위를 굴린 숫자
    m_pResultNum = (gui.CStaticBox*)GetComponent("stbResultNum")
    m_pResultNum.CreateFontStd(DEFAULT_FONT, 300, DEFAULT_FONT_ATTR)

    # default value
    m_byFunctionFlag = byFunctionFlag

    if BIT_FLAG_TEST(m_byFunctionFlag, dDICE_FUNCTION_DISABLE_CLOSE_BUTTON):
        m_pExitButton.ClickEnable(False)

    if BIT_FLAG_TEST(m_byFunctionFlag, dDICE_FUNCTION_DISABLE_CLICK_DICE):
        m_pflashDice.Enable(False)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CActionDiceGui::Destroy")

    CheckInfoWindow()
    GetNtlGuiManager().RemoveUpdateFuncWithoutRefCheck( self )

    m_pflashDice.Unload()

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    if IsShow() == False:
        return

    m_pflashDice.Update(fElapsed)

def ReadyDice(self) -> "RwBool":
    if m_bGenerateResultEvent:
        return False

    if m_pflashDice.Load(dDICE_FLASH_NAME) == False:
        DBO_FAIL("Not eixst dice flash file : " << dDICE_FLASH_NAME )
        return False

    rtFlash = m_pflashDice.GetFrameResolution()

    m_pflashDice.SetSize(rtFlash.GetWidth(), rtFlash.GetHeight())

    return True

def SetResultNum(self, byNum) -> "VOID":
    m_byResultNum = byNum

    if BIT_FLAG_TEST(m_byFunctionFlag, dDICE_FUNCTION_DISABLE_CLICK_DICE):
        m_pflashDice.Invoke("gotoAndPlay", "%s", "click")
    else:
        m_pflashDice.Invoke("gotoAndPlay", "%s", "play")

def SetExplain(self, pwcText) -> "VOID":
    m_pActionDiceExplain.SetText(pwcText)

def SetExplain2(self, pwcText) -> "VOID":
    m_pActionDiceExplain2.SetText(pwcText)

def CheckInfoWindow(self) -> "VOID":
    if GetInfoWndManager().GetRequestGui() == DIALOG_DICE_MANAGER:
        GetInfoWndManager().ShowInfoWindow( False )

def OnClicked_CloseButton(self, pComponent) -> "VOID":
    Switch(False)
    GetDiceManager().LineUpDice()

def OnMovieEnd(self, pComponent) -> "VOID":
    # 주사위가 돌아가다가 멈추었을 때
    m_pResultNum.SetText(m_byResultNum)

    # 다시 주사위를 돌리기 위한 초기화
    ReadyDice()

    if False == BIT_FLAG_TEST(m_byFunctionFlag, dDICE_FUNCTION_DISABLE_CLICK_DICE):
        m_pflashDice.Enable(True)
        m_pflashDice.RestartMovie()

    m_bGenerateResultEvent = False
    CDboEventGenerator.DiceResultShow(Logic_GetAvatarHandle(), m_byWorkID, m_byResultNum)

def OnFSCallback(self, pcString, pcString2) -> "VOID":
    if not pcString:
        return

    # 주사위를 클릭했을 때
    CDboEventGenerator.DiceRequestResulttoServer(m_byWorkID)

    m_pResultNum.Clear()
    m_pflashDice.Enable(False)
    m_bGenerateResultEvent = True

def Switch(self, bOpen) -> "VOID":
    if bOpen:
        Show(True)
        GetNtlGuiManager().AddUpdateFunc( self )
    else:
        if m_bGenerateResultEvent:
            # 주사위 플래쉬 애니메이션이 끝나 결과를 보여주기 전에 주사위 GUI를 닫았다
            # 주사위 GUI 외에 주사위 결과를 보여주는 곳(채팅, 말풍선 등)을 위해 이벤트를 보낸다
            CDboEventGenerator.DiceResultShow(Logic_GetAvatarHandle(), m_byWorkID, m_byResultNum)

        CheckInfoWindow()

        Show(False)
        GetNtlGuiManager().RemoveUpdateFuncWithoutRefCheck( self )

        if False == BIT_FLAG_TEST(m_byFunctionFlag, dDICE_FUNCTION_DISABLE_CLICK_DICE):
            m_pflashDice.Enable(True)

        m_pResultNum.Clear()
        m_pflashDice.Unload()
        m_byResultNum = 0
        m_bGenerateResultEvent = False


#////////////////////////////////////////////////////////////////////////
#	CItemDiceGui
#////////////////////////////////////////////////////////////////////////

def __init__(self, pName, byWorkID):
    super().__init__()  # was a C++ initializer list: CDiceGui(pName, byWorkID)
    ,m_fElapsed(0.)
,m_pItemProfile(None)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, byFunctionFlag) -> "RwBool":
    NTL_FUNCTION( "CItemDiceGui::Create" )

    if not CNtlPLGui.Create("", "gui\\Dice.srf", "gui\\ItemDice.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    # 창닫기 버튼
    m_pExitButton = (gui.CButton*)GetComponent( "btnExit" )
    m_slotCloseButton = m_pExitButton.SigClicked().Connect(self, CItemDiceGui.OnClicked_CloseButton)

    # 주사위 플래쉬
    m_pflashDice = (gui.CFlash*)GetComponent("flaDice")
    m_slotMovieEnd = m_pflashDice.SigMovieEnd().Connect( self, CItemDiceGui.OnMovieEnd )
    m_slotFSCallback = m_pflashDice.SigFSCallBack().Connect( self, CItemDiceGui.OnFSCallback )

    # 자동 주사위 설명
    m_pAutoDiceExplain = (gui.CStaticBox*)GetComponent("stbAutoDiceExplain")

    # 주사위를 굴린 숫자
    m_pResultNum = (gui.CStaticBox*)GetComponent("stbResultNum")
    m_pResultNum.CreateFontStd(DEFAULT_FONT, 300, DEFAULT_FONT_ATTR)

    # 아이템 슬롯 배경
    m_srfItemSlot.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "Dice.srf", "srfItemSlot" ) )
    m_srfItemSlot.SetPositionfromParent(228, 18)

    # 주사위 굴리기 시간 제한 배경
    m_srfTimeGaugeBack.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "Dice.srf", "srfTimeGaugeBack" ) )
    m_srfTimeGaugeBack.SetPositionfromParent(21, 73)

    m_slot.Create(m_pThis, DIALOG_DICE_MANAGER, REGULAR_SLOT_ITEM_TABLE)
    m_slot.SetPosition_fromParent(230, 34)

    # 주사위 굴리기 시간 제한
    m_pTimeGauge = (gui.CProgressBar*)GetComponent("TimeGauge")

    # default value
    m_byFunctionFlag = byFunctionFlag

    if BIT_FLAG_TEST(m_byFunctionFlag, dDICE_FUNCTION_DISABLE_CLOSE_BUTTON):
        m_pExitButton.ClickEnable(False)

    if BIT_FLAG_TEST(m_byFunctionFlag, dDICE_FUNCTION_DISABLE_CLICK_DICE):
        m_pflashDice.Enable(False)

    # sig
    m_slotMove = m_pThis.SigMove().Connect( self, CItemDiceGui.OnMove )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CItemDiceGui.OnMouseMove )
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect( self, CItemDiceGui.OnMouseLeave )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CItemDiceGui.OnPaint )

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CItemDiceGui::Destroy")

    CheckInfoWindow()

    GetNtlGuiManager().RemoveUpdateFuncWithoutRefCheck( self )

    m_pflashDice.Unload()

    m_slot.Destroy()

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    if not IsShow():
        return

    m_pflashDice.Update(fElapsed)

    if m_WaitDiceDisappear.bWaitDisappear:
        if m_WaitDiceDisappear.fElapsedDisappear != 0.:
            m_WaitDiceDisappear.fElapsedDisappear -= fElapsed

            if m_WaitDiceDisappear.fElapsedDisappear < 0.:
                m_WaitDiceDisappear.fElapsedDisappear = 0.
                GetDiceManager().Cancel(m_byWorkID)


    if m_fElapsed == dDICE_LIMIT_TIME:
        return

    m_fElapsed += fElapsed
    if m_fElapsed > dDICE_LIMIT_TIME:
        m_fElapsed = dDICE_LIMIT_TIME
        m_WaitDiceDisappear.bWaitDisappear = True


    RwInt32 iMaxRange, iPos

    m_pTimeGauge.GetRange(iPos, iMaxRange)  # iPos는 여기서는 더미로 쓰인다

    iPos = CNtlMath.Interpolation(iMaxRange, 0., m_fElapsed/dDICE_LIMIT_TIME)
    m_pTimeGauge.SetPos(iPos)

def ReadyDice(self) -> "RwBool":
    m_fElapsed = 0.

    m_WaitDiceDisappear.fElapsedDisappear = dDICE_WAIT_FOR_DISAPPEAR
    m_WaitDiceDisappear.bWaitDisappear = False

    m_pflashDice.Enable(True)

    if m_pflashDice.Load(dDICE_FLASH_NAME) == False:
        DBO_FAIL("Not eixst dice flash file : " << dDICE_FLASH_NAME )
        return False

    rtFlash = m_pflashDice.GetFrameResolution()

    m_pflashDice.SetSize(rtFlash.GetWidth(), rtFlash.GetHeight())

    return True

def SetItemData(self, pItemData) -> "VOID":
    if not pItemData:
        DBO_FAIL("Invalid item data pointer")
        return

    m_slot.Clear()

    pItemProfile = pItemData

    if pItemProfile.bNeedToIdentify:
        m_slot.SetSerialType(REGULAR_SLOT_ITEM_NOT_IDENTIFICATION)
    else:
        m_slot.SetSerialType(REGULAR_SLOT_ITEM_TABLE)

    m_slot.SetIcon(pItemProfile.tblidx)
    m_pItemProfile = pItemProfile

def SetExplain(self, pwcText) -> "VOID":
    m_pAutoDiceExplain.SetText(pwcText)

def SetResultNum(self, byNum) -> "VOID":
    m_byResultNum = byNum

    if BIT_FLAG_TEST(m_byFunctionFlag, dDICE_FUNCTION_DISABLE_CLICK_DICE):
        m_pflashDice.Invoke("gotoAndPlay", "%s", "click")
    else:
        m_pflashDice.Invoke("gotoAndPlay", "%s", "play")

def CheckInfoWindow(self) -> "VOID":
    if GetInfoWndManager().GetRequestGui() == DIALOG_DICE_MANAGER:
        GetInfoWndManager().ShowInfoWindow( False )

def OnClicked_CloseButton(self, pComponent) -> "VOID":
    Switch(False)
    GetDiceManager().LineUpDice()

def OnMovieEnd(self, pComponent) -> "VOID":
    # 주사위가 돌아가다가 멈추었을 때
    m_pResultNum.SetText(m_byResultNum)

    if False == BIT_FLAG_TEST(m_byFunctionFlag, dDICE_FUNCTION_DISABLE_CLICK_DICE):
        m_pflashDice.Enable(True)

    m_bGenerateResultEvent = False
    CDboEventGenerator.DiceResultShow(Logic_GetAvatarHandle(), m_byWorkID, m_byResultNum)

def OnFSCallback(self, pcString, pcString2) -> "VOID":
    if not pcString:
        return

    CDboEventGenerator.DiceRequestResulttoServer(m_byWorkID)

    m_pResultNum.Clear()
    m_pflashDice.Enable(False)
    m_bGenerateResultEvent = True

def OnMove(self, iOldX, iOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    m_srfItemSlot.SetPositionbyParent(rtScreen.left, rtScreen.top)
    m_srfTimeGaugeBack.SetPositionbyParent(rtScreen.left, rtScreen.top)
    m_slot.SetParentPosition(rtScreen.left, rtScreen.top)

    CheckInfoWindow()

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    if m_slot.GetSerial() != INVALID_SERIAL_ID:
        if m_slot.PtInRect(nX, nY):
            if GetInfoWndManager().GetRequestGui() == DIALOG_DICE_MANAGER:
                return

            rtScreen = m_pThis.GetScreenRect()

            if m_slot.GetSerialType() == REGULAR_SLOT_ITEM_NOT_IDENTIFICATION:
                GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_UNIDENTIFIED_ITEM, rtScreen.left + m_slot.GetX_fromParent(), rtScreen.top + m_slot.GetY_fromParent(), None, DIALOG_DICE_MANAGER )
            else:
                if m_pItemProfile:
                    GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_PROFILE_ITEM, rtScreen.left + m_slot.GetX_fromParent(), rtScreen.top + m_slot.GetY_fromParent(), m_pItemProfile, DIALOG_DICE_MANAGER )
                else:
                    DBO_FAIL("Invalid item profile")

            return

    GetInfoWndManager().ShowInfoWindow( False )

def OnMouseLeave(self, pComponent) -> "VOID":
    GetInfoWndManager().ShowInfoWindow( False )

def OnPaint(self) -> "VOID":
    m_srfItemSlot.Render()
    m_srfTimeGaugeBack.Render()

    if m_slot.GetSerial() != INVALID_SERIAL_ID:
        m_slot.Paint()

def Switch(self, bOpen) -> "VOID":
    if bOpen:
        Show(True)
        GetNtlGuiManager().AddUpdateFunc( self )
    else:
        if m_bGenerateResultEvent:
            # 주사위 플래쉬 애니메이션이 끝나 결과를 보여주기 전에 주사위 GUI를 닫았다
            # 주사위 GUI 외에 주사위 결과를 보여주는 곳(채팅, 말풍선 등)을 위해 이벤트를 보낸다
            CDboEventGenerator.DiceResultShow(Logic_GetAvatarHandle(), m_byWorkID, m_byResultNum)

        CheckInfoWindow()

        Show(False)
        GetNtlGuiManager().RemoveUpdateFuncWithoutRefCheck( self )

        if False == BIT_FLAG_TEST(m_byFunctionFlag, dDICE_FUNCTION_DISABLE_CLICK_DICE):
            m_pflashDice.Enable(True)

        m_slot.Clear()
        m_pResultNum.Clear()
        m_pflashDice.Unload()
        m_byResultNum = 0
        m_bGenerateResultEvent = False
        m_pItemProfile = None

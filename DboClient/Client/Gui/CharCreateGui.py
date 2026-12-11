# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/CharCreateGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/CharCreateGui.cpp` (354 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from CharCreateGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# sound
from GUISoundDefine import *  # noqa: F403 (it is fine)
# share
from NtlCharacter import *  # noqa: F403 (it is fine)

# presentation
from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from CharStageState import *  # noqa: F403 (it is fine)
from CharMakePartGui import *  # noqa: F403 (it is fine)
from ClassExplainGui import *  # noqa: F403 (it is fine)
from RaceExplainGui import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    dEDGE_ADJUST = 4


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_byRotationState(ER_STOP)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CCharCreateGuiGui::Create" )

    if not CNtlPLGui.Create("", "gui\\CharCreate.srf", "gui\\CharCreate.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    rect: "CRectangle" = None

    # rotate left button
    m_pLeftRotButton = (gui.CButton*)GetComponent("LeftRotButton")
    m_pLeftRotButton.SetClickSound( GSD_SYSTEM_CHARACTER_ROTATE )
    m_slotPressLeftButton = m_pLeftRotButton.SigPressed().Connect( self, CCharCreateGuiGui.OnPress_LeftTurnButton )
    m_slotReleaseLeftButton = m_pLeftRotButton.SigReleased().Connect( self, CCharCreateGuiGui.OnRelease_TurnButton )

    # rotate right button
    m_pRightRotButton = (gui.CButton*)GetComponent("RightRotButton")
    m_pRightRotButton.SetClickSound( GSD_SYSTEM_CHARACTER_ROTATE )
    m_slotPressRightButton = m_pRightRotButton.SigPressed().Connect( self, CCharCreateGuiGui.OnPress_RightTurnButton )
    m_slotReleaseRightButton = m_pRightRotButton.SigReleased().Connect( self, CCharCreateGuiGui.OnRelease_TurnButton )

    # return button
    m_pReturnButton = (gui.CButton*)GetComponent("btnReturn")
    m_pReturnButton.SetTextFocusColor(INFOCOLOR_LOBBY_FOC)
    m_pReturnButton.SetTextDownColor(INFOCOLOR_LOBBY_DOWN)
    m_pReturnButton.SetText(GetDisplayStringManager().GetString("DST_LOBBY_RETURN"))
    m_slotReturnButton = m_pReturnButton.SigClicked().Connect( self, CCharCreateGuiGui.OnClick_ReturnButton )

    # create button
    m_pMakeButton = (gui.CButton*)GetComponent("btnCreateChar")
    m_pMakeButton.SetTextFocusColor(INFOCOLOR_LOBBY_FOC)
    m_pMakeButton.SetTextDownColor(INFOCOLOR_LOBBY_DOWN)
    m_pMakeButton.SetText(GetDisplayStringManager().GetString("DST_LOBBY_MAKE"))
    m_slotMakeButton = m_pMakeButton.SigClicked().Connect( self, CCharCreateGuiGui.OnClick_MakeButton )

    # race Description Gui
    m_pRaceExplainGui = NTL_NEW CRaceExplainGui("RaceExplain")
    m_pRaceExplainGui.Create()
    m_pRaceExplainGui.SetPosition(dEDGE_ADJUST, 53)

    # Class Description Gui
    m_pClassExplainGui = NTL_NEW CClassExplainGui("ClassExplain")
    m_pClassExplainGui.Create()
    m_pClassExplainGui.SetPosition(dEDGE_ADJUST, 364)

    # The class that selects each part of the character
    m_pCharMakePartGui = NTL_NEW CCharMakePartGui("CharMakePart")
    m_pCharMakePartGui.Create(self)

    # Name Back surface
    m_srfNameBack.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "CharCreate.srf", "srfNameBack" ))

    # 'name'
    rect.SetRectWH(415, 692, 60, 14)
    m_pNameStatic = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER )
    m_pNameStatic.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pNameStatic.SetText(GetDisplayStringManager().GetString("DST_STATUS_NAME"))
    m_pNameStatic.Enable(False)

    # 이름 입력란
    m_pNameInput = (gui.CInputBox*)GetComponent( "NameInput" )
    m_pNameInput.SetMaxLength(NTL_MAX_SIZE_CHAR_NAME)
    m_pNameInput.SetCaretSize(dINPUTBOX_CARET_WIDTH, dINPUTBOX_CARET_HEIGHT)
    m_pNameInput.Clear()

    LocateComponent(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())

    # default value
    m_tMouseRol.bPressLeft = False
    m_tMouseRol.iOldX = 0

    # sig
    m_slotMouseDown = m_pThis.SigMouseDown().Connect(self, CCharCreateGuiGui.OnMouseDown )
    m_slotMouseUp = m_pThis.SigMouseUp().Connect(self, CCharCreateGuiGui.OnMouseUp)
    m_slotMouseMove = m_pThis.SigMouseMove().Connect(self, CCharCreateGuiGui.OnMouseMove )
    m_slotCaptureWheelMove = GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Connect( self, CCharCreateGuiGui.OnCaptureWheelMove )
    m_slotCaptureMouseUp = GetNtlGuiManager().GetGuiManager().SigCaptureMouseUp().Connect( self, CCharCreateGuiGui.OnCaptureMouseUp )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CCharCreateGuiGui.OnPaint )

    LinkMsg(g_EventCharStageStateEnter)
    LinkMsg(g_EventCharStageStateExit)
    LinkMsg(g_EventResize)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CCharCreateGuiGui::Destroy")

    if m_pRaceExplainGui:
        m_pRaceExplainGui.Destroy()
        NTL_DELETE(m_pRaceExplainGui)

    if m_pClassExplainGui:
        m_pClassExplainGui.Destroy()
        NTL_DELETE(m_pClassExplainGui)

    if m_pCharMakePartGui:
        m_pCharMakePartGui.Destroy()
        NTL_DELETE(m_pCharMakePartGui)

    UnLinkMsg(g_EventCharStageStateEnter)
    UnLinkMsg(g_EventCharStageStateExit)
    UnLinkMsg(g_EventResize)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def GetInputText(self) -> "WCHAR":
    return m_pNameInput.GetText()

def SwitchDialog(self, bShow) -> "VOID":
    m_pRaceExplainGui.Show(bShow)
    m_pClassExplainGui.Show(bShow)
    m_pCharMakePartGui.Show(bShow)

    Show(bShow)

def EnableButtons(self, bEnable) -> "VOID":
    m_pLeftRotButton .ClickEnable(bEnable)
    m_pRightRotButton .ClickEnable(bEnable)
    m_pReturnButton .ClickEnable(bEnable)
    m_pMakeButton .ClickEnable(bEnable)

def LocateComponent(self, iWidth, iHeight) -> "VOID":
    RwInt32 iXPos, iYPos

    m_pThis.SetPosition(CRectangle(0, 0, iWidth, iHeight))

    m_pCharMakePartGui.SetPosition(iWidth - m_pCharMakePartGui.GetWidth() - dEDGE_ADJUST, 46)

    iButtonCenterX = iWidth/2
    m_pLeftRotButton.SetPosition(iButtonCenterX - 206, iHeight - 194)
    m_pRightRotButton.SetPosition(iButtonCenterX + 206 - m_pRightRotButton.GetWidth(), iHeight - 194)

    iXPos = iButtonCenterX - m_srfNameBack.GetWidth()/2
    iYPos = iHeight - 84
    m_srfNameBack.SetPosition(iXPos, iYPos)

    m_pNameStatic .SetPosition(iXPos + 5, iYPos + 22)
    m_pNameInput .SetPosition(iXPos + 75, iYPos + 24)
    m_pReturnButton .SetPosition(iWidth - 185, iHeight - 75)
    m_pMakeButton .SetPosition(iXPos + 215, iYPos + 17)

def OnPress_LeftTurnButton(self, pComponent) -> "VOID":
    if GetCharStageState().GetCurrentState() != CHAR_STATE_MAKE_IDLE:
        return

    m_byRotationState = ER_TURN_LEFT
    CDboEventGenerator.LobbyEvent(LMT_ROTATION_LEFT, 100.0)

def OnPress_RightTurnButton(self, pComponent) -> "VOID":
    if GetCharStageState().GetCurrentState() != CHAR_STATE_MAKE_IDLE:
        return

    m_byRotationState = ER_TURN_RIGHT
    CDboEventGenerator.LobbyEvent(LMT_ROTATION_RIGHT, 100.0)

def OnRelease_TurnButton(self, pComponent) -> "VOID":
    if GetCharStageState().GetCurrentState() != CHAR_STATE_MAKE_IDLE:
        return

    m_byRotationState = ER_STOP
    CDboEventGenerator.LobbyEvent(LMT_ROTATION_STOP)

def OnClick_MakeButton(self, pComponent) -> "VOID":
    if GetCharStageState().GetCurrentState() != CHAR_STATE_MAKE_IDLE:
        return

    GetAlarmManager().AlarmMessage("DST_LOBBY_ADD_CHARACTER")

def OnClick_ReturnButton(self, pComponent) -> "VOID":
    if GetCharStageState().GetCurrentState() != CHAR_STATE_MAKE_IDLE:
        return

    GetCharStageState().ChangeState(CHAR_STATE_MAKE_EXIT)

def OnMouseDown(self, key) -> "VOID":
    if key.m_nID != UD_LEFT_BUTTON:
        return

    m_tMouseRol.bPressLeft = True
    m_tMouseRol.iOldX = key.m_fX

def OnMouseUp(self, key) -> "VOID":
    if key.m_nID != UD_LEFT_BUTTON:
        return

    m_tMouseRol.bPressLeft = False

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    if not m_tMouseRol.bPressLeft:
        return

    if m_tMouseRol.iOldX == nX:
        return

    fDeltaAngle = (nX - m_tMouseRol.iOldX) * 1.5
    CDboEventGenerator.LobbyEvent(LMT_ROTATION, fDeltaAngle)

    m_tMouseRol.iOldX = nX

def OnCaptureWheelMove(self, nFlag, sDelta, pos) -> "VOID":
    if not IsShow():
        return

    if sDelta < 0:
        CDboEventGenerator.LobbyEvent(LMT_ZOOM_OUT)
    else:
        CDboEventGenerator.LobbyEvent(LMT_ZOOM_IN)

def OnCaptureMouseUp(self, key) -> "VOID":
    if key.m_nID != UD_LEFT_BUTTON:
        return

    m_tMouseRol.bPressLeft = False

def OnPaint(self) -> "VOID":
    m_srfNameBack.Render()

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CCharCreateGuiGui::HandleEvents")

    if msg.Id == g_EventCharStageStateEnter:
        pEvent = SDboEventCharStageStateEnter( msg.pData )

        if pEvent.byState == CHAR_STATE_MAKE_IDLE:
            EnableButtons(True)
        else:
            EnableButtons(False)

        if pEvent.byState == CHAR_STATE_MAKE_ENTER:
            m_pNameInput.Clear()
            SwitchDialog(True)
    elif msg.Id == g_EventCharStageStateExit:
        pEvent = SDboEventCharStageStateExit( msg.pData )
        if pEvent.byState == CHAR_STATE_MAKE_EXIT:
            m_byRotationState = ER_STOP
            CDboEventGenerator.LobbyEvent(LMT_ROTATION_FOREWARD)

            if GetCharStageState().GetReservateState() == CHAR_STATE_RETURN_LOGIN:  # this is kind of useless.. To do
                CDboEventGenerator.LobbyEvent(LMT_DESTORY_LOBBY_AVATAR)
                CDboEventGenerator.LobbyEvent(LMT_DESTORY_LOBBY_WORLD)

            SwitchDialog(False)
    elif msg.Id == g_EventResize:
        pEvent = SNtlPLEventResize( msg.pData )
        LocateComponent(pEvent.iWidht, pEvent.iHeight)

    NTL_RETURNVOID()

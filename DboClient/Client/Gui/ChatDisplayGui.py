# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ChatDisplayGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/ChatDisplayGui.cpp` (844 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from ChatDisplayGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from ChatReceiver import *  # noqa: F403 (it is fine)
from ChatGui import *  # noqa: F403 (it is fine)
from DialogPriority import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from CursorManager import *  # noqa: F403 (it is fine)

dMOUSE_CHECK_SIZE = 15

dDEFAULT_ALPHA = 1
dMAX_ALPHA = (255 - dDEFAULT_ALPHA)
dMIN_ALPHA = (1 - dDEFAULT_ALPHA)

dTIME_CHANGE_DELAY_ALPHA = .5f
dTIME_CHANGE_ALPHA = .5f


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_pChatGui(None)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, pChatGui) -> "RwBool":
    NTL_FUNCTION( "CChatDisplayGui::Create" )

    if not CNtlPLGui.Create("", "gui\\ChatDisplay.srf", "gui\\ChatDisplay.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_CHATTING)

    m_pChatGui = pChatGui

    # Output line
    m_pOutDisplay = (gui.COutputBox*)GetComponent("outputDisplay")
    m_pOutDisplay.SetLineSpace(CHAT_DISP_LINE_GAP)
    m_pOutDisplay.SetMaxLine(CHAT_DISP_MAX_LINE)

    # 占쏙옙占싹댐옙 占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙튼
    m_pLastButton = (gui.CButton*)GetComponent("btnLastButton")
    m_slotLastButton = m_pLastButton.SigClicked().Connect(self, CChatDisplayGui.OnClicked_LastButton)

    # init value
    m_ResizingInfo.eType = INVALID_RESIZE_TYPE

    m_AlphaInfo.binCleintRect = False
    m_AlphaInfo.byAlphaWeight = 100
    m_Tracking.bTracking = False

    m_bLock = True

    m_tPositionInfo.iOldScreenHeight= 0

    Component_Locate()
    SetAlpha(m_AlphaInfo.byAlphaWeight)

    for i in range(0, NUM_ALL_CHAT_TYPE):
        m_EnableLogType[i] = False

    # sig
    m_hMouseMove = CInputHandler.GetInstance().LinkMouseMove(self, CChatDisplayGui.MouseMoveHandler)
    m_hMouseUp = CInputHandler.GetInstance().LinkMouseUp(self, CChatDisplayGui.MouseUpHandler)
    m_slotCaptureWheelMove = GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Connect( self, CChatDisplayGui.OnCaptureWheelMove )

    m_slotMouseDown = m_pThis.SigMouseDown().Connect( self, CChatDisplayGui.OnMouseDown )
    m_slotMouseUp = m_pThis.SigMouseUp().Connect( self, CChatDisplayGui.OnMouseUp )
    m_slotMove = m_pThis.SigMove().Connect( self, CChatDisplayGui.OnMove )
    m_slotResize = m_pThis.SigResize().Connect( self, CChatDisplayGui.OnResize )
    m_slotMoveEnter = m_pThis.SigMouseEnter().Connect( self, CChatDisplayGui.OnMouseEnter )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CChatDisplayGui.OnMouseMove )
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect( self, CChatDisplayGui.OnMouseLeave )

    m_slotOutPutMouseDown = m_pOutDisplay.SigMouseDown().Connect( self, CChatDisplayGui.OnMouseDown )
    m_slotOutPutMouseUp = m_pOutDisplay.SigMouseUp().Connect( self, CChatDisplayGui.OnMouseUp )
    m_slotOutPutMoveEnter = m_pOutDisplay.SigMouseEnter().Connect( self, CChatDisplayGui.OnMouseEnter )
    m_slotOutPutMouseMove = m_pOutDisplay.SigMouseMove().Connect( self, CChatDisplayGui.OnMouseMove )
    m_slotOutPutMouseLeave = m_pOutDisplay.SigMouseLeave().Connect( self, CChatDisplayGui.OnMouseLeave )

    m_slotPaint = m_pThis.SigPaint().Connect( self, CChatDisplayGui.OnPaint )


    LinkMsg(g_EventResize)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CChatDisplayGui::Destroy")

    CInputHandler.GetInstance().UnLinkMouseMove(m_hMouseMove)
    CInputHandler.GetInstance().UnLinkMouseUp(m_hMouseUp)
    GetNtlGuiManager().RemoveUpdateFuncWithoutRefCheck( self )

    GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Disconnect( m_slotCaptureWheelMove )

    UnLinkMsg(g_EventResize)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    if m_AlphaInfo.byAlpha == dMAX_ALPHA:
        return

    m_AlphaInfo.fElapsed += fElapsed

    if m_AlphaInfo.fElapsed < dTIME_CHANGE_DELAY_ALPHA:
        return

    if m_AlphaInfo.fElapsed >= dTIME_CHANGE_DELAY_ALPHA + dTIME_CHANGE_ALPHA:
        m_AlphaInfo.fElapsed = dTIME_CHANGE_DELAY_ALPHA + dTIME_CHANGE_ALPHA


    fDeltaTime = (m_AlphaInfo.fElapsed - dTIME_CHANGE_DELAY_ALPHA) / dTIME_CHANGE_ALPHA
    iMinAlpha = m_AlphaInfo.byAlphaWeight
    iMaxAlpha = (dMAX_ALPHA * (m_AlphaInfo.byAlphaWeight * 0.05))
    iMinAlpha = min(iMinAlpha, dMAX_ALPHA)
    iMaxAlpha = min(iMaxAlpha, dMAX_ALPHA)

    byAlpha = CNtlMath.Interpolation(iMinAlpha, iMaxAlpha, fDeltaTime)

    SetAlpha(byAlpha)

def SetAlpha(self, byAlpha) -> "VOID":
    m_AlphaInfo.byAlpha = byAlpha
    m_pThis.SetAlpha(m_AlphaInfo.byAlpha + dDEFAULT_ALPHA)

def Component_Locate(self) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()
    rtOutDisplay = m_pOutDisplay.GetPosition()
    iButtonHeight = m_pLastButton.GetHeight()

    rtOutDisplay.right = rtScreen.GetWidth() - rtOutDisplay.left
    rtOutDisplay.bottom = rtScreen.GetHeight()

    m_pOutDisplay.SetPosition(rtOutDisplay)
    m_pLastButton.SetPosition(5, rtScreen.GetHeight() - iButtonHeight - 5)

def Show(self, bShow) -> "VOID":
    if not bShow:
        CursorCheck()
        m_ResizingInfo.eType = INVALID_RESIZE_TYPE
        m_Tracking.bTracking = False

    CNtlPLGui.Show(bShow)

def AddText(self, byChatType, pwcText) -> "VOID":
    if byChatType >= NUM_ALL_CHAT_TYPE:
        return

    if m_EnableLogType[byChatType] == False:
        return

    uiColor: "RwUInt32" = None

    match byChatType:
        case CHAT_TYPE_GENERAL:
            uiColor = CHATGUI_COLOR_GLOBAL
            break
        case CHAT_TYPE_WHISPER:
            uiColor = CHATGUI_COLOR_WHISPER
            break
        case CHAT_TYPE_PARTY:
            uiColor = CHATGUI_COLOR_PARTY
            break
        case CHAT_TYPE_GUILD:
            uiColor = CHATGUI_COLOR_GUILD
            break
        case CHAT_TYPE_TRADE:
            uiColor = CHATGUI_COLOR_TRADE
            break
        case CHAT_TYPE_FIND_PARTY:
            uiColor = CHATGUI_COLOR_FIND_PARTY
            break
        case CHAT_TYPE_SHOUT:
            uiColor = CHATGUI_COLOR_SHOUT
            break
        case CHAT_TYPE_SYSTEM:
            uiColor = CHATGUI_COLOR_SYSTEM_WARN
            break
        case CHAT_TYPE_NOTIFY:
            uiColor = CHATGUI_COLOR_SYSTEM_NOTICE
            break
        case _:
            DBO_FAIL("Wrong Chat type : " << byChatType)
            uiColor = CHATGUI_COLOR_GLOBAL
            break

    m_pOutDisplay.AddText(pwcText, uiColor)

def AddText(self, byChatType, pwcText, uiColor) -> "VOID":
    if byChatType >= NUM_ALL_CHAT_TYPE:
        return

    if m_EnableLogType[byChatType] == False:
        return

    m_pOutDisplay.AddText(pwcText, uiColor)

def Refresh(self) -> "VOID":
    m_pOutDisplay.Clear()

    pChatReceiver = m_pChatGui.GetReceiver()

    it_ChatLog = pChatReceiver.Begin()
    while True:  # was: for(; it_ChatLog != pChatReceiver->End() ; ++it_ChatLog)  TODO(snake): figure out what this loop does
        pChatLog = *it_ChatLog

        if m_EnableLogType[pChatLog.byChatType]:
            AddText(pChatLog.byChatType, pChatLog.wstrString.c_str())

def SetAlphaWeight(self, byAlpha) -> "VOID":
    m_AlphaInfo.byAlphaWeight = byAlpha
    SetAlpha(byAlpha)

def EnableLogType(self, eType, bEnable) -> "VOID":
    if eType >= NUM_ALL_CHAT_TYPE:
        return

    m_EnableLogType[eType] = bEnable

def Lock(self, bLock) -> "VOID":
    m_bLock = bLock

    pScrollbar = m_pOutDisplay.GetVerticalScrollBar()
    pScrollbar.Show(not m_bLock)
    Enable(not m_bLock)

def PageUp(self) -> "VOID":
    for i in range(0, m_pOutDisplay.GetVisibleLineCount()):
        m_pOutDisplay.PrevLine()

def PageDown(self) -> "VOID":
    for i in range(0, m_pOutDisplay.GetVisibleLineCount()):
        m_pOutDisplay.NextLine()

def CheckResizePosition(self, iX, iY) -> "CChatDisplayGui.eResizeType":
    rtScreen = m_pThis.GetScreenRect()
    rtRect: "CRectangle" = None

    # 占쏙옙占쏙옙
    rtRect = rtScreen
    rtRect.left = rtRect.right - dMOUSE_CHECK_SIZE
    rtRect.bottom = rtScreen.top + dMOUSE_CHECK_SIZE

    if rtRect.PtInRect(iX, iY):
        return RESIZE_TYPE_RIGHT_TOP

    # 占쏙옙占싹댐옙
    rtRect = rtScreen
    rtRect.left = rtRect.right - dMOUSE_CHECK_SIZE
    rtRect.top = rtScreen.bottom - dMOUSE_CHECK_SIZE

    if rtRect.PtInRect(iX, iY):
        return RESIZE_TYPE_RIGHT_BOTTOM

    # ���
    rtRect = rtScreen
    rtRect.bottom = rtScreen.top + dMOUSE_CHECK_SIZE

    if rtRect.PtInRect(iX, iY):
        return RESIZE_TYPE_TOP

    # 占싹댐옙
    rtRect = rtScreen
    rtRect.top = rtScreen.bottom - dMOUSE_CHECK_SIZE

    if rtRect.PtInRect(iX, iY):
        return RESIZE_TYPE_BOTTOM

    # 占쏙옙占쏙옙
    rtRect = rtScreen
    rtRect.left = rtScreen.right - dMOUSE_CHECK_SIZE

    if rtRect.PtInRect(iX, iY):
        return RESIZE_TYPE_RIGHT

    return INVALID_RESIZE_TYPE

def CursorCheck(self) -> "VOID":
    if GetDialogManager().IsMode(DIALOGMODE_UNKNOWN) != False:
        byCursorState = GetCursorManager().GetCursorState()

        if byCursorState == CCursorManager.CS_CHAT_RESIZE_HORI or byCursorState == CCursorManager.CS_CHAT_RESIZE_VERT or byCursorState == CCursorManager.CS_CHAT_RESIZE_RIGHTUP or byCursorState == CCursorManager.CS_CHAT_RESIZE_RIGHTDOWN:
            GetCursorManager().SetDesignatedCursor( CCursorManager.CS_INVALID_CURSOR )


def ResizeDisplay(self, iCurMouseX, iCurMouseY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()
    iNewX = iCurMouseX - m_ResizingInfo.iConfirmXPos
    iNewY = iCurMouseY - m_ResizingInfo.iConfirmYPos

    # 占쏙옙占쏙옙 占쏙옙占쏙옙
    if m_ResizingInfo.eType == RESIZE_TYPE_TOP or m_ResizingInfo.eType == RESIZE_TYPE_RIGHT_TOP:
        rtScreen.top += iNewY

        if (rtScreen.bottom - rtScreen.top) < CHAT_DISP_MINIMUM_HEIGHT:
            # 占쌍쇽옙 크占쏙옙
            iRealTop = rtScreen.bottom - CHAT_DISP_MINIMUM_HEIGHT
            iNewY += iRealTop - rtScreen.top
            rtScreen.top = iRealTop
        elif (rtScreen.bottom - rtScreen.top) > CHAT_DISP_MAXIMUM_HEIGHT:
            # 占쌍댐옙 크占쏙옙
            iRealTop = rtScreen.bottom - CHAT_DISP_MAXIMUM_HEIGHT
            iNewY += iRealTop - rtScreen.top
            rtScreen.top = iRealTop
    elif m_ResizingInfo.eType == RESIZE_TYPE_RIGHT_BOTTOM or m_ResizingInfo.eType == RESIZE_TYPE_BOTTOM:
        rtScreen.bottom += iNewY

        if (rtScreen.bottom - rtScreen.top) < CHAT_DISP_MINIMUM_HEIGHT:
            # 占쌍쇽옙 크占쏙옙
            iRealBottom = rtScreen.top + CHAT_DISP_MINIMUM_HEIGHT
            iNewY += iRealBottom - rtScreen.bottom
            rtScreen.bottom = iRealBottom
        elif (rtScreen.bottom - rtScreen.top) > CHAT_DISP_MAXIMUM_HEIGHT:
            # 占쌍댐옙 크占쏙옙
            iRealBottom = rtScreen.top + CHAT_DISP_MAXIMUM_HEIGHT
            iNewY += iRealBottom - rtScreen.bottom
            rtScreen.bottom = iRealBottom

    # 占쏙옙占쏙옙 占쏙옙占쏙옙
    if m_ResizingInfo.eType == RESIZE_TYPE_RIGHT_TOP or m_ResizingInfo.eType == RESIZE_TYPE_RIGHT or m_ResizingInfo.eType == RESIZE_TYPE_RIGHT_BOTTOM:
        rtScreen.right += iNewX

        if (rtScreen.right - rtScreen.left) < CHAT_DISP_MINIMUM_WIDTH:
            # 占쌍쇽옙 크占쏙옙
            iRealRight = rtScreen.left + CHAT_DISP_MINIMUM_WIDTH
            iNewX += iRealRight - rtScreen.right
            rtScreen.right = iRealRight
        elif (rtScreen.right - rtScreen.left) > CHAT_DISP_MAXIMUM_WIDTH:
            # 占쌍댐옙 크占쏙옙
            iRealRight = rtScreen.left + CHAT_DISP_MAXIMUM_WIDTH
            iNewX += iRealRight - rtScreen.right
            rtScreen.right = iRealRight

    # 占쏙옙占쏙옙占쏘가 占쏙옙占쏙옙占쏙옙 占실억옙占승곤옙
    if GetPosition() != rtScreen:
        if m_byDisplayGuiIndex == 0:
            # 채占쏙옙 占쌉뤄옙창占쏙옙 占쏙옙占쏙옙占쏘를 占쏙옙占쏙옙 占쏙옙占쏙옙占싼댐옙
            pChatGui = CChatGui( GetDialogManager().GetDialog(DIALOG_CHAT) )
            rtChatScreen = pChatGui.GetPosition()

            rtChatScreen.right = rtChatScreen.left + rtScreen.GetWidth()

            rtChatScreen.SetRect(rtChatScreen.left, rtChatScreen.top, rtChatScreen.right, rtChatScreen.bottom)
            pChatGui.SetPosition(rtChatScreen)

            SetPosition(rtScreen)
        else:
            SetPosition(rtScreen)

        if m_ResizingInfo.eType == RESIZE_TYPE_TOP or m_ResizingInfo.eType == RESIZE_TYPE_RIGHT_TOP or m_ResizingInfo.eType == RESIZE_TYPE_RIGHT_BOTTOM or m_ResizingInfo.eType == RESIZE_TYPE_BOTTOM:
            m_ResizingInfo.iConfirmYPos += iNewY

        if m_ResizingInfo.eType == RESIZE_TYPE_RIGHT_TOP or m_ResizingInfo.eType == RESIZE_TYPE_RIGHT or m_ResizingInfo.eType == RESIZE_TYPE_RIGHT_BOTTOM:
            m_ResizingInfo.iConfirmXPos += iNewX

def Event_MouseEnter(self) -> "VOID":
    GetNtlGuiManager().AddUpdateFunc( self )
    m_AlphaInfo.fElapsed = 0.
    m_AlphaInfo.binCleintRect = True

def Event_MouseLeave(self) -> "VOID":
    GetNtlGuiManager().RemoveUpdateFuncWithoutRefCheck( self )
    SetAlpha(m_AlphaInfo.byAlphaWeight)

    m_AlphaInfo.binCleintRect = False

def OnClicked_LastButton(self, pComponent) -> "VOID":
    m_pOutDisplay.LastLine()

def MouseMoveHandler(self, uiMouseData) -> "RwInt32":
    # GUI占쏙옙 占쏙옙커占쏙옙占쏙옙 占쏙옙占신놂옙 채占쏙옙창占쏙옙 Enable 占쏙옙占승울옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占싹듸옙占쏙옙
    # InputHandler占쏙옙占쏙옙 占쏙옙占쏙옙 占싱븝옙트占쏙옙 占쌨아듸옙占싸댐옙
    if not IsShow():
        return 1

    pMouseData = uiMouseData

    if m_pThis.PosInRect( pMouseData.iPosX, pMouseData.iPosY ) == gui.CComponent.INRECT:
        pFocusComponent = m_pThis.GetParent().GetChildComponentReverseAt( pMouseData.iPosX, pMouseData.iPosY )
        if pFocusComponent != None:
            if pFocusComponent != m_pThis:
                return 1

        if not m_AlphaInfo.binCleintRect:
            Event_MouseEnter()
    else:
        if m_ResizingInfo.eType != INVALID_RESIZE_TYPE:
            return 1

        if m_AlphaInfo.binCleintRect:
            Event_MouseLeave()

    return 1

def MouseUpHandler(self, uiMouseData) -> "RwInt32":
    pMouseData = uiMouseData

    if BIT_FLAG_TEST(pMouseData.uiFlags, MF_LBUTTON):
        return 1

    if m_ResizingInfo.eType == INVALID_RESIZE_TYPE:
        return 1

    m_Tracking.bTracking = False
    m_pThis.ReleaseMouse()
    GetDialogManager().OffMode()
    m_ResizingInfo.eType = INVALID_RESIZE_TYPE

    Component_Locate()

    return 1

def OnCaptureWheelMove(self, iFlag, sDelta, pos) -> "VOID":
    if not IsShow():
        return

    if m_pThis.GetParent().GetChildComponentReverseAt(pos.x, pos.y) != m_pThis:
        return

    if m_pThis.PosInRect( pos.x, pos.y ) != gui.CComponent.INRECT:
        return

    if sDelta < 0:
        m_pOutDisplay.NextLine()
    else:
        m_pOutDisplay.PrevLine()

    CDboEventGenerator.DialogEvent(DIALOGEVENT_SKIP_MOUSE_WHEEL, DIALOG_CHAT)

def OnMouseDown(self, key) -> "VOID":
    if GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_TUTORIAL):
        return

    if GetIconMoveManager().IsActive():
        return

    if GetDialogManager().IsMode(DIALOGMODE_UNKNOWN) == False:
        return

    if key.m_nID != UD_LEFT_BUTTON:
        return

    rtRect: "CRectangle" = None
    rtScreen = m_pThis.GetScreenRect()

    m_ResizingInfo.iConfirmXPos = CMouse.m_nX
    m_ResizingInfo.iConfirmYPos = CMouse.m_nY
    m_ResizingInfo.iConfirmWidth = rtScreen.GetWidth()
    m_ResizingInfo.iConfirmHeight = rtScreen.GetHeight()


    if m_ResizingInfo.eType != INVALID_RESIZE_TYPE:
        m_ResizingInfo.eType = INVALID_RESIZE_TYPE
        return

    if m_bLock:
        return


    eRESIZE_TYPE = CheckResizePosition(m_ResizingInfo.iConfirmXPos, m_ResizingInfo.iConfirmYPos)
    match eRESIZE_TYPE:
        case RESIZE_TYPE_RIGHT_TOP:
            # 占쏙옙占쏙옙
            m_ResizingInfo.eType = RESIZE_TYPE_RIGHT_TOP
            m_pThis.CaptureMouse()
            GetDialogManager().OnMode(DIALOGMODE_CHATTING_RESIZE_RIGHTUP)
            return
        case RESIZE_TYPE_RIGHT_BOTTOM:
            # 占쏙옙占싹댐옙
            if m_byDisplayGuiIndex == 0:
                return

            m_ResizingInfo.eType = RESIZE_TYPE_RIGHT_BOTTOM
            m_pThis.CaptureMouse()
            GetDialogManager().OnMode(DIALOGMODE_CHATTING_RESIZE_RIGHTDOWN)
            return
        case RESIZE_TYPE_TOP:
            # ���
            m_ResizingInfo.eType = RESIZE_TYPE_TOP
            m_pThis.CaptureMouse()
            GetDialogManager().OnMode(DIALOGMODE_CHATTING_RESIZE_HORI)
            return
        case RESIZE_TYPE_BOTTOM:
            # 占싹댐옙
            if m_byDisplayGuiIndex == 0:
                return

            m_ResizingInfo.eType = RESIZE_TYPE_BOTTOM
            m_pThis.CaptureMouse()
            GetDialogManager().OnMode(DIALOGMODE_CHATTING_RESIZE_HORI)
            return
        case RESIZE_TYPE_RIGHT:
            # 占쏙옙占쏙옙
            m_ResizingInfo.eType = RESIZE_TYPE_RIGHT
            m_pThis.CaptureMouse()
            GetDialogManager().OnMode(DIALOGMODE_CHATTING_RESIZE_VERT)
            return
        case INVALID_RESIZE_TYPE:
            break
        case _:
            DBO_FAIL("Invalid resize position type")


    # ChatDisplay占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙 占쌍댐옙占쏙옙...
    if not m_bLock:
        m_Tracking.bTracking = True
        m_Tracking.iCapturedX = CMouse.m_nX
        m_Tracking.iCapturedY = CMouse.m_nY
        m_pThis.CaptureMouse()

def OnMouseUp(self, key) -> "VOID":
    if key.m_nID != UD_LEFT_BUTTON:
        return

    m_Tracking.bTracking = False
    m_pThis.ReleaseMouse()
    GetDialogManager().OffMode()

    if m_ResizingInfo.eType == INVALID_RESIZE_TYPE:
        return

    m_ResizingInfo.eType = INVALID_RESIZE_TYPE

    Component_Locate()

def OnMove(self, iOldX, iOldY) -> "VOID":
    m_tPositionInfo.iOldScreenHeight = GetDboGlobal().GetScreenHeight()
    Component_Locate()

def OnResize(self, iOldW, iOldH) -> "VOID":
    Component_Locate()

def OnMouseEnter(self, pComponent) -> "VOID":
    if m_AlphaInfo.binCleintRect:
        return

    rtScreen = m_pThis.GetScreenRect()
    if rtScreen.PtInRect(CMouse.m_nX, CMouse.m_nY):
        Event_MouseEnter()

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    if m_bLock:
        return

    if m_ResizingInfo.eType == INVALID_RESIZE_TYPE:
        if GetDialogManager().IsMode(DIALOGMODE_UNKNOWN) == False:
            return

        rtScreen = m_pThis.GetScreenRect()
        eType = CheckResizePosition(rtScreen.left + nX, rtScreen.top + nY)

        match eType:
            case RESIZE_TYPE_TOP:
                GetCursorManager().SetDesignatedCursor( CCursorManager.CS_CHAT_RESIZE_HORI )
                break
            case RESIZE_TYPE_BOTTOM:
                if m_byDisplayGuiIndex == 0:
                    break

                GetCursorManager().SetDesignatedCursor( CCursorManager.CS_CHAT_RESIZE_HORI )
                break
            case RESIZE_TYPE_RIGHT_TOP:
                GetCursorManager().SetDesignatedCursor( CCursorManager.CS_CHAT_RESIZE_RIGHTUP )
                break
            case RESIZE_TYPE_RIGHT:
                GetCursorManager().SetDesignatedCursor( CCursorManager.CS_CHAT_RESIZE_VERT )
                break
            case RESIZE_TYPE_RIGHT_BOTTOM:
                if m_byDisplayGuiIndex == 0:
                    break

                GetCursorManager().SetDesignatedCursor( CCursorManager.CS_CHAT_RESIZE_RIGHTDOWN )
                break
            case INVALID_RESIZE_TYPE:
                GetCursorManager().SetDesignatedCursor( CCursorManager.CS_INVALID_CURSOR )
                break
            case _:
                NTL_ASSERT(False, "CChatDisplayGui::OnMouseMove, Wrong resize type")
                break
    else:
        ResizeDisplay(CMouse.m_nX, CMouse.m_nY)

    if m_Tracking.bTracking:
        if m_Tracking.iCapturedX != CMouse.m_nX or m_Tracking.iCapturedY != CMouse.m_nY:


            if m_byDisplayGuiIndex == 0:
                pChatGui = CChatGui( GetDialogManager().GetDialog(DIALOG_CHAT) )
                if not pChatGui:
                    return

                # 채占쏙옙占쏙옙 占쌉뤄옙占싹댐옙 창占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占싸댐옙
                rtChatScreen = pChatGui.GetPosition()
                iX = rtChatScreen.left + (CMouse.m_nX - m_Tracking.iCapturedX)
                iY = rtChatScreen.top + (CMouse.m_nY - m_Tracking.iCapturedY)

                pChatGui.SetPosition(iX, iY)
            else:
                rtScreen = m_pThis.GetScreenRect()
                iX = rtScreen.left + (CMouse.m_nX - m_Tracking.iCapturedX)
                iY = rtScreen.top + (CMouse.m_nY - m_Tracking.iCapturedY)

                SetPosition(iX, iY)


            m_Tracking.iCapturedX = CMouse.m_nX
            m_Tracking.iCapturedY = CMouse.m_nY

def OnMouseLeave(self, pComponent) -> "VOID":
    CursorCheck()

    if not m_AlphaInfo.binCleintRect:
        return

    if m_ResizingInfo.eType != INVALID_RESIZE_TYPE:
        return

    rtScreen = m_pThis.GetScreenRect()
    if rtScreen.PtInRect(CMouse.m_nX, CMouse.m_nY):
        if m_pThis.GetParent().GetChildComponentReverseAt(CMouse.m_nX, CMouse.m_nY) == m_pThis:
            return

    Event_MouseLeave()

def OnPaint(self) -> "VOID":
    pass  # TODO(snake): port the rest of this

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CChatDisplayGui::HandleEvents")

    if msg.Id == g_EventResize:
        if m_byDisplayGuiIndex == 0:
            NTL_RETURNVOID()

        RwInt32 iNewX, iNewY
        rtScreen = m_pThis.GetScreenRect()
        iCleintWidth = GetDboGlobal().GetScreenWidth()
        iCleintHeight = GetDboGlobal().GetScreenHeight()

        if abs(rtScreen.left) < 100:
            iNewX = dDIALOG_CLEINT_EDGE_GAP
        else:
            if rtScreen.right >= iCleintWidth:
                iNewX = iCleintWidth - 150
            else:
                iNewX = rtScreen.left

        iNewY = rtScreen.top + (iCleintHeight - m_tPositionInfo.iOldScreenHeight)

        if iNewX != rtScreen.left or iNewY != rtScreen.top:
            m_pThis.SetPosition(iNewX, iNewY)

    NTL_RETURNVOID()

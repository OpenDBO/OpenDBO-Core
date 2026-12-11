# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/MsgBoxGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/MsgBoxGui.cpp` (776 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from MsgBoxGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSysEvent import *  # noqa: F403 (it is fine)
from NtlStringUtil import *  # noqa: F403 (it is fine)

# presenation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from InputActionMap import *  # noqa: F403 (it is fine)

# shared
from NtlTeleport import *  # noqa: F403 (it is fine)

# dbo
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboPacketGenerator import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from ChatGui import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from MsgBoxManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)


class Anonymous:  # namespace (namespaces are just classes if you squint)
    # dojo war boxes whose custom buttons are plain ok / cancel buttons
    def IsDojoScrambleMsgBox(strStringID) -> "bool":
        return strStringID == "DST_DOJO_SCRAMBLE_ASK_CHALLENGE" or
        strStringID == "DST_DOJO_SCRAMBLE_ACCEPT_CHALLENGE" or
        strStringID == "DST_DOJO_SCRAMBLE_ASK_TELEPORT"

    # custom cancel buttons are DST_MSG_BTN_CANCEL or named ..._CANCEL_BTN
    def IsCancelButton(strButton) -> "bool":
        strCancelSuffix = "_CANCEL_BTN"

        if strButton == "DST_MSG_BTN_CANCEL":
            return True

        return strButton.size() > strCancelSuffix.size() and
        strButton.compare(strButton.size() - strCancelSuffix.size(), strCancelSuffix.size(), strCancelSuffix) == 0

MSGBOX_DISPLAYTEXT_YOFFSET = 5
MSGBOX_HEIGHT_OFFSET = ( 80 + 2 * MSGBOX_DISPLAYTEXT_YOFFSET )
MSGBOX_HEIGHT_OFFSET_FOR_INPUT = 30
MSGBOX_DISPLAYTEXT_YPOS = ( 33 + MSGBOX_DISPLAYTEXT_YOFFSET )
MSGBOX_INPUT_YPOS_OFFSET_FROM_DISPLAY_BOTTOM = 5
MSGBOX_BTN_YPOS_OFFSET_FROM_DISPLAY_BOTTOM = ( 9 + MSGBOX_DISPLAYTEXT_YOFFSET )
MSGBOX_HEIGHT_OFFSET_FOR_WAGU = 55

def __init__(self):
    Init()

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, StringID) -> "RwBool":
    NTL_FUNCTION("CMsgBoxGui::Create")

    if not CNtlPLGui.Create("gui\\MsgBox.rsr", "gui\\MsgBox.srf", "gui\\MsgBox.frm"):
        NTL_RETURN(False)

    m_strStringID = StringID

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_pbtnOk = (gui.CButton*)GetComponent ("btnOk")
    m_pbtnCancel = (gui.CButton*)GetComponent ("btnCancel")
    m_phtmDisplay = (gui.CHtmlBox*)GetComponent ("htmlDisplay")
    m_pstbTitle = (gui.CStaticBox*)GetComponent( "stbTitle" )
    m_pInput = (gui.CInputBox*)GetComponent( "InputBox" )
    m_pInput.SetCaretSize(dINPUTBOX_CARET_WIDTH, dINPUTBOX_CARET_HEIGHT)

    m_slotReturn = m_pInput.SigReturnPressed().Connect(self, CMsgBoxGui.OnReturn)
    m_slotGotFocus = m_pInput.SigGotFocus().Connect(self, CMsgBoxGui.OnGotFocus)
    m_slotLostFocus = m_pInput.SigLostFocus().Connect(self, CMsgBoxGui.OnLostFocus)
    m_slotOk = m_pbtnOk.SigClicked().Connect(self, CMsgBoxGui.OnClickedOk)
    m_slotCancel = m_pbtnCancel.SigClicked().Connect(self, CMsgBoxGui.OnClickedCancel)
    m_slotMove = m_pThis.SigMove().Connect( self, CMsgBoxGui.OnMove )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CMsgBoxGui.OnPaint )

    m_rtOk = m_pbtnOk.GetPosition()
    m_rtCancel = m_pbtnCancel.GetPosition()

    m_srfBack.SetType(CWindowby3.WT_HORIZONTAL)
    m_srfBack.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "MsgBox.srf", "srfMsgBackUp" ) )
    m_srfBack.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "MsgBox.srf", "srfMsgBackMid" ) )
    m_srfBack.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "MsgBox.srf", "srfMsgBackDown" ) )

    m_srfBlackPanel.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "MsgBox.srf", "srfBlackPanel" ) )
    m_srfBlackPanel.Show( False )

    m_srfSlotBack.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("MsgBox.srf", "srfSlotBack"))
    m_srfSlotBack.Show(False)

    m_pstbTitle.SetText( GetDisplayStringManager().GetString( "DST_MSG_BOX_TITLE" ) )
    m_pbtnOk.SetText( GetDisplayStringManager().GetString( "DST_MSG_BTN_OK" ) )
    m_pbtnCancel.SetText( GetDisplayStringManager().GetString( "DST_MSG_BTN_CANCEL" ) )

    rect: "CRectangle" = None
    rect2: "CRectangle" = None
    x = 5
    y = 60
    for i in range(0, dMSG_BOX_SLOTS_MAX):
        if i % 5 == 0:
            y += 50
            x = 5
        rect.SetRectWH(x += 50, y, 36, 36)
        m_pItemIcon[i] = NTL_NEW gui.CPanel(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager())
        m_pItemIcon[i].AddSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("MsgBox.srf", "srfSlotItem"))
        slotMouseEnterItem[i] = m_pItemIcon[i].SigMouseEnter().Connect(self, CMsgBoxGui.OnMouseEnterWaguItem)
        slotMouseLeaveItem[i] = m_pItemIcon[i].SigMouseLeave().Connect(self, CMsgBoxGui.OnMouseLeaveWaguItem)
        m_pItemIcon[i].Show(False)
        m_pItemIcon[i].Enable(False)

        rect2.SetRectWH(rect.left + 3 ,rect.top,34,34)
        m_pItemCount[i] = NTL_NEW gui.CStaticBox(rect2, m_pThis, GetNtlGuiManager().GetSurfaceManager(), DBOGUI_STACKNUM_ALIGN)
        m_pItemCount[i].CreateFontStd(DBOGUI_STACKNUM_FONT, DBOGUI_STACKNUM_FONTHEIGHT, DBOGUI_STACKNUM_FONTATTR)
        m_pItemCount[i].SetEffectMode(DBOGUI_STACKNUM_FONTEFFECTMODE)
        m_pItemCount[i].SetText(0)
        m_pItemCount[i].Show(False)
        m_pItemCount[i].Enable(False)

        m_slotWaguPaint[i] = m_pItemIcon[i].SigPaint().Connect(self, CMsgBoxGui.OnWaguPaint)

    rect1: "CRectangle" = None
    rect1.SetRectWH(0, 0, 32, 32)
    m_apflaEffect = NTL_NEW gui.CFlash(rect1, m_pThis, GetNtlGuiManager().GetSurfaceManager(), "Skill_action.swf")
    m_apflaEffect.Show(False)
    m_apflaEffect.Enable(False)

    GetNtlGuiManager().AddUpdateFunc( self )

    NTL_RETURN(True)

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION("CMsgBoxGui::Destroy")

    GetNtlGuiManager().RemoveUpdateFuncWithoutRefCheck( self )
    DeleteCustomBtnAll()

    if GetNtlGuiManager().GetGuiManager().GetFocus() == m_pInput:
        GetNtlGuiManager().GetGuiManager().SetFocus( GetNtlGuiManager().GetGuiManager() )

    for i in range(0, dMSG_BOX_SLOTS_MAX):
        NTL_DELETE(m_pItemIcon[i])
        m_pItemIcon[i] = None

        ItemSlot[i].Destroy()

    NTL_DELETE(m_apflaEffect)
    m_apflaEffect = None

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    if m_bHide:
        GetMsgBoxManager().DeleteMsgBox( self )
    else:
        if m_fShowTime > 0.0:
            nTime = fElapsed
            m_fCurrentTime -= fElapsed

            if m_fCurrentTime <= 0.99:
                ProccessDefault()
            elif m_fShowTime > 0.0 and nTime != m_fCurrentTime:
                SetText()
        if m_apflaEffect.IsVisible():
            m_apflaEffect.Update(fElapsed)


def Show(self, bShow) -> "VOID":
    CNtlPLGui.Show( bShow )

    if bShow:
        pass  # TODO(snake): port the rest of this
        #GetNtlGuiManager()->AddUpdateFunc( this );
    else:
        #GetNtlGuiManager()->RemoveUpdateFunc( this );

        if GetNtlGuiManager().GetGuiManager().GetFocus() == m_pInput:
            GetNtlGuiManager().GetGuiManager().SetFocus( GetNtlGuiManager().GetGuiManager() )

def Popup(self, bPopup) -> "VOID":
    CNtlPLGui.Popup( bPopup )

    if bPopup:
        m_srfBlackPanel.Show( True )
    else:
        m_srfBlackPanel.Show( False )

def CenterAlign(self, uiWidth, uiHeight) -> "VOID":
    CNtlPLGui.CenterAlign( uiWidth, uiHeight )
    m_srfBlackPanel.SetSize( uiWidth, uiHeight )

def SetBoxData(self, bPopup, bHasInput, plistCustomBtn, szText, strStringID, pData, fShowTime) -> None:
    m_bPopup = bPopup
    m_strStringID = strStringID
    m_wstrDisplayText = szText
    memset(m_Data, 0, len(sMsgBoxData))

    if pData:
        memcpy_s( m_Data, len( sMsgBoxData ), pData, len( sMsgBoxData ) )

    # Btn Show 유무 판별.
    m_pInput.Show( False )
    m_pbtnOk.Show( False )
    m_pbtnCancel.Show( False )


    if plistCustomBtn:
        iter: "list.iterator" = None
        for iter in range(plistCustomBtn.begin(), plistCustomBtn.end()):
            pCustomBtn = &(*iter)

            #DBO_WARNING_MESSAGE("has button: " << pCustomBtn->bHasButton << " name: " << pCustomBtn->strMessage);

            if pCustomBtn.bHasButton:
                if pCustomBtn.strMessage == "DST_MSG_BTN_CANCEL":
                    m_pbtnCancel.Show(True)
                elif pCustomBtn.strMessage == "DST_MSG_BTN_OK":
                    m_pbtnOk.Show(True)
                else:
                    AddCustomBtn(pCustomBtn)

                if m_strStringID == "DST_WAGU_EXCUTE_RESULT" or m_strStringID == "DST_WAGU_EXCUTE_RESULT_MORE_SET":
                    for i in range(0, dMSG_BOX_SLOTS_MAX):
                        m_pItemCount[i].Show(False)

                        if i < m_Data.sWaguInfo.byReallyExtractCount:
                            m_pItemIcon[i].Show(True)
                            m_pItemIcon[i].Enable(True)
                        else:
                            m_pItemIcon[i].Show(False)
                            m_pItemIcon[i].Enable(False)

                        ItemSlot[i].Destroy()

                    for i in range(0, m_Data.sWaguInfo.byReallyExtractCount):
                        ItemSlot[i].Create(m_pItemIcon[i], DIALOG_HLSHOP, REGULAR_SLOT_ITEM_TABLE, SDS_COUNT)
                        ItemSlot[i].SetSize(NTL_ITEM_ICON_SIZE)
                        ItemSlot[i].SetPosition_fromParent(2, 2)
                        ItemSlot[i].SetParentPosition(m_pItemIcon[i].GetScreenRect().left, m_pItemIcon[i].GetScreenRect().top)
                        ItemSlot[i].SetIcon(m_Data.sWaguInfo.ItemTblidx[i],0)

                        if m_Data.sWaguInfo.byStackCount[i] > 1:
                            m_pItemCount[i].Show(True)
                            m_pItemCount[i].SetText(m_Data.sWaguInfo.byStackCount[i])
                            m_pItemCount[i].Raise()

                        if m_Data.sWaguInfo.byRanking[i] == 1:
                            rect: "CRectangle" = None
                            rect.SetRectWH(m_pItemIcon[i].GetScreenRect().left + 1, m_pItemIcon[i].GetScreenRect().top + 1, 32, 32)
                            m_apflaEffect.SetPosition(rect)
                            m_apflaEffect.PlayMovie(True)
                            m_apflaEffect.Show(True)
                            m_apflaEffect.Raise()

    if bHasInput:
        m_pInput.Clear()
        m_pInput.SetFocus()
        m_pInput.Show( True )

    if fShowTime > 0.0:
        m_fShowTime = fShowTime
        m_fCurrentTime = fShowTime + 0.99

    if bPopup:
        m_pThis.SetPriority( dDIALOGPRIORITY_POPUP_MSGBOX )
    else:
        m_pThis.SetPriority( dDIALOGPRIORITY_MSGBOX )

    RaiseTop()

    SetText()

    # a single item won gets its own dialog: center it under the now-final
    # message text instead of leaving it in the old top-left grid slot
    if m_Data.sWaguInfo.byReallyExtractCount == 1 and m_pItemIcon[0].IsVisible():
        rect = m_pItemIcon[0].GetPosition()
        nCenteredX = (GetWidth() - rect.GetWidth()) / 2
        nY = MSGBOX_DISPLAYTEXT_YPOS + m_phtmDisplay.GetHeight() + 10
        m_pItemIcon[0].SetPosition(nCenteredX, nY)
        m_pItemCount[0].SetPosition(nCenteredX + 3, nY)

        ItemSlot[0].SetParentPosition(m_pItemIcon[0].GetScreenRect().left, m_pItemIcon[0].GetScreenRect().top)

        if m_Data.sWaguInfo.byRanking[0] == 1:
            rectFx: "CRectangle" = None
            rectFx.SetRectWH(m_pItemIcon[0].GetScreenRect().left + 1, m_pItemIcon[0].GetScreenRect().top + 1, 32, 32)
            m_apflaEffect.SetPosition(rectFx)

    MsgBoxSizeProc( True )
    ButtonPositionProc()

    Show( True )

def UpdateMsgBox(self, szText, pData) -> "VOID":
    m_wstrDisplayText = szText

    memset(m_Data, 0, len(sMsgBoxData))

    if pData:
        memcpy_s( m_Data, len( sMsgBoxData ), pData, len( sMsgBoxData ) )

    RaiseTop()

    SetText()
    MsgBoxSizeProc( False )
    ButtonPositionProc()

    if not IsShow():
        Show( True )

def IsMsgBoxStringID(self, strStringID) -> "RwBool":
    return strStringID == m_strStringID ? True : False

def SendOK(self, arg1) -> "VOID":
    OnClickedOk( None )

def SendCancel(self, arg1) -> "VOID":
    OnClickedCancel( None )

def DoNotHide(self, arg1) -> "VOID":
    m_bHide = False

def ProccessDefault(self) -> "VOID":
    if not m_bHide:
        if m_pbtnCancel.IsVisible():
            OnClickedCancel( None )
            return

        if m_pbtnOk.IsVisible():
            OnClickedOk( None )
            return

        # Ok Cancel이 없는 경우.
        if m_pbtnCancel.IsVisible() == False and m_pbtnOk.IsVisible() == False:
            m_bHide = True
        else:
            OnClickedOk( None )

def PositionAlign(self, nWidth, nHeight) -> "VOID":
    SetPosition( ( nWidth * m_fPosXRate ), ( nHeight * m_fPosYRate ) )
    m_srfBlackPanel.SetSize( nWidth, nHeight )

def Init(self, arg1) -> "VOID":
    m_pbtnOk = None
    m_pbtnCancel = None
    m_phtmDisplay = None
    m_pstbTitle = None

    m_strStringID = ""

    m_fShowTime = 0.0
    m_fCurrentTime = 0.0
    m_bPopup = False
    m_apflaEffect = None

    m_bHide = False

    memset(m_Data, None, len(sMsgBoxData))

def SetText(self, arg1) -> "VOID":
    if m_fShowTime == 0.0:
        m_phtmDisplay.SetHtmlFromMemory( m_wstrDisplayText.c_str(), m_wstrDisplayText.size() )
    else:
        buf = [ 0, ]
        bufTime = [ 0, ]
        swprintf_s( bufTime, GUI_TEXT_BUFFER_SIZE, GetDisplayStringManager().GetString( "DST_MSG_REMAIN_TIME" ), Logic_GetTimeString( m_fCurrentTime ) )
        swprintf_s( buf, GUI_TEXT_BUFFER_SIZE, L"%s%s", m_wstrDisplayText.c_str(), bufTime )
        m_phtmDisplay.SetHtmlFromMemory( buf, wcslen( buf ) )

def MsgBoxSizeProc(self, bCenterAlign) -> "VOID":
    rect = m_pThis.GetPosition()
    nMessageHeight = 0
    nMsgBoxHeight = 0
    nMessageHeight = m_phtmDisplay.GetHeight()
    nMsgBoxHeight = nMessageHeight + MSGBOX_HEIGHT_OFFSET

    if m_pInput.IsVisible():
        nMsgBoxHeight += MSGBOX_HEIGHT_OFFSET_FOR_INPUT
        m_pInput.SetPosition( m_pInput.GetPosition().left, MSGBOX_DISPLAYTEXT_YPOS + nMessageHeight + MSGBOX_INPUT_YPOS_OFFSET_FROM_DISPLAY_BOTTOM + MSGBOX_DISPLAYTEXT_YOFFSET )
    if m_pItemIcon[0].IsVisible():
        nMsgBoxHeight += MSGBOX_HEIGHT_OFFSET_FOR_WAGU

    rect.SetRectWH( rect.left, rect.top, rect.GetWidth(), nMsgBoxHeight )
    SetPosition( rect )
    m_srfBack.SetSize( rect.GetWidth(), rect.GetHeight() )

    if bCenterAlign:
        CenterAlign( GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight() )

def ButtonPositionProc(self, arg1) -> "VOID":
    nButtonCount = 0
    nCurrentIndex = 0

    nButtonCount = m_listCustomBtn.size()
    if m_pbtnOk.IsVisible():
        nButtonCount += 1

    if m_pbtnCancel.IsVisible():
        nButtonCount += 1

    #
    if m_pbtnOk.IsVisible():
        SetButtonPosition( m_pbtnOk, nCurrentIndex, nButtonCount )
        nCurrentIndex += 1

    iter: "list.iterator" = None
    for iter in range(m_listCustomBtn.begin(), m_listCustomBtn.end()):
        pComponent = (*iter).m_pComponent
        SetButtonPosition( pComponent, nCurrentIndex, nButtonCount )
        nCurrentIndex += 1

    if m_pbtnCancel.IsVisible():
        SetButtonPosition( m_pbtnCancel, nCurrentIndex, nButtonCount )
        nCurrentIndex += 1

def SetButtonPosition(self, pComponent, nIndex, nTotalButtonCount) -> "VOID":
    nWidth = GetWidth() / nTotalButtonCount
    nXPos = 0
    nYPos = m_phtmDisplay.GetHeight() + MSGBOX_DISPLAYTEXT_YPOS + MSGBOX_BTN_YPOS_OFFSET_FROM_DISPLAY_BOTTOM

    if m_pInput.IsVisible():
        nYPos += MSGBOX_HEIGHT_OFFSET_FOR_INPUT

    if m_pItemIcon[0].IsVisible():
        nYPos += MSGBOX_HEIGHT_OFFSET_FOR_WAGU

    #nXPos = ( nWidth * nIndex ) + ( nWidth - pComponent->GetWidth() ) / 2;// disabled by daneos
    nXPos = ( GetWidth() / ( nTotalButtonCount + 1 ) ) * ( nIndex + 1 ) - ( pComponent.GetWidth() / 2 )  # enabled by daneos

    pComponent.SetPosition( nXPos, nYPos )

def CalcPosRate(self, arg1) -> "VOID":
    rect = GetPosition()
    m_fPosXRate = rect.left / GetDboGlobal().GetScreenWidth()
    m_fPosYRate = rect.top / GetDboGlobal().GetScreenHeight()

def AddCustomBtn(self, pCustomBtnData) -> "VOID":
    pButton = None
    sData: "sMsgBoxCustomBtnData" = None
    rect: "CRectangle" = None
    rect.SetRectWH( 0, 0, m_pbtnOk.GetWidth(), m_pbtnOk.GetHeight() )

    pButton = NTL_NEW gui.CButton( rect, GetDisplayStringManager().GetString( pCustomBtnData.strMessage ), m_pThis, GetNtlGuiManager().GetSurfaceManager() )
    pButton.AddSurfaceUp( GetNtlGuiManager().GetSurfaceManager().GetSurface( "MsgBox.srf", "srfCommonBtnUp" ) )
    pButton.AddSurfaceDown( GetNtlGuiManager().GetSurfaceManager().GetSurface( "MsgBox.srf", "srfCommonBtnDown" ) )
    pButton.AddSurfaceFocus( GetNtlGuiManager().GetSurfaceManager().GetSurface( "MsgBox.srf", "srfCommonBtnFoc" ) )

    sData.strMessage = pCustomBtnData.strMessage
    sData.m_slotClickCustomButton = pButton.SigClicked().Connect( self, CMsgBoxGui.OnClickedCustomBtn )
    sData.m_pComponent = pButton

    m_listCustomBtn.push_back( sData )

def DeleteCustomBtnAll(self, arg1) -> "VOID":
    iter: "list.iterator" = None
    for iter in range(m_listCustomBtn.begin(), m_listCustomBtn.end()):
        pComponent = (*iter).m_pComponent
        NTL_DELETE( pComponent )

    m_listCustomBtn.clear()

def OnClickedOk(self, pComponent) -> None:
    if not m_bHide:
        m_Data.pwcText = None

        if m_pInput.IsVisible():
            if m_pInput.GetLength() == 0:
                # I have not entered anything.
                GetAlarmManager().AlarmMessage("DST_MSG_MUST_INPUT_MESSAGE")
                return

            m_Data.pwcText = m_pInput.GetText()

        if m_pItemIcon[0].IsVisible():
            m_apflaEffect.Show(False)
            m_apflaEffect.Enable(False)
            m_apflaEffect.PlayMovie(False)

        m_bHide = True
        CDboEventGenerator.MsgBoxResult(MBR_OK, m_strStringID.c_str(), m_Data )

def OnClickedCancel(self, pComponent) -> None:
    if not m_bHide:
        m_bHide = True

        CDboEventGenerator.MsgBoxResult(MBR_CANCEL, m_strStringID.c_str(), m_Data)

def OnClickedCustomBtn(self, pComponent) -> None:
    if not m_bHide:
        iter: "list.iterator" = None
        for iter in range(m_listCustomBtn.begin(), m_listCustomBtn.end()):
            pCurComponent = (*iter).m_pComponent
            if pComponent == pCurComponent:
                pData = &(*iter)

                m_Data.pwcText = Ntl_MB2WC(pData.strMessage.c_str())
                #	DBO_WARNING_MESSAGE("pData->strMessage: " << pData->strMessage.c_str());

                eResult = MBR_OK

                if IsDojoScrambleMsgBox(m_strStringID):
                    # dojo war boxes only use their custom buttons as ok / cancel
                    m_bHide = True

                    if IsCancelButton(pData.strMessage):
                        eResult = MBR_CANCEL
                elif m_strStringID == "DST_COMMERCIAL_MB_USE_TERM_LIMETED_ITEM_MSG":
                    m_bHide = True
                elif m_strStringID == "DST_TELEPORT_COMMON_CONFIRM_MSG":
                    m_bHide = True
                elif m_strStringID == "DST_TELEPORT_FINAL_CONFIRM_MSG":
                    m_bHide = True
                elif m_strStringID == "DST_COMMERCIAL_MB_DELETE_TERM_LIMETED_ITEM_MSG":
                    m_bHide = True
                elif m_strStringID == "DST_COMMERCIAL_MB_UPDATE_TERM_LIMETED_ITEM_MSG":
                    m_bHide = True
                elif m_strStringID == "DST_REWARD_SENT_CHARACTER":
                    m_bHide = True  # event reward, the "Receive" button is its ok

                CDboEventGenerator.MsgBoxResult(eResult, m_strStringID.c_str(), m_Data )

                Ntl_CleanUpHeapStringW(m_Data.pwcText)  # clean memory

                break

def OnReturn(self) -> None:
    OnClickedOk(None)

def OnGotFocus(self) -> None:
    GetDboGlobal().GetGameData().bChatMode = True

def OnLostFocus(self) -> None:
    GetDboGlobal().GetGameData().bChatMode = False

def OnMove(self, iOldX, iOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()
    rtRect: "CRectangle" = None

    if m_pItemIcon[0].IsVisible():
        for i in range(0, dMSG_BOX_SLOTS_MAX):
            ItemSlot[i].SetParentPosition(m_pItemIcon[i].GetScreenRect().left, m_pItemIcon[i].GetScreenRect().top)

    m_srfBack.SetPosition(rtScreen.left, rtScreen.top)
    CalcPosRate()

def OnPaint(self, arg1) -> "VOID":
    m_srfBack.Render()
    m_srfBlackPanel.Render()

def OnWaguPaint(self, arg1) -> "VOID":
    for i in range(0, dMSG_BOX_SLOTS_MAX):
        ItemSlot[i].Paint()

def OnSetAlpha(self, byAlpha) -> "VOID":
    m_srfBack.SetAlpha( byAlpha )

def OnMouseEnterWaguItem(self, pComponent) -> "VOID":
    for i in range(0, dMSG_BOX_SLOTS_MAX):
        if m_pItemIcon[i] == pComponent:
            ShowItemInfoWindow(True, i)

def OnMouseLeaveWaguItem(self, pComponent) -> "VOID":
    ShowItemInfoWindow(False, 0)

def ShowItemInfoWindow(self, isShow, i) -> "VOID":
    if isShow:
        rect = m_pItemIcon[i].GetScreenRect()

        GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_TABLE_ITEM, rect.left, rect.top, ItemSlot[i].GetItemTable(), DIALOG_HLSHOP)
    else:
        if GetInfoWndManager().GetRequestGui() == DIALOG_HLSHOP:
            GetInfoWndManager().ShowInfoWindow(False)

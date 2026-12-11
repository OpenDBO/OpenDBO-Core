# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DogiGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/DogiGui.cpp` (927 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DogiGui import *  # noqa: F403 (it is fine)


# shared
from NPCTable import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLItem import *  # noqa: F403 (it is fine)
from NtlPLPalette import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSobCharProxyEquip import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)

# client
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DboPacketGenerator import *  # noqa: F403 (it is fine)
from MsgBoxManager import *  # noqa: F403 (it is fine)


dCOLOR_PALETTE_SIZE = (16)
dCOLOR_PALETTE_START_X = (137)
dCOLOR_PALETTE_START_Y = (334)
dCOLOR_GAP_ROW = (dCOLOR_PALETTE_SIZE + 3)
dCOLOR_GAP_COLUMN = (dCOLOR_PALETTE_SIZE + 3)

dDOGI_SLOT_INDEX = (dMAX_PALETTE + 1)


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_bSlotFocus(False)
,m_bSlotDest(False)
,m_bExpectServerAnswer(False)
,m_byLeftMouseDown(INVALID_BYTE)
,m_byRightMouseDown(INVALID_BYTE)
,m_hNPCSerial(INVALID_SERIAL_ID)
,m_bySelectedColorIndex(INVALID_BYTE)
,m_byOriginalColorIndex(INVALID_BYTE)
,m_uiDojoTableIndex(INVALID_TBLIDX)
,m_tblDogiItem(INVALID_TBLIDX)
,m_byDogiGrade(0)


def __del__(self):
    Destroy()

def Create(self) -> "RwBool":
    NTL_FUNCTION( "CDogiGui::Create" )

    if not CNtlPLGui.Create("gui\\Dogi.rsr", "gui\\Dogi.srf", "gui\\Dogi.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_pBtnHelp = (gui.CButton*)GetComponent( "btnHelp" )
    m_pBtnExit = (gui.CButton*)GetComponent( "btnExit" )
    m_pBtnLeftArrow = (gui.CButton*)GetComponent( "btnLeftArrow" )
    m_pBtnRightArrow= (gui.CButton*)GetComponent( "btnRightArrow" )
    m_pBtnOK = (gui.CButton*)GetComponent( "btnOK" )
    m_pBtnCancel = (gui.CButton*)GetComponent( "btnCancel" )

    m_pDialogName = (gui.CStaticBox*)GetComponent( "stbTitle" )
    m_pPreviewDogiStatic = (gui.CStaticBox*)GetComponent( "stbPreviewDogi" )
    m_pSetupDogiStatic = (gui.CStaticBox*)GetComponent( "stbSetupDogi" )


    m_srfPreviewDogiBar .SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfBar" ) )
    m_srfPreviewDogiBar .SetPositionfromParent(10, 35)

    m_srfSetupDogiBar .SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfBar" ) )
    m_srfSetupDogiBar .SetPositionfromParent(10, 300)

    m_srfCharacterBackground .SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "Dogi.srf", "srfCharacterBackground" ) )
    m_srfCharacterBackground .SetPositionfromParent(50, 71)

    m_srfDogiBackground .SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "Dogi.srf", "srfDogiBackground" ) )
    m_srfDogiBackground .SetPositionfromParent(15, 318)

    m_srfSlotFocus .SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotFocusEffect" ) )
    m_srfSlotFocus .SetPositionfromParent(48, 351)

    m_srfCharacter.SetRectWH(0, 0, 132, 176)


    iPosY = dCOLOR_PALETTE_START_Y - 1
    for i in range(0, dMAX_COLOR_ROW):
        m_srfColorDisable[i].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "Dogi.srf", "srfColorDiable" ) )
        m_srfColorDisable[i].SetPositionfromParent(dCOLOR_PALETTE_START_X - 1, iPosY)

        iPosY += dCOLOR_GAP_ROW

    # 도복 슬롯
    m_DogiSlot.Create(m_pThis, DIALOG_DOGI, REGULAR_SLOT_ITEM_SOB)
    m_DogiSlot.SetPosition_fromParent(50, 353)


    # default value
    m_pDialogName.SetPosition(DBOGUI_DIALOG_TITLE_X, DBOGUI_DIALOG_TITLE_Y)

    m_tUseColorInfo.bUseAllColor = False
    m_tUseColorInfo.byEnableColorRow = 0

    # 컴포넌트를 배치
    OnMove(0, 0)

    m_pDialogName .SetText(GetDisplayStringManager().GetString("DST_DOGI_SETUP"))
    m_pPreviewDogiStatic.SetText(GetDisplayStringManager().GetString("DST_DOGI_PREVIEW"))
    m_pSetupDogiStatic .SetText(GetDisplayStringManager().GetString("DST_DOGI_COLOR"))

    m_pBtnOK .SetText(GetDisplayStringManager().GetString("DST_MSG_BTN_OK"))
    m_pBtnCancel .SetText(GetDisplayStringManager().GetString("DST_MSG_BTN_CANCEL"))

    # sig
    m_slotHelpButton = m_pBtnHelp.SigClicked().Connect(self, CDogiGui.OnClicked_HelpButton)
    m_slotExitButton = m_pBtnExit.SigClicked().Connect(self, CDogiGui.OnClicked_ExitButton)
    m_slotLeftArrowButtonPress = m_pBtnLeftArrow.SigPressed().Connect( self, CDogiGui.OnPressed_LeftArrowButton )
    m_slotLeftArrowButtonRelease = m_pBtnLeftArrow.SigReleased().Connect( self, CDogiGui.OnReleased_LeftArrowButton )
    m_slotRightArrowButtonPress = m_pBtnRightArrow.SigPressed().Connect( self, CDogiGui.OnPressed_RightArrowButton )
    m_slotRightArrowButtonRelease = m_pBtnRightArrow.SigReleased().Connect( self, CDogiGui.OnReleased_RightArrowButton )
    m_slotOKButton = m_pBtnOK.SigClicked().Connect(self, CDogiGui.OnClicked_OKButton)
    m_slotCancelButton = m_pBtnCancel.SigClicked().Connect(self, CDogiGui.OnClicked_ExitButton)
    m_slotMouseDown = m_pThis.SigMouseDown().Connect( self, CDogiGui.OnMouseDown )
    m_slotMouseUp = m_pThis.SigMouseUp().Connect( self, CDogiGui.OnMouseUp )
    m_slotMove = m_pThis.SigMove().Connect( self, CDogiGui.OnMove )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CDogiGui.OnMouseMove )
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect( self, CDogiGui.OnMouseLeave )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CDogiGui.OnPaint )
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect( self, CDogiGui.OnCaptureMouseDown )

    LinkMsg(g_EventNPCDialogOpen)
    LinkMsg(g_EventCharObjDelete)
    LinkMsg(g_EventDirectMoveIcon)
    LinkMsg(g_EventDialog)
    LinkMsg(g_EventIconMoveClick)
    LinkMsg(g_EventDojoNotify)
    LinkMsg(g_EventSobInfoUpdate)
    LinkMsg(g_EventNotifyGuild)
    LinkMsg(g_EventEnableItemIcon)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CDogiGui::Destroy")

    GetNtlGuiManager().RemoveUpdateBeforeFuncWithoutRefCheck( self )

    m_DogiSlot.Destroy()

    UnLinkMsg(g_EventNPCDialogOpen)
    UnLinkMsg(g_EventCharObjDelete)
    UnLinkMsg(g_EventDirectMoveIcon)
    UnLinkMsg(g_EventDialog)
    UnLinkMsg(g_EventIconMoveClick)
    UnLinkMsg(g_EventDojoNotify)
    UnLinkMsg(g_EventSobInfoUpdate)
    UnLinkMsg(g_EventNotifyGuild)
    UnLinkMsg(g_EventEnableItemIcon)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Clear(self) -> "VOID":
    GetNtlGuiManager().RemoveUpdateBeforeFuncWithoutRefCheck( self )
    CheckInfoWindow()

    UnsetDogi()

    if m_bySelectedColorIndex != m_byOriginalColorIndex and INVALID_BYTE != m_byOriginalColorIndex:
        pAvatar = GetNtlSLGlobal().GetSobAvatar()
        if pAvatar:
            Logic_SetDogiItemColor( CNtlSobPlayer( pAvatar ), m_byOriginalColorIndex, True )
        else:
            DBO_FAIL("Not exist sob avatar instance")

    m_bSlotFocus = False
    m_bSlotDest = False
    m_bExpectServerAnswer = False
    m_byLeftMouseDown = INVALID_BYTE
    m_byRightMouseDown = INVALID_BYTE
    m_hNPCSerial = INVALID_SERIAL_ID
    m_bySelectedColorIndex = INVALID_BYTE
    m_byOriginalColorIndex = INVALID_BYTE
    m_uiDojoTableIndex = INVALID_TBLIDX

    m_tUseColorInfo.bUseAllColor = False
    m_tUseColorInfo.byEnableColorRow = 0

def UpdateBeforeCamera(self, fElapsed) -> "VOID":
    pCharProxy = CNtlSobCharProxy( GetNtlSLGlobal().GetSobAvatar().GetSobProxy() )
    if not pCharProxy:
        DBO_FAIL("Not exist avatar proxy")
        return

    m_texCharacter.Load( pCharProxy.UIPcDogiWndRender() )
    m_srfCharacter.SetTexture( m_texCharacter )

def SetDogi(self, hDogi) -> "RwBool":
    if m_bExpectServerAnswer:
        return False

    UnsetDogi()

    if False == m_DogiSlot.SetIcon(hDogi):
        DBO_FAIL("Can not register dogi item")
        return False


    pSobItem = m_DogiSlot.GetSobItem()
    if not pSobItem:
        DBO_FAIL("Invalid item pointer")
        UnsetDogi()
        return False

    iParentSlotIndex = pSobItem.GetParentItemSlotIdx()
    iSlotIndex = pSobItem.GetItemSlotIdx()

    CDboEventGenerator.EnableItemIcon(False, PLACE_BAG, iSlotIndex, iParentSlotIndex)


    if not m_tUseColorInfo.bUseAllColor:
        pITEM_TBLDAT = m_DogiSlot.GetItemTable()
        if not pITEM_TBLDAT:
            DBO_FAIL("Not exist item table")
            UnsetDogi()
            return False

        match pITEM_TBLDAT.contentsTblidx:
            case 8:
                m_tUseColorInfo.byEnableColorRow = 1
                break
            case 16:
                m_tUseColorInfo.byEnableColorRow = 2
                break
            case 24:
                m_tUseColorInfo.byEnableColorRow = 3
                break
            case 32:
                m_tUseColorInfo.byEnableColorRow = dMAX_COLOR_ROW
                break
            case _:
                DBO_FAIL("Invalid dogi color type" << pITEM_TBLDAT.byItem_Type)
                UnsetDogi()
                return False

    RegisterDogiItem( m_DogiSlot.GetItemTable().tblidx, m_DogiSlot.GetSobItemAttr().GetGrade() )

    return True

def UnsetDogi(self) -> "VOID":
    pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(m_DogiSlot.GetSerial()) )
    if not pSobItem:
        return

    iParentSlotIndex = pSobItem.GetParentItemSlotIdx()
    iSlotIndex = pSobItem.GetItemSlotIdx()

    if INVALID_BYTE != iParentSlotIndex and INVALID_BYTE != iSlotIndex:
        CDboEventGenerator.EnableItemIcon(True, PLACE_BAG, iSlotIndex, iParentSlotIndex)

    m_DogiSlot.Clear()
    UnregisterDogiIem()

def SelectColor(self, byIndex) -> "VOID":
    if dMAX_PALETTE <= byIndex:
        return

    if dMAX_COLOR_COLUMN*m_tUseColorInfo.byEnableColorRow <= byIndex:
        return

    if m_DogiSlot.GetSerial() == INVALID_SERIAL_ID:
        GetAlarmManager().AlarmMessage("DST_DOGI_MUST_REGI_DOGI_SLOT")
        return

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pAvatar:
        Logic_SetDogiItemColor( CNtlSobPlayer( pAvatar ), byIndex, True )

    m_bySelectedColorIndex = byIndex

def CheckInfoWindow(self) -> "VOID":
    if GetInfoWndManager().GetRequestGui()== DIALOG_DOGI:
        GetInfoWndManager().ShowInfoWindow( False )

def PtinSlot(self, iX, iY) -> "RwUInt8":
    iPosX = dCOLOR_PALETTE_START_X
    iPosY = dCOLOR_PALETTE_START_Y

    for i in range(0, dMAX_COLOR_ROW):
        for k in range(0, dMAX_COLOR_COLUMN):
            if iPosX <= iX and iX < (iPosX + dCOLOR_PALETTE_SIZE) and iPosY <= iY and iY < (iPosY + dCOLOR_PALETTE_SIZE):
                return i*dMAX_COLOR_COLUMN + k

            iPosX += dCOLOR_GAP_COLUMN

        iPosX = dCOLOR_PALETTE_START_X
        iPosY += dCOLOR_GAP_ROW

    if m_DogiSlot.PtInRect(iX, iY):
        return dDOGI_SLOT_INDEX

    return INVALID_BYTE

def RegisterDogiItem(self, tblIdx, byGrade) -> "VOID":
    UnregisterDogiIem()

    pCharProxy = CNtlSobCharProxy( GetNtlSLGlobal().GetSobAvatar().GetSobProxy() )

    if pCharProxy:
        pEquipItem = pCharProxy.GetUIDogiCharacter().pUIEquipProxy.GetEquipItem( EQUIP_SLOT_TYPE_QUEST )

        if pEquipItem:
            m_tblDogiItem = pEquipItem.uiItemTblId
            m_byDogiGrade = pEquipItem.byGrade

            bScheduling = GetNtlResourceManager().IsLoadScheduling()
            GetNtlResourceManager().SetLoadScheduling( False )

            pCharProxy.GetUIDogiCharacter().pUIEquipProxy.DeleteEquipItem(EQUIP_SLOT_TYPE_QUEST)
            pCharProxy.GetUIDogiCharacter().pUIEquipProxy.CreateEquipItem( tblIdx, EQUIP_SLOT_TYPE_QUEST, byGrade )

            GetNtlResourceManager().SetLoadScheduling( bScheduling )

def UnregisterDogiIem(self) -> "VOID":
    pCharProxy = CNtlSobCharProxy( GetNtlSLGlobal().GetSobAvatar().GetSobProxy() )

    if pCharProxy:
        pEquipItem = pCharProxy.GetUIDogiCharacter().pUIEquipProxy.GetEquipItem(EQUIP_SLOT_TYPE_QUEST)

        if pEquipItem and m_tblDogiItem != pEquipItem.uiItemTblId:
            bScheduling = GetNtlResourceManager().IsLoadScheduling()
            GetNtlResourceManager().SetLoadScheduling( False )

            pCharProxy.GetUIDogiCharacter().pUIEquipProxy.DeleteEquipItem(EQUIP_SLOT_TYPE_QUEST)
            pCharProxy.GetUIDogiCharacter().pUIEquipProxy.CreateEquipItem( m_tblDogiItem, EQUIP_SLOT_TYPE_QUEST, m_byDogiGrade )

            GetNtlResourceManager().SetLoadScheduling( bScheduling )

        m_tblDogiItem = INVALID_TBLIDX
        m_byDogiGrade = 0

def OnClicked_HelpButton(self, pComponent) -> "VOID":
    CDboEventGenerator.OpenHelpContent(DIALOG_DOGI)

def OnClicked_ExitButton(self, pComponent) -> "VOID":
    GetDialogManager().CloseDialog(DIALOG_DOGI)

def OnPressed_LeftArrowButton(self, pComponent) -> "VOID":
    pCharProxy = CNtlSobCharProxy( GetNtlSLGlobal().GetSobAvatar().GetSobProxy() )
    if not pCharProxy:
        DBO_FAIL("Not exist avatar proxy")
        return

    pCharProxy.PcDogiRotateRight()

def OnPressed_RightArrowButton(self, pComponent) -> "VOID":
    pCharProxy = CNtlSobCharProxy( GetNtlSLGlobal().GetSobAvatar().GetSobProxy() )
    if not pCharProxy:
        DBO_FAIL("Not exist avatar proxy")
        return

    pCharProxy.PcDogiRotateLeft()

def OnReleased_LeftArrowButton(self, pComponent) -> "VOID":
    pCharProxy = CNtlSobCharProxy( GetNtlSLGlobal().GetSobAvatar().GetSobProxy() )
    if not pCharProxy:
        DBO_FAIL("Not exist avatar proxy")
        return

    pCharProxy.PcDogiRotateStop()

def OnReleased_RightArrowButton(self, pComponent) -> "VOID":
    pCharProxy = CNtlSobCharProxy( GetNtlSLGlobal().GetSobAvatar().GetSobProxy() )
    if not pCharProxy:
        DBO_FAIL("Not exist avatar proxy")
        return

    pCharProxy.PcDogiRotateStop()

def OnClicked_OKButton(self, pComponent) -> "VOID":
    pNPC_TBLDAT = Logic_GetNPCDataFromSob(m_hNPCSerial)
    if not pNPC_TBLDAT:
        DBO_FAIL("Not exist npc table of handle : " << m_hNPCSerial)
        return


    msgExData: "sMsgBoxData" = None
    msgExData.hHandle = m_DogiSlot.GetSerial()
    msgExData.byIndex = m_bySelectedColorIndex

    if NPC_JOB_GUILD_MANAGER == pNPC_TBLDAT.byJob:
        GetAlarmManager().AlarmMessage("DST_DOGI_ASK_APPLY_CHANGE", False, msgExData)

        if GetMsgBoxManager().GetMsgBox("DST_DOGI_ASK_APPLY_CHANGE"):
            m_bExpectServerAnswer = True
    elif NPC_JOB_DOJO_MANAGER == pNPC_TBLDAT.byJob:
        GetAlarmManager().AlarmMessage("DST_DOJO_DOGI_ASK_APPLY_CHANGE", False, msgExData)

        if GetMsgBoxManager().GetMsgBox("DST_DOJO_DOGI_ASK_APPLY_CHANGE"):
            m_bExpectServerAnswer = True
    else:
        DBO_FAIL("Wrong npc job type" << pNPC_TBLDAT.byJob)

def OnMouseDown(self, key) -> "VOID":
    bySlot = PtinSlot(key.m_fX, key.m_fY)
    if bySlot == INVALID_BYTE:
        return

    if key.m_nID == UD_LEFT_BUTTON:
        m_byLeftMouseDown = bySlot
        m_pThis.CaptureMouse()
    elif key.m_nID == UD_RIGHT_BUTTON:
        m_byRightMouseDown = bySlot
        m_pThis.CaptureMouse()

def OnMouseUp(self, key) -> "VOID":
    m_pThis.ReleaseMouse()

    bySlot = PtinSlot(key.m_fX, key.m_fY)
    if bySlot == INVALID_BYTE:
        m_byLeftMouseDown = INVALID_BYTE
        m_byRightMouseDown = INVALID_BYTE
        return


    if key.m_nID == UD_LEFT_BUTTON:
        if m_byLeftMouseDown == bySlot:
            if dDOGI_SLOT_INDEX == m_byLeftMouseDown:
                if GetIconMoveManager().IsActive():
                    if GetIconMoveManager().GetSrcPlace() == PLACE_BAG:
                        hItem = GetIconMoveManager().GetSrcSerial()
                        pITEM_TBLDAT = Logic_GetItemDataFromSob(hItem)

                        if pITEM_TBLDAT:
                            if ITEM_TYPE_DOGI == pITEM_TBLDAT.byItem_Type:
                                # 가방에서 도복 아이템을 등록했다
                                if SetDogi( GetIconMoveManager().GetSrcSerial() ):
                                    GetIconMoveManager().IconMoveEnd()
                            else:
                                GetAlarmManager().AlarmMessage("DST_DOGI_ONLY_REGISTER_DOGI_ITEM")
                        else:
                            DBO_FAIL("Not exist ITEM TABLE of handle : " << hItem)
            elif m_byLeftMouseDown < dMAX_PALETTE:
                if False == GetIconMoveManager().IsActive():
                    # 팔레트를 선택했다
                    SelectColor(m_byLeftMouseDown)
    elif key.m_nID == UD_RIGHT_BUTTON:
        if False == GetIconMoveManager().IsActive():
            if m_byRightMouseDown == bySlot:
                # 등록된 도복을 지운다
                CheckInfoWindow()
                UnsetDogi()

                if not m_tUseColorInfo.bUseAllColor:
                    m_tUseColorInfo.byEnableColorRow = 0

    m_byLeftMouseDown = INVALID_BYTE
    m_byRightMouseDown = INVALID_BYTE

def OnMove(self, iOldX, iOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    m_srfPreviewDogiBar .SetPositionbyParent(rtScreen.left, rtScreen.top)
    m_srfSetupDogiBar .SetPositionbyParent(rtScreen.left, rtScreen.top)
    m_srfCharacterBackground .SetPositionbyParent(rtScreen.left, rtScreen.top)
    m_srfDogiBackground .SetPositionbyParent(rtScreen.left, rtScreen.top)
    m_srfSlotFocus .SetPositionbyParent(rtScreen.left, rtScreen.top)

    m_srfCharacter.SetPosition(rtScreen.left + 94, rtScreen.top + 99)

    for i in range(0, dMAX_COLOR_ROW):
        m_srfColorDisable[i].SetPositionbyParent(rtScreen.left, rtScreen.top)

    m_DogiSlot.SetParentPosition(rtScreen.left, rtScreen.top)

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    if m_DogiSlot.PtInRect(nX, nY):
        m_bSlotFocus = True

        if m_DogiSlot.GetSerial() != INVALID_SERIAL_ID:
            if GetInfoWndManager().GetInfoWndState() != CInfoWndManager.INFOWND_ITEM and GetInfoWndManager().GetRequestGui() != DIALOG_DOGI:
                rtScreen = m_pThis.GetScreenRect()
                GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_ITEM, rtScreen.left + m_DogiSlot.GetX_fromParent(), rtScreen.top + m_DogiSlot.GetY_fromParent(), m_DogiSlot.GetSobItem(), DIALOG_DOGI )

        return

    m_bSlotFocus = False
    GetInfoWndManager().ShowInfoWindow( False )

def OnMouseLeave(self, pComponent) -> "VOID":
    m_bSlotFocus = False
    GetInfoWndManager().ShowInfoWindow( False )

def OnPaint(self) -> "VOID":
    m_srfPreviewDogiBar .Render()
    m_srfSetupDogiBar .Render()
    m_srfCharacterBackground .Render()
    m_srfDogiBackground .Render()
    m_srfCharacter .Render()


    byEnableColorRow = 0

    if m_tUseColorInfo.bUseAllColor:
        byEnableColorRow = dMAX_COLOR_ROW
    else:
        byEnableColorRow = m_tUseColorInfo.byEnableColorRow

    for i in range(byEnableColorRow, dMAX_COLOR_ROW):
        m_srfColorDisable[i].Render()

    m_DogiSlot.Paint()


    if m_bSlotFocus or m_bSlotDest:
        m_srfSlotFocus.Render()

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE(DIALOG_DOGI, key.m_fX, key.m_fY)

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        GetNtlGuiManager().AddUpdateBeforeFunc( self )

        pNPC_TBLDAT = Logic_GetNPCDataFromSob(m_hNPCSerial)
        if not pNPC_TBLDAT:
            DBO_WARNING_MESSAGE("Not exist npc table of handle : " << m_hNPCSerial)
            Logic_CancelNpcFacing()
            return -1

        match pNPC_TBLDAT.byJob:
            case NPC_JOB_DOJO_MANAGER:
                m_tUseColorInfo.bUseAllColor = True
                m_tUseColorInfo.byEnableColorRow = dMAX_COLOR_ROW
                break
            case NPC_JOB_GUILD_MANAGER:
                m_tUseColorInfo.bUseAllColor = False
                break
            case _:
                DBO_WARNING_MESSAGE("Wrong npc job type" << pNPC_TBLDAT.byJob)
                Logic_CancelNpcFacing()
                return -1

        pAvatar = GetNtlSLGlobal().GetSobAvatar()
        if not pAvatar:
            DBO_WARNING_MESSAGE("Not exist sob avatar instance")
            Logic_CancelNpcFacing()
            return -1

        m_byOriginalColorIndex = Logic_GetDogiItemColor( CNtlSobPlayer( pAvatar ), True )

        m_uiDojoTableIndex = pNPC_TBLDAT.contentsTblidx
    else:
        Clear()

        Logic_CancelNpcFacing()

        GetMsgBoxManager().DeleteMsgBox("DST_DOGI_ASK_APPLY_CHANGE")
        GetMsgBoxManager().DeleteMsgBox("DST_DOJO_DOGI_ASK_APPLY_CHANGE")

    Show(bOpen)
    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CDogiGui::HandleEvents")

    if msg.Id == g_EventNPCDialogOpen:
        pEvent = SDboNpcDialogOpen( msg.pData )

        if pEvent.eDialog != DIALOG_DOGI:
            return

        # 같은 NPC
        if m_hNPCSerial == pEvent.hSerialId:
            return

        # 다른 NPC와 대화를 하는 경우이다
        if m_hNPCSerial != INVALID_SERIAL_ID:
            GetDialogManager().CloseDialog(DIALOG_DOGI)
            return

        m_hNPCSerial = pEvent.hSerialId

        if False == GetDialogManager().OpenDialog(DIALOG_DOGI, m_hNPCSerial):
            m_hNPCSerial = INVALID_SERIAL_ID
    elif msg.Id == g_EventCharObjDelete:
        pDeleteSerial = RwUInt32( msg.pData )

        if m_hNPCSerial == *pDeleteSerial:
            # NPC 서버가 다운되거나 하여 갑자기 NPC가 사라지는 경우
            GetDialogManager().CloseDialog(DIALOG_DOGI)
    elif msg.Id == g_EventDirectMoveIcon:
        # GUI를 열 때마다 정보를 갱신하기에 닫혀있는 상태에서는 갱신하지 않는다
        if False == GetDialogManager().IsOpenDialog(DIALOG_DOGI):
            return

        pEvent = SDboEventDirectMoveIcon( msg.pData )

        if PLACE_DOGI != pEvent.eDestPlace:
            NTL_RETURNVOID()

        CheckInfoWindow()
        SetDogi(pEvent.uiSrcSerial)
    elif msg.Id == g_EventDialog:
        pEvent = msg.pData

        if pEvent.iDestDialog == DIALOG_DOGI:
            if pEvent.iType == DIALOGEVENT_NPC_BYEBYE or pEvent.iType == DIALOGEVENT_OPEN_FAIL_NPC_DIALOG:
                GetDialogManager().CloseDialog(DIALOG_DOGI)
    elif msg.Id == g_EventIconMoveClick:
        bPickUp = msg.pData
        if bPickUp and GetIconMoveManager().GetSrcPlace() == PLACE_BAG:
            hItem = GetIconMoveManager().GetSrcSerial()
            pITEM_TBLDAT = Logic_GetItemDataFromSob(hItem)

            if pITEM_TBLDAT:
                if ITEM_TYPE_DOGI == pITEM_TBLDAT.byItem_Type:
                    m_bSlotDest = True
                    NTL_RETURNVOID()
            else:
                DBO_FAIL("Not exist item table of handle : " << hItem)

            m_bSlotDest = False
        else:
            m_bSlotDest = False
    elif msg.Id == g_EventDojoNotify:
        # GUI를 열 때마다 정보를 갱신하기에 닫혀있는 상태에서는 갱신하지 않는다
        if False == GetDialogManager().IsOpenDialog(DIALOG_DOGI):
            return

        pEvent = SNtlEventDojo( msg.pData )

        if pEvent.uiParam != m_uiDojoTableIndex:
            NTL_RETURNVOID()

        if DOJO_EVENT_LOST_DOJO != pEvent.byDojoEvent:
            NTL_RETURNVOID()

        Clear()
    elif msg.Id == g_EventSobInfoUpdate:
        # GUI를 열 때마다 정보를 갱신하기에 닫혀있는 상태에서는 갱신하지 않는다
        if False == GetDialogManager().IsOpenDialog(DIALOG_DOGI):
            return

        if m_hNPCSerial == INVALID_SERIAL_ID:
            NTL_RETURNVOID()

        pEvent = SNtlEventSobInfoUpdate( msg.pData )
        if Logic_GetAvatarHandle() != pEvent.hSerialId:
            NTL_RETURNVOID()

        if False == Logic_IsUpdateType(EVENT_AIUT_ITEM, msg.pData):
            NTL_RETURNVOID()


        if INVALID_SERIAL_ID != m_DogiSlot.GetSerial():
            if None == GetNtlSobManager().GetSobObject(m_DogiSlot.GetSerial()):
                # 등록했던 도복이 사라졌다
                CheckInfoWindow()
                UnsetDogi()
    elif msg.Id == g_EventNotifyGuild:
        pEvent = SNtlEventNotifyGuild( msg.pData )
        if SLGE_DOGI == pEvent.iMessage:
            m_bExpectServerAnswer = False
    elif msg.Id == g_EventEnableItemIcon:
        # GUI를 열 때마다 정보를 갱신하기에 닫혀있는 상태에서는 갱신하지 않는다
        if False == GetDialogManager().IsOpenDialog(DIALOG_DOGI):
            NTL_RETURNVOID()

        pEvent = SDboEventEnableItemIcon( msg.pData )
        if PLACE_DOJO_UPRAGE != pEvent.ePlace:
            NTL_RETURNVOID()

        m_bExpectServerAnswer = not pEvent.bEnable

    NTL_RETURNVOID()

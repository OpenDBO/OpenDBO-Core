# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ItemUpgradeGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/ItemUpgradeGui.cpp` (1838 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from ItemUpgradeGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# shared
from NtlItem import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from ItemOptionTable import *  # noqa: F403 (it is fine)
from SystemEffectTable import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from GraphicDataTable import *  # noqa: F403 (it is fine)
from ItemUpgradeRateNewTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobItemIcon import *  # noqa: F403 (it is fine)
from NtlSobNpc import *  # noqa: F403 (it is fine)
from NtlSobNpcAttr import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlWorldConcept import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)
from NtlWorldConceptNPCCommu import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)

# Dbo
from DboDef import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from GUISoundDefine import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from ItemUpgradeCardGui import *  # noqa: F403 (it is fine)

ITEMUPGRADEGUI_SUCCESS_FLASHFILE = "ItemUpgrade_Success.swf"
ITEMUPGRADEGUI_FAIL_FLASHFILE = "ItemUpgrade_Fail.swf"


def __init__(self, arg1):
    Init()

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    Init()

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Init(self, arg1) -> "VOID":
    m_pUpgradeItem = None
    m_pStoneItem = None
    m_pGuardItem = None
    m_nStoneStackNum = 0
    m_nGuardStoneStackNum = 0

    m_nLSelectedSlotIdx = -1
    m_nRSelectedSlotIdx = -1

    for i in range(0, NUM_SLOT):
        m_anFocusEffect[i] = SLOT_FOCUS_NONE

    memset(m_pstbStackCount, 0, len(gui.CStaticBox*) * (NUM_SLOT-1))

    m_eState = STATE_NONE

    m_fCurrentTime = 0.0

    m_hNPCSerial = INVALID_SERIAL_ID

    m_pCardGui = None

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CItemUpgradeGui::Create" )

    if not CNtlPLGui.Create( "gui\\ItemUpgrade.rsr", "gui\\ItemUpgrade.srf", "gui\\ItemUpgrade.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )

    m_pstbInfoTitle = (gui.CStaticBox*)GetComponent( "stbInfoTitle" )
    m_pbtnExit = (gui.CButton*)GetComponent("btnExit")
    m_pbtnSelect = (gui.CButton*)GetComponent("btnSelect")

    m_ppnlUpgradedItemSlot = (gui.CPanel*)GetComponent("pnlUpgradedItemSlot")
    m_ppnlUpgradedGuardStoneSlot = (gui.CPanel*)GetComponent("pnlUpgradedGuardStoneSlot")
    m_ppnlUpgradedStoneSlot = (gui.CPanel*)GetComponent("pnlUpgradedStoneSlot")

    m_phtmlInfoText = (gui.CHtmlBox*)GetComponent("htmlUpgradeInfo")

    m_pdlgResult = (gui.CDialog*)GetComponent("dlgResult")
    m_pflsResult = (gui.CFlash*)GetComponent("flsResult")
    m_pbtnCloseResult = (gui.CButton*)GetComponent("btnClose")

    m_slotMouseUp = m_pThis.SigMouseUp().Connect( self, CItemUpgradeGui.OnMouseUp )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CItemUpgradeGui.OnPaint )
    m_slotMove = m_pThis.SigMove().Connect( self, CItemUpgradeGui.OnMove )
    m_slotClickExitBtn = m_pbtnExit.SigClicked().Connect( self, CItemUpgradeGui.OnClickExitBtn )
    m_slotClickCompoundBtn = m_pbtnSelect.SigClicked().Connect( self, CItemUpgradeGui.OnClickCompoundBtn )

    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect( self, CItemUpgradeGui.OnCaptureMouseDown )
    m_slotCaptureMouseWheel = m_phtmlInfoText.SigMouseWheel().Connect(self, CItemUpgradeGui.OnCaptureMouseWheel)

    m_slotUpgradeItemIconMouseEnter = m_ppnlUpgradedItemSlot.SigMouseEnter().Connect( self, CItemUpgradeGui.OnUpgradeItemIconMouseEnter)
    m_slotUpgradeItemIconMouseLeave = m_ppnlUpgradedItemSlot.SigMouseLeave().Connect( self, CItemUpgradeGui.OnUpgradeItemIconMouseLeave)
    m_slotUpgradeItemIconMouseDown = m_ppnlUpgradedItemSlot.SigMouseDown().Connect(self, CItemUpgradeGui.OnUpgradeItemIconMouseDown)

    m_slotGuardItemIconMouseEnter = m_ppnlUpgradedGuardStoneSlot.SigMouseEnter().Connect(self, CItemUpgradeGui.OnGuardItemIconMouseEnter)
    m_slotGuardItemIconMouseLeave = m_ppnlUpgradedGuardStoneSlot.SigMouseLeave().Connect(self, CItemUpgradeGui.OnGuardItemIconMouseLeave)
    m_slotGuardItemIconMouseDown = m_ppnlUpgradedGuardStoneSlot.SigMouseDown().Connect(self, CItemUpgradeGui.OnGuardItemIconMouseDown)

    m_slotStoneItemIconMouseEnter = m_ppnlUpgradedStoneSlot.SigMouseEnter().Connect(self, CItemUpgradeGui.OnStoneItemIconMouseEnter)
    m_slotStoneItemIconMouseLeave = m_ppnlUpgradedStoneSlot.SigMouseLeave().Connect(self, CItemUpgradeGui.OnStoneItemIconMouseLeave)
    m_slotStoneItemIconMouseDown = m_ppnlUpgradedStoneSlot.SigMouseDown().Connect(self, CItemUpgradeGui.OnStoneItemIconMouseDown)

    m_slotUpgradeEffectResultEnd = m_pflsResult.SigMovieEnd().Connect(self, CItemUpgradeGui.OnUpgradeResultEffectEnd)
    m_slotClickCloseResult = m_pbtnCloseResult.SigClicked().Connect(self, CItemUpgradeGui.OnClickCloseResult)

    SetSlotRectHardCode()
    SetBasicUISetting()

    # Above the stack number.
    m_pdlgResult.Raise()

    Show( False )
    m_pdlgResult.Show(False)

    # Card selection window. Without it the upgrade falls back to the result dialog above.
    m_pCardGui = NTL_NEW CItemUpgradeCardGui( "ItemUpgradeCard" )
    if not m_pCardGui.Create( self ):
        m_pCardGui.Destroy()
        NTL_DELETE( m_pCardGui )

    LinkMsg( g_EventItemUpgradeResult, 0 )
    LinkMsg( g_EventNPCDialogOpen, 0 )
    LinkMsg( g_EventDialog, 0 )
    LinkMsg( g_EventSobInfoUpdate, 0 )
    LinkMsg( g_EventIconMoveClick, 0 )
    LinkMsg( g_EventSobItemDelete, 0, 0x9000 )  # Because you are writing a pointer, you must come in before the object is cleared.
    LinkMsg( g_EventRegisterItemUpgrade, 0 )
    LinkMsg( g_EventGameServerChangeOut )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    UnLinkMsg( g_EventItemUpgradeResult )
    UnLinkMsg( g_EventNPCDialogOpen )
    UnLinkMsg( g_EventDialog )
    UnLinkMsg( g_EventSobInfoUpdate )
    UnLinkMsg( g_EventIconMoveClick )
    UnLinkMsg( g_EventSobItemDelete )
    UnLinkMsg( g_EventRegisterItemUpgrade )
    UnLinkMsg( g_EventGameServerChangeOut )

    if m_pCardGui:
        m_pCardGui.Destroy()
        NTL_DELETE( m_pCardGui )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def DestroyResultDialog(self, arg1) -> "VOID":
    m_pdlgResult.Show(False)
    m_pflsResult.PlayMovie(False)

def Update(self, fElapsed) -> "VOID":
    if m_pCardGui and m_pCardGui.IsOpen():
        m_pCardGui.Update( fElapsed )
    elif m_eState == STATE_RESULT:
        m_pflsResult.Update(fElapsed)

def PositionAlign(self, nScreenWidth, nScreenHeight) -> "VOID":
    m_pThis.SetPosition( ( nScreenWidth - m_pThis.GetWidth() ) / 2, ( nScreenHeight - m_pThis.GetHeight() ) / 2 )

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        pWorldConceptController = CNtlWorldConceptNPCCOMMU( GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_NPC_COMMU) )
        pWorldConceptController.ChangeState(WORLD_NPC_ITEM_UPGRADE)

        RaiseTop()

        PositionAlign( GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight() )
        Show( True )
        DeleteHoipoiStone()
        DeleteUpgradeItem()
        SetState( STATE_NONE )

        GetNtlGuiManager().AddUpdateFunc( self )
    else:
        if m_eState == STATE_PACKETWAIT:
            return -1

        GetNtlWorldConcept().RemoveWorldPlayConcept( WORLD_PLAY_NPC_COMMU )
        GetDialogManager().SwitchBag( False )

        if GetIconMoveManager().GetSrcPlace() == PLACE_ITEMUPGRADE:
            GetIconMoveManager().IconMoveEnd()

        if m_pdlgResult.IsVisible():
            DestroyResultDialog()

        if m_pCardGui:
            m_pCardGui.Close()

        Show( False )
        DeleteHoipoiStone()
        DeleteUpgradeItem()

        Logic_CancelNpcFacing()

        GetNtlGuiManager().RemoveUpdateFunc( self )

    return 1

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventItemUpgradeResult:
        pData = SDboItemUpgradeResult( msg.pData )

        SetResult( pData.wResultcode, pData.byGrade, pData.wResultMessageCode, pData.byStoneCount, pData.byGuardStoneCount)
    elif msg.Id == g_EventNPCDialogOpen:
        pData = SDboNpcDialogOpen( msg.pData )

        if pData.eDialog != DIALOG_ITEMUPGRADE:
            return

        GetDialogManager().OpenDialog( DIALOG_ITEMUPGRADE, GetNtlSLGlobal().GetSobAvatar().GetSerialID() )
        GetDialogManager().SwitchBag( True )
        m_hNPCSerial = pData.hSerialId
    elif msg.Id == g_EventDialog:
        pData = SDboEventDialog( msg.pData )
        if pData.iType == DIALOGEVENT_NPC_BYEBYE and pData.iDestDialog == DIALOG_ITEMUPGRADE:
            GetDialogManager().CloseDialog( DIALOG_ITEMUPGRADE )
    elif msg.Id == g_EventSobInfoUpdate:
        pData = SNtlEventSobInfoUpdate( msg.pData )

        if pData.hSerialId != GetNtlSLGlobal().GetSobAvatar().GetSerialID():
            return

        if pData.uiUpdateType & EVENT_AIUT_ITEM:
            UpdateSlotIcon()
    elif msg.Id == g_EventIconMoveClick:
        bPickUpState = msg.pData
        ShowIconDestination( bPickUpState )
    elif msg.Id == g_EventSobItemDelete:
        pData = SNtlEventSobItemDelete( msg.pData )

        if m_pUpgradeItem:
            if pData.hItemSerialId == m_pUpgradeItem.GetSerialID():
                DeleteUpgradeItem()

        if m_pStoneItem:
            if pData.hItemSerialId == m_pStoneItem.GetSerialID():
                DeleteHoipoiStone()

        if m_pGuardItem:
            if pData.hItemSerialId == m_pGuardItem.GetSerialID():
                DeleteGuardStone()
    elif msg.Id == g_EventRegisterItemUpgrade:
        pData = SDboRegisterItemUpgrade( msg.pData )

        pItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pData.hSrcSerial ) )
        if pItem:
            pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )

            if IsUpgradableItem( pItemAttr ):
                SetItemSlot( pData.hSrcSerial, pData.eSrcPlace, pData.uiSrcSlotIdx, SLOT_ITEM, False )
                RaiseTop()
            elif IsHoipoiStone( pItemAttr ):
                SetItemSlot( pData.hSrcSerial, pData.eSrcPlace, pData.uiSrcSlotIdx, SLOT_STONE, False )
                RaiseTop()
            elif IsGuardStone(pItemAttr):
                SetItemSlot(pData.hSrcSerial, pData.eSrcPlace, pData.uiSrcSlotIdx, SLOT_PROTECTION, False)
                RaiseTop()
            else:
                GetAlarmManager().AlarmMessage( "DST_ITEMUPGRADE_NOTIFY_CAN_INSERT_ONLY_UPGRADEITEM_OR_HOIPOISTONE" )
    elif msg.Id == g_EventGameServerChangeOut:
        GetDialogManager().CloseDialog( DIALOG_ITEMUPGRADE )

def SetSlotRectHardCode(self, arg1) -> "VOID":
    rtUpgradeItemScreen = m_ppnlUpgradedItemSlot.GetScreenRect()

    m_surSlot[SLOT_ITEM].SetRectWH(rtUpgradeItemScreen.left, rtUpgradeItemScreen.top, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)
    m_asurFocus[SLOT_ITEM].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotFocusEffect"))
    m_asurFocus[SLOT_ITEM].SetRectWH(rtUpgradeItemScreen.left, rtUpgradeItemScreen.top, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)
    m_asurDisableSlot[SLOT_ITEM].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotDisableEffect"))
    m_asurDisableSlot[SLOT_ITEM].SetRectWH(rtUpgradeItemScreen.left, rtUpgradeItemScreen.top, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)

    rtStoneItemScreen = m_ppnlUpgradedStoneSlot.GetScreenRect()

    m_surSlot[SLOT_STONE].SetRectWH(rtStoneItemScreen.left, rtStoneItemScreen.top, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)
    m_asurFocus[SLOT_STONE].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotFocusEffect"))
    m_asurFocus[SLOT_STONE].SetRectWH(rtStoneItemScreen.left, rtStoneItemScreen.top, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)
    m_asurDisableSlot[SLOT_STONE].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotDisableEffect"))
    m_asurDisableSlot[SLOT_STONE].SetRectWH(rtStoneItemScreen.left, rtStoneItemScreen.top, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)

    rtGuardItemScreen = m_ppnlUpgradedGuardStoneSlot.GetScreenRect()

    m_surSlot[SLOT_PROTECTION].SetRectWH(rtGuardItemScreen.left, rtGuardItemScreen.top, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)
    m_asurFocus[SLOT_PROTECTION].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotFocusEffect"))
    m_asurFocus[SLOT_PROTECTION].SetRectWH(rtGuardItemScreen.left, rtGuardItemScreen.top, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)
    m_asurDisableSlot[SLOT_PROTECTION].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotDisableEffect"))
    m_asurDisableSlot[SLOT_PROTECTION].SetRectWH(rtGuardItemScreen.left, rtGuardItemScreen.top, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)

def SetBasicUISetting(self, arg1) -> "VOID":
    m_pstbInfoTitle.SetText( GetDisplayStringManager().GetString( "DST_ITEMUPGRADE_DLGTITLE" ) )

    # tw: a coupon explains itself instead of the stone guide
    if IsCouponInSlot():
        pCouponTbl = CNtlSobItemAttr( m_pStoneItem.GetSobAttr() ).GetItemTbl()

        pcCouponInfo = "DST_ITEMUPGRADE_COUPON_FULL"
        if pCouponTbl.byItem_Type == ITEM_TYPE_UPGRADE_COUPON_WEAPON:
            pcCouponInfo = "DST_ITEMUPGRADE_COUPON_WEAPON"
        elif pCouponTbl.byItem_Type == ITEM_TYPE_UPGRADE_COUPON_ARMOR:
            pcCouponInfo = "DST_ITEMUPGRADE_COUPON_ARMOR"

        # the coupon grade, the server upgrades with it
        awcCouponInfo = [None] * 512  # was WCHAR[512]
        swprintf_s( awcCouponInfo, 512, GetDisplayStringManager().GetString( pcCouponInfo ), pCouponTbl.Charm_Tblidx )

        strCoupon = awcCouponInfo
        strCoupon += L"[br][br]"
        strCoupon += GetDisplayStringManager().GetString( "DST_ITEMUPGRADE_COUPON_COMMENT" )
        strCoupon += L"[br]"
        strCoupon += GetDisplayStringManager().GetString( "DST_ITEMUPGRADE_COUPON_LAST_COMMENT" )

        m_phtmlInfoText.SetHtmlFromMemory( strCoupon.c_str(), strCoupon.size() )
        return


    strPrice = GetDisplayStringManager().GetString("DST_ITEMUPGRADE_MAINTITLE")
    strPrice += L"[br]"
    strPrice += GetDisplayStringManager().GetString("DST_ITEMUPGRADE_INFO")
    strPrice += L"[br][br]"
    strPrice += GetDisplayStringManager().GetString("DST_ITEMUPGRADE_SUBTITLE_01")
    strPrice += L"[br]"
    strPrice += GetDisplayStringManager().GetString("DST_ITEMUPGRADE_ITEMDATAINFO")
    strPrice += L"[br][br]"
    strPrice += GetDisplayStringManager().GetString("DST_ITEMUPGRADE_SUBTITLE_02")
    strPrice += L"[br]"
    strPrice += GetDisplayStringManager().GetString("DST_ITEMUPGRADE_ITEMGUARDINFO")

    m_phtmlInfoText.SetHtmlFromMemory(strPrice.c_str(), wcslen(strPrice.c_str()))

def CreateStackNumber(self, nSlotIdx, nValue) -> "RwBool":
    NTL_FUNCTION("CItemUpgradeGui::CreateStackNumber")

    # check if already exist.. update text
    if m_pstbStackCount[nSlotIdx]:
        m_pstbStackCount[nSlotIdx].SetText(nValue)
        NTL_RETURN(True)


    rtScreen: "CRectangle" = None

    if nSlotIdx == SLOT_STONE:
        rtScreen = m_ppnlUpgradedStoneSlot.GetScreenRect()
    else:
        rtScreen = m_ppnlUpgradedGuardStoneSlot.GetScreenRect()

    rect: "CRectangle" = None
    rect.SetRectWH(1, 0, DBOGUI_STACKNUM_WIDTH, DBOGUI_STACKNUM_HEIGHT)

    if nSlotIdx == SLOT_STONE:
        m_pstbStackCount[nSlotIdx] = NTL_NEW gui.CStaticBox(rect, m_ppnlUpgradedStoneSlot, GetNtlGuiManager().GetSurfaceManager(), DBOGUI_STACKNUM_ALIGN)
    else:
        m_pstbStackCount[nSlotIdx] = NTL_NEW gui.CStaticBox(rect, m_ppnlUpgradedGuardStoneSlot, GetNtlGuiManager().GetSurfaceManager(), DBOGUI_STACKNUM_ALIGN)

    if not m_pstbStackCount[nSlotIdx]:
        NTL_RETURN(False)

    m_pstbStackCount[nSlotIdx].CreateFontStd(DBOGUI_STACKNUM_FONT, DBOGUI_STACKNUM_FONTHEIGHT, DBOGUI_STACKNUM_FONTATTR)
    m_pstbStackCount[nSlotIdx].SetEffectMode(DBOGUI_STACKNUM_FONTEFFECTMODE)
    m_pstbStackCount[nSlotIdx].SetText(nValue)
    m_pstbStackCount[nSlotIdx].Enable(False)

    NTL_RETURN(True)

def DeleteStackNumber(self, nSlotIdx) -> "VOID":
    if m_pstbStackCount[nSlotIdx]:
        NTL_DELETE(m_pstbStackCount[nSlotIdx])

# Error Notify is handled here.
def SetItemSlot(self, hSerialID, eSrcplace, uiSrcSlotIdx, uiDestSlotIdx, bNeedToIconMoveEnd) -> "VOID":
    if m_eState == STATE_CARD_SELECT or m_eState == STATE_UPGRADE_PROCESS or m_eState == STATE_PACKETWAIT or m_eState == STATE_RESULT:
        GetAlarmManager().AlarmMessage( "DST_ITEMUPGRADE_NOTIFY_CANNOT_CONTROL_STATE" )
        return

    pItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hSerialID ) )
    NTL_ASSERT( pItem, "CItemUpgradeGui::SetITemSlot : pItem is must be present!" )

    pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )

    if eSrcplace == PLACE_ITEMUPGRADE:
        if uiSrcSlotIdx == uiDestSlotIdx:
            if bNeedToIconMoveEnd:
                GetIconMoveManager().IconMoveEnd()

            return
    elif eSrcplace == PLACE_BAG:
        if m_eState == STATE_NONE or m_eState == STATE_UPGRADE_READYFAIL_NOMORESTONES:
            if uiDestSlotIdx == SLOT_ITEM:
                if m_pUpgradeItem:
                    GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_NOTIFY_CANNOT_INSERT_DUPLEX")
                    return

                if not IsValidUpgradeItem(pItemAttr, True):
                    return

                SetUpgradeItem( pItem )

                if m_pUpgradeItem and m_pStoneItem:
                    SetState(STATE_UPGRADE_READY)
            elif uiDestSlotIdx == SLOT_STONE:
                if m_pStoneItem:
                    GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_NOTIFY_CANNOT_INSERT_HOIPOISTONE")
                    return

                if not IsValidHoipoiStone(pItemAttr, True):
                    return

                SetHoipoiStone(pItemAttr.GetStackNum(), pItem)

                if m_pUpgradeItem and m_pStoneItem:
                    SetState(STATE_UPGRADE_READY)
            elif uiDestSlotIdx == SLOT_PROTECTION:
                if m_pGuardItem:
                    GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_NOTIFY_CANNOT_INSERT_GUARDSTONE")
                    return

                if not IsValidProtectionStone(pItemAttr, True):
                    return

                SetGuardStone(pItemAttr.GetStackNum(), pItem)
            else:
                pass  # TODO(snake): port the rest of this
                # something wrong
        elif m_eState == STATE_UPGRADE_READYFAIL_NOMOREUPGRADE:
            # dont allow insert anything because item is max grade
            return
        else:  # Upgrade Ready
            if uiDestSlotIdx == SLOT_ITEM:
                GetAlarmManager().AlarmMessage( "DST_ITEMUPGRADE_NOTIFY_CANNOT_INSERT_DUPLEX" )
                return
            elif uiDestSlotIdx == SLOT_PROTECTION:
                if m_pGuardItem:
                    GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_NOTIFY_CANNOT_INSERT_GUARDSTONE")
                    return

                if not IsValidProtectionStone(pItemAttr, True):
                    return

                SetGuardStone(pItemAttr.GetStackNum(), pItem)
            else:
                GetAlarmManager().AlarmMessage( "DST_ITEMUPGRADE_NOTIFY_CANNOT_INSERT_HOIPOISTONE" )
                return

        CDboEventGenerator.DialogEvent( DIALOGEVENT_BEGIN_UPGRADE_ITEM_IN_BAG, PLACE_ITEMUPGRADE, PLACE_BAG, pItem.GetParentItemSlotIdx(), pItem.GetItemSlotIdx() )
    else:
        return

    #
    UpdateSlotIcon()

    # 아이콘 무브 완료
    if bNeedToIconMoveEnd:
        GetIconMoveManager().IconMoveEnd()

def UpdateSlotIcon(self, arg1) -> "VOID":
    if m_pStoneItem:
        pAttr = CNtlSobItemAttr( m_pStoneItem.GetSobAttr() )
        CreateStackNumber(SLOT_STONE, pAttr.GetStackNum() )

    if m_pGuardItem:
        pAttr = CNtlSobItemAttr(m_pGuardItem.GetSobAttr())
        CreateStackNumber(SLOT_PROTECTION, pAttr.GetStackNum())

def SetUpgradeItem(self, pUpgradeItem) -> "VOID":
    if not pUpgradeItem:
        NTL_ASSERTFAIL( "CItemUpgradeGui::SetUpgrade : Slot Fail or Invalid Icon")
        return

    m_pUpgradeItem = pUpgradeItem
    m_surSlot[SLOT_ITEM].SetTexture( (gui.CTexture*)pUpgradeItem.GetIcon().GetImage() )

def SetHoipoiStone(self, nStackCount, pHoipoiStone) -> "VOID":
    if not pHoipoiStone:
        NTL_ASSERTFAIL( "CItemUpgradeGui::SetHoipoiStone : Slot Fail or Invalid Icon")
        return

    m_pStoneItem = pHoipoiStone
    m_nStoneStackNum = nStackCount
    m_surSlot[SLOT_STONE].SetTexture( (gui.CTexture*)pHoipoiStone.GetIcon().GetImage() )
    CreateStackNumber(SLOT_STONE, nStackCount )

    if IsCouponInSlot():
        SetBasicUISetting()

def SetGuardStone(self, nStackCount, pGuardStone) -> "VOID":
    if not pGuardStone:
        NTL_ASSERTFAIL("CItemUpgradeGui::SetGuardStone : Slot Fail or Invalid Icon")
        return

    m_pGuardItem = pGuardStone
    m_nGuardStoneStackNum = nStackCount
    m_surSlot[SLOT_PROTECTION].SetTexture((gui.CTexture*)pGuardStone.GetIcon().GetImage())
    CreateStackNumber(SLOT_PROTECTION, nStackCount)

def DeleteUpgradeItem(self) -> "VOID":
    if m_pUpgradeItem:
        CDboEventGenerator.DialogEvent( DIALOGEVENT_END_UPGRADE_ITEM_IN_BAG, PLACE_ITEMUPGRADE, PLACE_BAG, m_pUpgradeItem.GetParentItemSlotIdx(), m_pUpgradeItem.GetItemSlotIdx() )

        m_pUpgradeItem = None
        m_surSlot[SLOT_ITEM].SetTexture( (gui.CTexture*)None )

        # delete guard stone
        DeleteGuardStone()

        if m_eState != STATE_UPGRADE_PROCESS:
            SetState(STATE_NONE)

def DeleteHoipoiStone(self, bReplace) -> "VOID":
    if m_pStoneItem:
        CDboEventGenerator.DialogEvent( DIALOGEVENT_END_UPGRADE_ITEM_IN_BAG, PLACE_ITEMUPGRADE, PLACE_BAG, m_pStoneItem.GetParentItemSlotIdx(), m_pStoneItem.GetItemSlotIdx() )

        m_pStoneItem = None
        DeleteStackNumber(SLOT_STONE)
        m_surSlot[SLOT_STONE].SetTexture( (gui.CTexture*)None )

        if m_eState != STATE_UPGRADE_PROCESS:
            SetState(STATE_NONE)

    m_pbtnSelect.SetText( GetDisplayStringManager().GetString( "DST_ITEMUPGRADE_BTN_COMPOUND" ) )

def DeleteGuardStone(self, bReplace) -> "VOID":
    if m_pGuardItem:
        CDboEventGenerator.DialogEvent(DIALOGEVENT_END_UPGRADE_ITEM_IN_BAG, PLACE_ITEMUPGRADE, PLACE_BAG, m_pGuardItem.GetParentItemSlotIdx(), m_pGuardItem.GetItemSlotIdx())

        m_pGuardItem = None
        DeleteStackNumber(SLOT_PROTECTION)
        m_surSlot[SLOT_PROTECTION].SetTexture((gui.CTexture*)None)

# peessiupgrade : If it disappears, it must be received and processed..
def SetResult(self, wResultcode, byGrade, wResultMessageCode, byStoneCount, byGuardStoneCount) -> "VOID":
    NTL_ASSERT(m_pUpgradeItem, "CItemUpgradeGui::HandleEvents : UpgradeItem Must be Present!")

    # execption.. --;; 에러메시지는 패킷핸들러에서 처리된다.
    if wResultcode != GAME_SUCCESS:
        if m_pCardGui and m_pCardGui.IsOpen():
            m_pCardGui.Close()
            Show(True)

        SetState(STATE_UPGRADE_READY)
        return

    pItemAttr = CNtlSobItemAttr(m_pUpgradeItem.GetSobAttr())
    wstrItemName = API_GetTableContainer().GetTextAllTable().GetItemTbl().GetText(pItemAttr.GetItemTbl().Name)

    bCardResult = m_pCardGui and m_pCardGui.IsOpen()

    if bCardResult:
        # the item still has its old grade here, it is updated after this event
        m_pCardGui.SetResult(wResultMessageCode, pItemAttr.GetGrade(), byGrade, wstrItemName.c_str(), m_pGuardItem != None)
    else:
        # fallback when the card window is not available
        match wResultMessageCode:
            case ITEM_UPGRADE_RESULT_SUCCESS:
                m_pflsResult.Load(ITEMUPGRADEGUI_SUCCESS_FLASHFILE)
                m_pflsResult.PlayMovie(True)

                # alarm message item upgrade success
                GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_SUCCESS")
            break
            case ITEM_UPGRADE_RESULT_FAIL:
                m_pflsResult.Load(ITEMUPGRADEGUI_FAIL_FLASHFILE)
                m_pflsResult.PlayMovie(True)

                # alarm message item upgrade success
                GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_FAIL")
            break
            case ITEM_UPGRADE_RESULT_RESET:
                m_pflsResult.Load(ITEMUPGRADEGUI_FAIL_FLASHFILE)
                m_pflsResult.PlayMovie(True)

                # alarm message item upgrade success
                if m_pGuardItem:
                    GetAlarmManager().AlarmMessage("GAME_ITEM_UPGRADE_FAIL_AND_NODEL_BY_CORE")
                else:
                    GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_FAIL")  #GetAlarmManager()->AlarmMessage("GAME_ITEM_UPGRADE_FAIL_AND_DEL");
            break
            case ITEM_UPGRADE_RESULT_DESTROY:
                m_pflsResult.Load(ITEMUPGRADEGUI_FAIL_FLASHFILE)
                m_pflsResult.PlayMovie(True)

                # alarm message item upgrade success
                if m_pGuardItem:
                    GetAlarmManager().AlarmMessage("GAME_ITEM_UPGRADE_FAIL_AND_NODEL_BY_CORE")
                else:
                    GetAlarmManager().AlarmMessage("GAME_ITEM_UPGRADE_FAIL_AND_DEL")
            break

            case _:
                break

        GetAlarmManager().FormattedAlarmMessage("DST_ITEMUPGRADE_TEXTDATA", False, None, wstrItemName.c_str(), byGrade)

    # remove the stone item
    if byStoneCount == 0:
        DeleteHoipoiStone()
    else:
        CreateStackNumber(SLOT_STONE, byStoneCount)

    # remove guard stone
    if byGuardStoneCount == 0:
        DeleteGuardStone()
    else:
        CreateStackNumber(SLOT_PROTECTION, byGuardStoneCount)


    SetState(STATE_RESULT)

def SetState(self, eState) -> "VOID":
    m_pbtnExit.ClickEnable( True )
    m_pbtnSelect.ClickEnable( False )

    DisableSlot(False)

    pInfo: "WCHAR" = None

    match eState:
        case STATE_NONE:
            # Info
            SetBasicUISetting()

            if GetIconMoveManager().IsActive():
                ShowIconDestination( True )

        break
        case STATE_UPGRADE_READYFAIL_NOMOREUPGRADE:
            # Info
            pInfo = GetDisplayStringManager().GetString( "DST_ITEMUPGRADE_MSG_UNUPGRADABLE_ITEM" )
            m_phtmlInfoText.SetHtmlFromMemory( pInfo, wcslen( pInfo ) )
        break
        case STATE_UPGRADE_READYFAIL_NOMORESTONES:
            # Info
            pInfo = GetDisplayStringManager().GetString("DST_ITEMUPGRADE_NOTIFY_NEED_TO_REGISTER_HOIPOISTONE")
            m_phtmlInfoText.SetHtmlFromMemory(pInfo, wcslen(pInfo))
        break
        case STATE_UPGRADE_READY:
            # Info
            pItemAttr = CNtlSobItemAttr( m_pUpgradeItem.GetSobAttr() )

            if m_pStoneItem == None:
                SetState(STATE_UPGRADE_READYFAIL_NOMORESTONES)
                return

            if pItemAttr.GetGrade() == NTL_ITEM_MAX_GRADE:
                SetState( STATE_UPGRADE_READYFAIL_NOMOREUPGRADE )
                return

            if m_eState == STATE_UPGRADE_READYFAIL_NOMORESTONES or m_eState == STATE_UPGRADE_READYFAIL_NOMOREUPGRADE:  # if text was changed.. set it back
                SetBasicUISetting()

            GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_BTNCLICK")

            # UpgradeButton 활성화
            m_pbtnSelect.ClickEnable( True )

        break
        case STATE_CARD_SELECT:
            DisableSlot( True )

            # Exit button disabled !!!
            m_pbtnExit.ClickEnable( False )
        break
        case STATE_UPGRADE_PROCESS:
            DisableSlot( True )

            # Exit button disabled !!!
            m_pbtnExit.ClickEnable(False)

            SendUpgradePacket()
        break
        case STATE_PACKETWAIT:
            DisableSlot( True )

            # Exit button disabled !!!
            m_pbtnExit.ClickEnable( False )
        break
        case STATE_RESULT:

            DisableSlot( True )

            if not m_pCardGui or not m_pCardGui.IsOpen():
                m_pdlgResult.Show( True )
        break

    m_eState = eState

def SendUpgradePacket(self, arg1) -> "VOID":
    byItemPlace = m_pUpgradeItem.GetParentItemSlotIdx() + CONTAINER_TYPE_BAG1
    byItemPos = m_pUpgradeItem.GetItemSlotIdx()

    byStonePlace = m_pStoneItem.GetParentItemSlotIdx() + CONTAINER_TYPE_BAG1
    byStonePos = m_pStoneItem.GetItemSlotIdx()

    if IsCouponInSlot():
        GetDboGlobal().GetGamePacketGenerator().SendItemUpgradeByCouponReq( m_hNPCSerial, byItemPlace, byItemPos, byStonePlace, byStonePos )
        SetState( STATE_PACKETWAIT )
        return

    byCorePlace = INVALID_BYTE
    byCorePos = INVALID_BYTE

    if m_pGuardItem:
        byCorePlace = m_pGuardItem.GetParentItemSlotIdx() + CONTAINER_TYPE_BAG1
        byCorePos = m_pGuardItem.GetItemSlotIdx()

    GetDboGlobal().GetGamePacketGenerator().SendItemUpgradeReq( m_hNPCSerial, byItemPlace, byItemPos, byStonePlace, byStonePos, byCorePlace, byCorePos)
    SetState( STATE_PACKETWAIT )

def ShowIconDestination(self, isPick) -> "VOID":
    if isPick:
        if GetIconMoveManager().GetSrcPlace() == PLACE_BAG:
            if m_eState == STATE_CARD_SELECT or m_eState == STATE_UPGRADE_PROCESS or m_eState == STATE_PACKETWAIT or m_eState == STATE_RESULT:
                return
            else:
                pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject( GetIconMoveManager().GetSrcSerial() ) )
                NTL_ASSERT( pSobItem, "CItemUpgradeGui::ShowIconDestination : pSobItem is must be present!" )

                pSobItemAttr = CNtlSobItemAttr( pSobItem.GetSobAttr() )
                NTL_ASSERT( pSobItemAttr, "CItemUpgradeGui::ShowIconDestination : pSobItemAttr is must be present!" )

                if IsValidUpgradeItem( pSobItemAttr ):
                    if m_pUpgradeItem == None:
                        m_anFocusEffect[SLOT_ITEM] = m_anFocusEffect[SLOT_ITEM] |= SLOT_FOCUS_CAN_MOVE
                elif IsValidHoipoiStone( pSobItemAttr ):
                    if m_pStoneItem == None:
                        m_anFocusEffect[SLOT_STONE] = m_anFocusEffect[SLOT_STONE] |= SLOT_FOCUS_CAN_MOVE
                elif IsValidProtectionStone(pSobItemAttr):
                    if m_pGuardItem == None:
                        m_anFocusEffect[SLOT_PROTECTION] = m_anFocusEffect[SLOT_PROTECTION] |= SLOT_FOCUS_CAN_MOVE
        elif GetIconMoveManager().GetSrcPlace() == PLACE_ITEMUPGRADE:
            if m_eState == STATE_CARD_SELECT or m_eState == STATE_UPGRADE_PROCESS or m_eState == STATE_PACKETWAIT or m_eState == STATE_RESULT:
                return
            else:
                pass  # TODO(snake): port the rest of this

    else:
        for i in range(0, NUM_SLOT):
            m_anFocusEffect[i] = m_anFocusEffect[i] & ~SLOT_FOCUS_CAN_MOVE

def DisableSlot(self, bDisable) -> "VOID":
    for i in range(0, NUM_SLOT):
        m_asurDisableSlot[i].Show(bDisable)

def IsUpgradableItem(self, pItemAttr) -> "RwBool":
    if pItemAttr.IsNeedToIdentify():
        return False

    pData = pItemAttr.GetItemTbl()

    if not pData:
        return False

    if EQUIP_TYPE_MAIN_WEAPON == pData.byEquip_Type or EQUIP_TYPE_SUB_WEAPON == pData.byEquip_Type or EQUIP_TYPE_ARMOR == pData.byEquip_Type:
        return True

    return False

def IsHoipoiStone(self, pItemAttr) -> "RwBool":
    if pItemAttr.IsNeedToIdentify():
        return False

    pData = pItemAttr.GetItemTbl()

    if not pData:
        return False

    if pData.byItem_Type == ITEM_TYPE_UPGRADE_STONE_WEAPON or pData.byItem_Type == ITEM_TYPE_UPGRADE_STONE_ARMOR or pData.byItem_Type == ITEM_TYPE_GREATER_UPGRADE_STONE_WEAPON or pData.byItem_Type == ITEM_TYPE_GREATER_UPGRADE_STONE_ARMOR:
        return True

    # tw: upgrade coupons go into the stone slot too
    if IsCoupon( pItemAttr ):
        return True

    return False

def IsCoupon(self, pItemAttr) -> "RwBool":
    pData = pItemAttr.GetItemTbl()
    if not pData:
        return False

    return pData.byItem_Type == ITEM_TYPE_UPGRADE_COUPON_WEAPON or
    pData.byItem_Type == ITEM_TYPE_UPGRADE_COUPON_ARMOR or
    pData.byItem_Type == ITEM_TYPE_UPGRADE_COUPON_FULL

def IsCouponInSlot(self, arg1) -> "RwBool":
    if m_pStoneItem == None:
        return False

    return IsCoupon( CNtlSobItemAttr( m_pStoneItem.GetSobAttr() ) )

# tw: a coupon only works on a not upgraded item of its kind (weapon, armor or both) within its level range
def IsValidCouponForItem(self, pItemAttr, pCouponTbl, bSendError) -> "RwBool":
    pItemTbl = pItemAttr.GetItemTbl()
    if not pItemTbl or not pCouponTbl:
        return False

    if pItemAttr.GetGrade() > 0:
        if bSendError:
            GetAlarmManager().AlarmMessage( "DST_ITEMUPGRADE_COUPON_USE_ITEM_ERR" )

        return False

    byItemTypeGroup = GetItemTypeGroup( pItemTbl.byItem_Type )

    bTypeOk = pCouponTbl.byItem_Type == ITEM_TYPE_UPGRADE_COUPON_FULL or
    ( byItemTypeGroup == ITEM_TYPE_GROUP_WEAPON and pCouponTbl.byItem_Type == ITEM_TYPE_UPGRADE_COUPON_WEAPON ) or
    ( byItemTypeGroup == ITEM_TYPE_GROUP_ARMOR and pCouponTbl.byItem_Type == ITEM_TYPE_UPGRADE_COUPON_ARMOR )

    if not bTypeOk:
        if bSendError:
            GetAlarmManager().AlarmMessage( "DST_ITEMUPGRADE_COUPON_TYPE_ERR" )

        return False

    if pItemTbl.byNeed_Min_Level < pCouponTbl.byNeed_Min_Level or pItemTbl.byNeed_Min_Level > pCouponTbl.byNeed_Max_Level:
        if bSendError:
            GetAlarmManager().AlarmMessage( "DST_ITEMUPGRADE_COUPON_LEVEL_ERR" )

        return False

    return True

def IsGuardStone(self, pItemAttr) -> "RwBool":
    if pItemAttr.IsNeedToIdentify():
        return False

    pData = pItemAttr.GetItemTbl()

    if not pData:
        return False

    if pData.byItem_Type == ITEM_TYPE_STONE_CORE or pData.byItem_Type == ITEM_TYPE_STONE_CORE_OLD or pData.byItem_Type == ITEM_TYPE_STONE_CORE_PLUS:
        return True

    return False

def IsValidUpgradeItem(self, pItemAttr, bSendError) -> "RwBool":
    pData = pItemAttr.GetItemTbl()

    if not IsUpgradableItem(pItemAttr):
        if bSendError:
            GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_NOTIFY_CAN_INSERT_ONLY_UPGRADEBLE_ITEM")

        return False

    if pItemAttr.GetGrade() >= NTL_ITEM_MAX_GRADE:  # already max level
        if bSendError:
            GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_ITEMSLOT_ERROR")

        return False


    if m_pStoneItem:  # if already stone inserted.. lets do check if item works with this stone
        pStoneItemAttr = CNtlSobItemAttr(m_pStoneItem.GetSobAttr())
        pItemData = pStoneItemAttr.GetItemTbl()
        NTL_ASSERT(pItemData, "CItemUpgradeGui::IsValidUpgradeItem : Item Must have ItemTable")

        if IsCoupon(pStoneItemAttr):
            return IsValidCouponForItem(pItemAttr, pItemData, bSendError)

        if pData.byNeed_Min_Level > pItemData.byNeed_Max_Level:
            if bSendError:
                GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_STONELEVEL")

            return False

    return True

def IsValidHoipoiStone(self, pItemAttr, bSendError) -> "RwBool":
    pData = pItemAttr.GetItemTbl()

    if not IsHoipoiStone(pItemAttr):
        if bSendError:
            GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_NOTIFY_CAN_INSERT_ONLY_HOIPOISTONE")
        return False

    if m_pUpgradeItem:
        pUpgradeItemAttr = CNtlSobItemAttr(m_pUpgradeItem.GetSobAttr())
        pItemData = pUpgradeItemAttr.GetItemTbl()
        NTL_ASSERT(pItemData, "CItemUpgradeGui::IsValidHoipoiStone : Item Must have ItemTable")

        if IsCoupon(pItemAttr):
            return IsValidCouponForItem(pUpgradeItemAttr, pData, bSendError)

        if pData.byNeed_Max_Level < pItemData.byNeed_Min_Level:
            if bSendError:
                GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_STONELEVEL")

            return False

    return True

def IsValidProtectionStone(self, pItemAttr, bSendError) -> "RwBool":
    pData = pItemAttr.GetItemTbl()

    if not IsGuardStone(pItemAttr):
        if bSendError:
            GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_NOTIFY_CAN_INSERT_ONLY_CORESTONE")

        return False


    if not m_pUpgradeItem:
        if bSendError:
            GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_ITEM_TOOTLP")  # place weapon or armor first..

        return False

    pUpgradeItemAttr = CNtlSobItemAttr(m_pUpgradeItem.GetSobAttr())
    pItemData = pUpgradeItemAttr.GetItemTbl()
    NTL_ASSERT(pItemData, "CItemUpgradeGui::IsValidProtectionStone : Item Must have ItemTable")

    # check if white stone is even required..
    if pUpgradeItemAttr.GetGrade() < 1:
        if bSendError:
            GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_GUARDSTONE_NOT_NEED")

        return False

    if pData.byNeed_Max_Level < pItemData.byNeed_Min_Level:
        if bSendError:
            GetAlarmManager().AlarmMessage("GAME_ITEM_UPGRADE_MUST_USE_PROPER_LEVEL_CORE_STONE")

        return False

    return True

def IsValidIconPickup(self, nClickIdx) -> "RwBool":
    if m_eState == STATE_CARD_SELECT or m_eState == STATE_UPGRADE_PROCESS or m_eState == STATE_PACKETWAIT or m_eState == STATE_RESULT:
        GetAlarmManager().AlarmMessage( "DST_ITEMUPGRADE_NOTIFY_CANNOT_CONTROL_STATE" )
        return False

    if IsEmptySlot( nClickIdx ):
        return False
    elif IsUpgradeItemSlot( nClickIdx ):
        GetAlarmManager().AlarmMessage( "DST_ITEMUPGRADE_NOTIFY_CANNOT_PICKUP_UPGRADE_ITEM" )
        return False

    return True

def IsValidRightBtnProc(self, nClickIdx) -> "RwBool":
    if m_eState == STATE_CARD_SELECT or m_eState == STATE_UPGRADE_PROCESS or m_eState == STATE_PACKETWAIT or m_eState == STATE_RESULT:
        GetAlarmManager().AlarmMessage( "DST_ITEMUPGRADE_NOTIFY_CANNOT_CONTROL_STATE" )
        return False

    if IsEmptySlot( nClickIdx ):
        return False

    return True

def IsEmptySlot(self, nSlotIdx) -> "RwBool":
    if nSlotIdx == SLOT_ITEM:
        if m_pUpgradeItem:
            return False
        else:
            return True
    elif nSlotIdx == SLOT_STONE:
        if m_pStoneItem:
            return False
        else:
            return True
    elif nSlotIdx == SLOT_PROTECTION:
        if m_pGuardItem:
            return False
        else:
            return True

    return False

def IsUpgradeItemSlot(self, nSlotIdx) -> "RwBool":
    return ( SLOT_ITEM == nSlotIdx ) ? True : False

def IsHoipoiStoneSlot(self, nSlotIdx) -> "RwBool":
    return (SLOT_STONE == nSlotIdx ) ? True : False

def IsGuardStoneSlot(self, nSlotIdx) -> "RwBool":
    return (SLOT_PROTECTION == nSlotIdx) ? True : False

def GetSlotObject(self, nSlotIdx) -> "CNtlSobItem":
    if IsUpgradeItemSlot( nSlotIdx ):
        return m_pUpgradeItem
    elif IsHoipoiStoneSlot( nSlotIdx ):
        return m_pStoneItem
    elif IsGuardStoneSlot(nSlotIdx):
        return m_pGuardItem

    return None

def OnMouseUp(self, key) -> "VOID":
    m_pThis.ReleaseMouse()

    if not IsShow():
        m_nLSelectedSlotIdx = -1
        m_nRSelectedSlotIdx = -1
        return

    if key.m_nID == UD_LEFT_BUTTON:
        if GetIconMoveManager().IsActive():
            if GetIconMoveManager().GetSrcSerial() != INVALID_SERIAL_ID:
                SetItemSlot(GetIconMoveManager().GetSrcSerial(), GetIconMoveManager().GetSrcPlace(), GetIconMoveManager().GetSrcSlotIdx(), m_nLSelectedSlotIdx, True)

        m_nLSelectedSlotIdx = -1
    elif key.m_nID == UD_RIGHT_BUTTON:
        if not GetIconMoveManager().IsActive():
            match m_nRSelectedSlotIdx:
                case SLOT_STONE:
                    DeleteHoipoiStone()
                break
                case SLOT_PROTECTION:
                    DeleteGuardStone()
                break
                case SLOT_ITEM:
                    DeleteUpgradeItem()
                break

                case _:
                    break

        m_nRSelectedSlotIdx = -1


def OnPaint(self, arg1) -> "VOID":
    if m_pUpgradeItem:
        m_surSlot[SLOT_ITEM].Render()

    if m_pStoneItem:
        m_surSlot[SLOT_STONE].Render()

    if m_pGuardItem:
        m_surSlot[SLOT_PROTECTION].Render()

    for i in range(0, NUM_SLOT):
        if m_anFocusEffect[i]:
            m_asurFocus[i].Render()

        m_asurDisableSlot[i].Render()

def OnMove(self, nXPos, nYPos) -> "VOID":
    rtUpgradeItemScreen = m_ppnlUpgradedItemSlot.GetScreenRect()

    m_surSlot[SLOT_ITEM].SetPosition(rtUpgradeItemScreen.left, rtUpgradeItemScreen.top)
    m_asurFocus[SLOT_ITEM].SetPosition(rtUpgradeItemScreen.left, rtUpgradeItemScreen.top)
    m_asurDisableSlot[SLOT_ITEM].SetPosition(rtUpgradeItemScreen.left, rtUpgradeItemScreen.top)

    rtStoneItemScreen = m_ppnlUpgradedStoneSlot.GetScreenRect()

    m_surSlot[SLOT_STONE].SetPosition(rtStoneItemScreen.left, rtStoneItemScreen.top)
    m_asurFocus[SLOT_STONE].SetPosition(rtStoneItemScreen.left, rtStoneItemScreen.top)
    m_asurDisableSlot[SLOT_STONE].SetPosition(rtStoneItemScreen.left, rtStoneItemScreen.top)

    rtGuardItemScreen = m_ppnlUpgradedGuardStoneSlot.GetScreenRect()

    m_surSlot[SLOT_PROTECTION].SetPosition(rtGuardItemScreen.left, rtGuardItemScreen.top)
    m_asurFocus[SLOT_PROTECTION].SetPosition(rtGuardItemScreen.left, rtGuardItemScreen.top)
    m_asurDisableSlot[SLOT_PROTECTION].SetPosition(rtGuardItemScreen.left, rtGuardItemScreen.top)


def OnClickExitBtn(self, pComponent) -> "VOID":
    if m_eState == STATE_PACKETWAIT:
        return

    GetDialogManager().CloseDialog( DIALOG_ITEMUPGRADE )

def OnClickCompoundBtn(self, pComponent) -> "VOID":
    if m_eState != STATE_UPGRADE_READY:
        return

    # a coupon always succeeds, there is nothing to roll
    if m_pCardGui and not IsCouponInSlot():
        OpenCardSelect()
    else:
        SetState( STATE_UPGRADE_PROCESS )

    if GetIconMoveManager().GetSrcPlace() == PLACE_ITEMUPGRADE:
        GetIconMoveManager().IconMoveEnd()

def OnClickCloseResult(self, pComponent) -> "VOID":
    SetReadyStateFromSlots()

    DestroyResultDialog()

def OpenCardSelect(self, arg1) -> "VOID":
    if GetInfoWndManager().GetRequestGui() == DIALOG_ITEMUPGRADE:
        GetInfoWndManager().ShowInfoWindow( False )

    # set before opening, a single card without its flash is drawn right away
    SetState( STATE_CARD_SELECT )

    # the card window takes the place of the upgrade window until it is closed
    Show( False )
    m_pCardGui.Open( not IsGuaranteedSuccess() )

def SetReadyStateFromSlots(self, arg1) -> "VOID":
    if m_pUpgradeItem == None:
        SetState( STATE_NONE )
        return

    if m_pStoneItem == None:
        SetState( STATE_UPGRADE_READYFAIL_NOMORESTONES )
        return

    pHoipoiAttr = CNtlSobItemAttr( m_pStoneItem.GetSobAttr() )
    pItemAttr = CNtlSobItemAttr( m_pUpgradeItem.GetSobAttr() )

    if not IsValidUpgradeItem( pItemAttr ):
        SetState( STATE_UPGRADE_READYFAIL_NOMOREUPGRADE )
    elif IsValidHoipoiStone( pHoipoiAttr ):
        SetState( STATE_UPGRADE_READY )
    else:
        # never leave the window in a busy state with its slots disabled
        SetState( STATE_UPGRADE_READYFAIL_NOMORESTONES )

# Mirrors the roll in CClientSession::RecvItemUpgradeReq, the server always succeeds at 100%.
def IsGuaranteedSuccess(self, arg1) -> "RwBool":
    if m_pUpgradeItem == None:
        return False

    pRateTable = API_GetTableContainer().GetItemUpgradeRateNewTable()
    if pRateTable == None:
        return False

    pItemAttr = CNtlSobItemAttr( m_pUpgradeItem.GetSobAttr() )
    pItemTbl = pItemAttr.GetItemTbl()
    if pItemTbl == None:
        return False

    pRate = sITEM_UPGRADE_RATE_NEW_TBLDAT( pRateTable.GetUpgradeRateNewTbldat( GetItemTypeGroup( pItemTbl.byItem_Type ), pItemAttr.GetGrade() ) )

    return pRate and pRate.fUpgrade_Success_Basic_Value >= 100.0

def OnCardSelected(self, arg1) -> "VOID":
    if m_eState != STATE_CARD_SELECT or m_pUpgradeItem == None or m_pStoneItem == None:
        OnCardGuiClose()
        return

    SetState( STATE_UPGRADE_PROCESS )

def OnCardGuiClose(self, arg1) -> "VOID":
    if m_eState == STATE_UPGRADE_PROCESS or m_eState == STATE_PACKETWAIT:
        return

    m_pCardGui.Close()

    Show( True )
    RaiseTop()

    SetReadyStateFromSlots()

def OnCardGuiReSelect(self, arg1) -> "VOID":
    if not CanRetryUpgrade():
        OnCardGuiClose()
        return

    SetState( STATE_CARD_SELECT )
    m_pCardGui.Open( not IsGuaranteedSuccess() )

def CanRetryUpgrade(self, arg1) -> "RwBool":
    if m_pUpgradeItem == None or m_pStoneItem == None:
        return False

    pHoipoiAttr = CNtlSobItemAttr( m_pStoneItem.GetSobAttr() )
    pItemAttr = CNtlSobItemAttr( m_pUpgradeItem.GetSobAttr() )

    return IsValidUpgradeItem( pItemAttr ) and IsValidHoipoiStone( pHoipoiAttr )

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE( DIALOG_ITEMUPGRADE, key.m_fX, key.m_fY )

def OnCaptureMouseWheel(self, nFlag, sDelta, pos) -> "VOID":
    pScrollBar = m_phtmlInfoText.GetScrollBar()

    nValue = pScrollBar.GetValue()
    nMaxValue = pScrollBar.GetMaxValue()
    nDelta = nValue - (sDelta * 18) / GUI_MOUSE_WHEEL_DELTA

    if nDelta < 0:
        nDelta = 0
    elif nDelta > nMaxValue:
        nDelta = nMaxValue

    pScrollBar.SetValue(nDelta)


def OnUpgradeItemIconMouseEnter(self, pComponent) -> "VOID":
    rtScreen = m_ppnlUpgradedItemSlot.GetScreenRect()

    if m_pUpgradeItem:
        GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_ITEM, rtScreen.left, rtScreen.top, GetSlotObject( SLOT_ITEM ), DIALOG_ITEMUPGRADE )
    else:
        GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_JUST_WTEXT, rtScreen.left, rtScreen.top, GetDisplayStringManager().GetString( "DST_ITEMUPGRADE_EX_ITEM_SLOT" ), DIALOG_ITEMUPGRADE )

    m_anFocusEffect[SLOT_ITEM] = m_anFocusEffect[SLOT_ITEM] | SLOT_FOCUS

def OnUpgradeItemIconMouseLeave(self, pComponent) -> "VOID":
    if GetInfoWndManager().GetRequestGui() == DIALOG_ITEMUPGRADE:
        GetInfoWndManager().ShowInfoWindow(False)

        m_anFocusEffect[SLOT_ITEM] = m_anFocusEffect[SLOT_ITEM] & ~SLOT_FOCUS

def OnUpgradeItemIconMouseDown(self, key) -> "VOID":
    if m_asurDisableSlot[SLOT_ITEM].IsShow():
        return

    if key.m_nID == UD_LEFT_BUTTON:
        if GetIconMoveManager().IsActive():
            m_nLSelectedSlotIdx = SLOT_ITEM
        else:
            if IsValidIconPickup(SLOT_ITEM):
                m_nLSelectedSlotIdx = SLOT_ITEM
    elif key.m_nID == UD_RIGHT_BUTTON:
        if not GetIconMoveManager().IsActive():
            if IsValidRightBtnProc(SLOT_ITEM):
                if m_pUpgradeItem:
                    m_nRSelectedSlotIdx = SLOT_ITEM

    m_pThis.CaptureMouse()

    if m_nLSelectedSlotIdx >= 0 and m_nRSelectedSlotIdx >= 0:
        m_nLSelectedSlotIdx = -1
        m_nRSelectedSlotIdx = -1
        m_pThis.ReleaseMouse()


def OnGuardItemIconMouseEnter(self, pComponent) -> "VOID":
    rtScreen = m_ppnlUpgradedGuardStoneSlot.GetScreenRect()

    if m_pGuardItem:
        GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_ITEM, rtScreen.left, rtScreen.top, GetSlotObject(SLOT_PROTECTION), DIALOG_ITEMUPGRADE)
    else:
        GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_JUST_WTEXT, rtScreen.left, rtScreen.top, GetDisplayStringManager().GetString("DST_ITEMUPGRADE_EX_GUARD_STONE_SLOT"), DIALOG_ITEMUPGRADE)

    m_anFocusEffect[SLOT_PROTECTION] = m_anFocusEffect[SLOT_PROTECTION] | SLOT_FOCUS

def OnGuardItemIconMouseLeave(self, pComponent) -> "VOID":
    if GetInfoWndManager().GetRequestGui() == DIALOG_ITEMUPGRADE:
        GetInfoWndManager().ShowInfoWindow(False)

        m_anFocusEffect[SLOT_PROTECTION] = m_anFocusEffect[SLOT_PROTECTION] & ~SLOT_FOCUS

def OnGuardItemIconMouseDown(self, key) -> "VOID":
    if m_asurDisableSlot[SLOT_PROTECTION].IsShow():
        return

    if key.m_nID == UD_LEFT_BUTTON:
        if GetIconMoveManager().IsActive():
            m_nLSelectedSlotIdx = SLOT_PROTECTION
        else:
            if IsValidIconPickup(SLOT_PROTECTION):
                m_nLSelectedSlotIdx = SLOT_PROTECTION
    elif key.m_nID == UD_RIGHT_BUTTON:
        if not GetIconMoveManager().IsActive():
            if IsValidRightBtnProc(SLOT_PROTECTION):
                if m_pGuardItem:
                    m_nRSelectedSlotIdx = SLOT_PROTECTION

    m_pThis.CaptureMouse()

    if m_nLSelectedSlotIdx >= 0 and m_nRSelectedSlotIdx >= 0:
        m_nLSelectedSlotIdx = -1
        m_nRSelectedSlotIdx = -1
        m_pThis.ReleaseMouse()

def OnStoneItemIconMouseEnter(self, pComponent) -> "VOID":
    rtScreen = m_ppnlUpgradedStoneSlot.GetScreenRect()

    if m_pStoneItem:
        GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_ITEM, rtScreen.left, rtScreen.top, GetSlotObject(SLOT_STONE), DIALOG_ITEMUPGRADE)
    else:
        GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_JUST_WTEXT, rtScreen.left, rtScreen.top, GetDisplayStringManager().GetString("DST_ITEMUPGRADE_EX_STONE_SLOT"), DIALOG_ITEMUPGRADE)

    m_anFocusEffect[SLOT_STONE] = m_anFocusEffect[SLOT_STONE] | SLOT_FOCUS

def OnStoneItemIconMouseLeave(self, pComponent) -> "VOID":
    if GetInfoWndManager().GetRequestGui() == DIALOG_ITEMUPGRADE:
        GetInfoWndManager().ShowInfoWindow(False)

        m_anFocusEffect[SLOT_STONE] = m_anFocusEffect[SLOT_STONE] & ~SLOT_FOCUS

def OnStoneItemIconMouseDown(self, key) -> "VOID":
    if m_asurDisableSlot[SLOT_STONE].IsShow():
        return

    if key.m_nID == UD_LEFT_BUTTON:
        if GetIconMoveManager().IsActive():
            m_nLSelectedSlotIdx = SLOT_STONE
        else:
            if IsValidIconPickup(SLOT_STONE):
                m_nLSelectedSlotIdx = SLOT_STONE
    elif key.m_nID == UD_RIGHT_BUTTON:
        if not GetIconMoveManager().IsActive():
            if IsValidRightBtnProc(SLOT_STONE):
                if m_pStoneItem:
                    m_nRSelectedSlotIdx = SLOT_STONE

    m_pThis.CaptureMouse()

    if m_nLSelectedSlotIdx >= 0 and m_nRSelectedSlotIdx >= 0:
        m_nLSelectedSlotIdx = -1
        m_nRSelectedSlotIdx = -1
        m_pThis.ReleaseMouse()


def OnUpgradeResultEffectEnd(self, pComponent) -> "VOID":
    if m_pUpgradeItem:
        SetState(STATE_UPGRADE_READY)
    else:
        SetState(STATE_NONE)

    DestroyResultDialog()

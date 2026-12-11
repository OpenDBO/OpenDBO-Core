# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/WareHouseGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/WareHouseGui.cpp` (1192 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from WareHouseGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from NPCTable import *  # noqa: F403 (it is fine)
from MerchantTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlWareHouse import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from ChatGui import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from MsgBoxGui import *  # noqa: F403 (it is fine)
from MsgBoxManager import *  # noqa: F403 (it is fine)


class Anonymous:  # namespace (namespaces are just classes if you squint)
    dSLOT_ROW = 4
    dSLOT_COLUMN = 4

    dSLOT_START_X = 19
    dSLOT_START_Y = 31

    dSLOT_VER_GAP = 40
    dSLOT_HORI_GAP = 40

    dHEIGHT_GAP = 30 // 공유 창고와 일반 창고의 높이 차이


#////////////////////////////////////////////////////////////////////////
#	CWarehouseGui
#////////////////////////////////////////////////////////////////////////

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_iMouseDownSlot(INVALID_INDEX)
,m_iSelectedSlot(INVALID_INDEX)
,m_iClickEffectedSlot(INVALID_INDEX)
,m_bFocus(False)
,m_byInfoWindowIndex(INVALID_BYTE)



def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CWarehouseGui::Create" )

    if not CNtlPLGui.Create("", "gui\\16Bag.srf", "gui\\Warehouse.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    Init()

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CWarehouseGui::Destroy")

    CheckInfoWindow()

    for i in range(0, NTL_MAX_BANK_ITEM_SLOT):
        m_Slot[i].Destroy()

    UnLinkMsg(g_EventSobInfoUpdate)
    UnLinkMsg(g_EventCalcPopupResult)
    UnLinkMsg(g_EventIconPopupResult)
    UnLinkMsg(g_EventPickedUpHide)
    UnLinkMsg(g_EventEnableItemIcon)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Init(self) -> "VOID":
    rect: "CRectangle" = None

    # 다이얼로그 이름 스태틱
    rect.SetRectWH(DBOGUI_DIALOG_TITLE_X, DBOGUI_DIALOG_TITLE_Y, 145, 14)
    m_pDialogName = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT )
    m_pDialogName.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pDialogName.Enable(False)

    if m_byWarehouseIndex == 0:
        m_pDialogName.SetText(GetDisplayStringManager().GetString("DST_WAREHOUSE_NAME_1"))
    elif m_byWarehouseIndex == 1:
        m_pDialogName.SetText(GetDisplayStringManager().GetString("DST_WAREHOUSE_NAME_2"))
    elif m_byWarehouseIndex == 2:
        m_pDialogName.SetText(GetDisplayStringManager().GetString("DST_WAREHOUSE_NAME_3"))
    elif m_byWarehouseIndex == NTL_COMMON_WAREHOUSE:
        m_pDialogName.SetText(GetDisplayStringManager().GetString("DST_WAREHOUSE_NAME_COMMON"))


    # 창닫기 버튼
    m_pExitButton= (gui.CButton*)GetComponent("btnExit")
    m_slotCloseButton = m_pExitButton.SigClicked().Connect(self, CWarehouseGui.ClickedCloseButton)

    # tw: the menu sorts the private bank
    pPopupMenuButton = (gui.CButton*)GetComponent("btnPopupMenu")
    if pPopupMenuButton:
        m_slotPopupMenuButton = pPopupMenuButton.SigClicked().Connect(self, CWarehouseGui.ClickedPopupMenuButton)
        pPopupMenuButton.SetToolTip(GetDisplayStringManager().GetString("DST_POPUPMENU_BUTTON_TOOLTIP"))

    # 아이템 슬롯
    for i in range(0, NTL_MAX_BANK_ITEM_SLOT):
        m_Slot[i].Create(m_pThis, (DIALOG_WAREHOUSE_1 + m_byWarehouseIndex), REGULAR_SLOT_ITEM_SOB, SDS_COUNT | SDS_LOCK)

        if m_byWarehouseIndex == NTL_COMMON_WAREHOUSE:
            m_Slot[i].SetPosition_fromParent(dSLOT_START_X + dSLOT_VER_GAP*(i%dSLOT_ROW), dSLOT_START_Y + dHEIGHT_GAP + dSLOT_HORI_GAP*(i/dSLOT_COLUMN))
        else:
            m_Slot[i].SetPosition_fromParent(dSLOT_START_X + dSLOT_VER_GAP*(i%dSLOT_ROW), dSLOT_START_Y + dSLOT_HORI_GAP*(i/dSLOT_COLUMN))

    # 슬롯 포커스 이펙트
    m_FocusEffect.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotFocusEffect") )

    # 슬롯 셀렉트 이펙트
    m_SelectEffect.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotGrayedEffect" ) )

    LinkMsg(g_EventSobInfoUpdate)
    LinkMsg(g_EventCalcPopupResult)
    LinkMsg(g_EventIconPopupResult)
    LinkMsg(g_EventPickedUpHide)
    LinkMsg(g_EventEnableItemIcon)

    # sig
    m_slotMouseDown = m_pThis.SigMouseDown().Connect( self, CWarehouseGui.OnMouseDown )
    m_slotMouseUp = m_pThis.SigMouseUp().Connect( self, CWarehouseGui.OnMouseUp )
    m_slotMove = m_pThis.SigMove().Connect( self, CWarehouseGui.OnMove)
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CWarehouseGui.OnMouseMove )
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect( self, CWarehouseGui.OnMouseLeave )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CWarehouseGui.OnPaint )
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect( self, CWarehouseGui.OnCaptureMouseDown )

def RegisterWarehouseIndex(self, byIndex) -> "VOID":
    m_byWarehouseIndex = byIndex

def UpdateItems(self) -> "VOID":
    pWarehouse = GetNtlSLGlobal().GetSobAvatar().GetWarehouse()
    hWarehouseSlotHandle = pWarehouse.GetSlotSerailID(m_byWarehouseIndex)

    if hWarehouseSlotHandle == INVALID_SERIAL_ID:
        return

    pItem = CNtlSobItem(GetNtlSobManager().GetSobObject(hWarehouseSlotHandle))
    pChildItem: "CNtlSobItem" = None
    pChildItemAttr: "CNtlSobItemAttr" = None
    rectParent = GetPosition()
    for i in range(0, NTL_MAX_BANK_ITEM_SLOT):
        pChildItem = pItem.GetChildItem(i)

        if pChildItem:
            pChildItemAttr = CNtlSobItemAttr(pChildItem.GetSobAttr())
            m_Slot[i].SetParentPosition(rectParent.left, rectParent.top)

            if m_Slot[i].GetSerial() != pChildItem.GetSerialID():
                m_Slot[i].Clear()

                if pChildItemAttr.IsNeedToIdentify():
                    # 미확인 아이템
                    m_Slot[i].SetSerialType(REGULAR_SLOT_ITEM_NOT_IDENTIFICATION)
                else:
                    m_Slot[i].SetSerialType(REGULAR_SLOT_ITEM_SOB)

                m_Slot[i].SetIcon(pChildItem.GetSerialID(), pChildItemAttr.GetStackNum())
            else:
                m_Slot[i].SetCount(pChildItemAttr.GetStackNum())
        else:
            m_Slot[i].Clear()

def ClickedCloseButton(self, pComponent) -> "VOID":
    GetDialogManager().CloseDialog(DIALOG_WAREHOUSE_1 + m_byWarehouseIndex)

def ClickedPopupMenuButton(self, pComponent) -> "VOID":
    pWarehouseBarGui = CWarehouseBarGui( GetDialogManager().GetDialog(DIALOG_WAREHOUSEBAR) )
    if not pWarehouseBarGui:
        return

    # the bank npc rides on the popup serial, the sort request needs it
    rtRect = m_pThis.GetScreenRect()
    CDboEventGenerator.IconPopupShow(True, pWarehouseBarGui.GetNPCSerial(), PLACE_SUB_WAREHOUSE_MENU, 0, rtRect.left - 35, rtRect.top - 145)

def PtinSlot(self, iX, iY) -> "RwInt8":
    for i in range(0, NTL_MAX_BANK_ITEM_SLOT):
        if m_Slot[i].PtInRect(iX, iY):
            return i

    return INVALID_BYTE

def FocusEffect(self, bPush, iSlotIdx=-1 */) -> "VOID":
    if bPush:
        iX = dSLOT_START_X + dSLOT_VER_GAP*(iSlotIdx%dSLOT_COLUMN)
        iY: "RwInt32" = None
        rect = m_pThis.GetScreenRect()

        if m_byWarehouseIndex == NTL_COMMON_WAREHOUSE:
            iY = dSLOT_START_Y + dHEIGHT_GAP + dSLOT_HORI_GAP*(iSlotIdx/dSLOT_ROW)
        else:
            iY = dSLOT_START_Y + dSLOT_HORI_GAP*(iSlotIdx/dSLOT_ROW)


        m_FocusEffect.SetRectWH(rect.left + iX, rect.top + iY, 32, 32)
        m_bFocus = True
    else:
        m_bFocus = False

def SelectEffect(self, bPush, iSlotIdx=-1 */) -> "VOID":
    if bPush:
        iX = dSLOT_START_X + dSLOT_VER_GAP*(iSlotIdx%dSLOT_COLUMN)
        iY: "RwInt32" = None
        rect = m_pThis.GetScreenRect()

        if m_byWarehouseIndex == NTL_COMMON_WAREHOUSE:
            iY = dSLOT_START_Y + dHEIGHT_GAP + dSLOT_HORI_GAP*(iSlotIdx/dSLOT_ROW)
        else:
            iY = dSLOT_START_Y + dSLOT_HORI_GAP*(iSlotIdx/dSLOT_ROW)

        m_iSelectedSlot = iSlotIdx

        m_SelectEffect.SetRectWH(rect.left + iX, rect.top + iY, 32, 32)
    else:
        m_iSelectedSlot = INVALID_INDEX

def ShowDisableSlot(self, bShow, bySlot) -> "VOID":
    m_Slot[bySlot].ShowLock(bShow)

def CheckInfoWindow(self) -> "VOID":
    if GetInfoWndManager().GetRequestGui() == DIALOG_WAREHOUSE_1 + m_byWarehouseIndex:
        if GetInfoWndManager().GetInfoWndState() == CInfoWndManager.INFOWND_UNIDENTIFIED_ITEM or GetInfoWndManager().GetInfoWndState() == CInfoWndManager.INFOWND_ITEM:
            m_byInfoWindowIndex = INVALID_BYTE
            GetInfoWndManager().ShowInfoWindow( False )

def OnMouseDown(self, key) -> "VOID":
    if GetDialogManager().GetMode() != DIALOGMODE_UNKNOWN:
        return

    iPtinSlot = PtinSlot(key.m_fX, key.m_fY)
    if iPtinSlot != INVALID_INDEX:
        m_iMouseDownSlot = iPtinSlot

        # 클릭 이벤트 시작
        m_iClickEffectedSlot = iPtinSlot
        m_Slot[m_iClickEffectedSlot].ClickEffect(True)

def OnMouseUp(self, key) -> "VOID":
    # 클릭 이벤트 종료
    if m_iClickEffectedSlot != INVALID_INDEX:
        m_Slot[m_iClickEffectedSlot].ClickEffect(False)
        m_iClickEffectedSlot = INVALID_INDEX

    if m_iMouseDownSlot == INVALID_INDEX:
        m_iMouseDownSlot = INVALID_INDEX
        return

    if m_Slot[m_iMouseDownSlot].PtInRect(key.m_fX, key.m_fY):
        if m_Slot[m_iMouseDownSlot].IsShowLock() == False:
            if key.m_nID == UD_LEFT_BUTTON:
                if GetIconMoveManager().IsActive():
                    # 창고로 물건을 옮긴다
                    pWarehouses = GetNtlSLGlobal().GetSobAvatar().GetWarehouse()
                    GetIconMoveManager().IconMovePutDown(PLACE_WAREHOUSE, pWarehouses.GetSlotSerailID(m_byWarehouseIndex), m_iMouseDownSlot)
                else:
                    if m_Slot[m_iMouseDownSlot].GetSerial() != INVALID_SERIAL_ID:
                        if key.m_dwVKey & UD_MK_CONTROL:
                            # 창고에서 아이템을 나누기 위해 계산기를 연다
                            rtScreen = m_pThis.GetScreenRect()
                            CDboEventGenerator.CalcPopupShow( True, m_Slot[m_iMouseDownSlot].GetSerial(), PLACE_WAREHOUSE, rtScreen.left, rtScreen.top, m_Slot[m_iMouseDownSlot].GetCount() )
                        else:
                            # 창고에서 물건을 집는다
                            GetIconMoveManager().IconMovePickUp(m_Slot[m_iMouseDownSlot].GetSerial(), PLACE_WAREHOUSE, m_iMouseDownSlot, m_Slot[m_iMouseDownSlot].GetCount(), m_Slot[m_iMouseDownSlot].GetTexture(), 0, 0)

                            SelectEffect(True, m_iMouseDownSlot)
            elif key.m_nID == UD_RIGHT_BUTTON:
                if GetIconMoveManager().IsActive() == False and m_Slot[m_iMouseDownSlot].GetSerial() != INVALID_SERIAL_ID:
                    uiBagIndex: "RwUInt32" = None
                    hBagHandle: "SERIAL_HANDLE" = None
                    uiSlot_of_Bag: "RwUInt32" = None

                    Logic_GetFirstEmptySlot_of_Bag(uiBagIndex, hBagHandle, uiSlot_of_Bag)

                    if uiBagIndex != INVALID_INDEX:
                        # 바로 가방으로 옮긴다
                        Logic_ItemMoveProc(m_Slot[m_iMouseDownSlot].GetSerial(), PLACE_WAREHOUSE, m_iMouseDownSlot, PLACE_BAG, hBagHandle, uiSlot_of_Bag, m_Slot[m_iMouseDownSlot].GetCount())

                        SelectEffect(False)
                    #
                    # if( m_Slot[m_iMouseDownSlot].GetSerial() != INVALID_SERIAL_ID )
                    # {
                    # int iX, iY;
                    # CRectangle& rect = m_pThis->GetScreenRect();
                    # m_Slot[m_iMouseDownSlot].GetPosition(iX, iY);
                    #
                    # CDboEventGenerator::IconPopupShow(true, m_Slot[m_iMouseDownSlot].GetSerial(), PLACE_WAREHOUSE, m_iMouseDownSlot, iX + rect.left, iY + rect.top);
                    #
                    # SelectEffect(false);
                    # }

    m_iMouseDownSlot = INVALID_INDEX

def OnMove(self, iOldX, iOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, NTL_MAX_BANK_ITEM_SLOT):
        m_Slot[i].SetParentPosition(rtScreen.left, rtScreen.top)

    m_SelectEffect.SetPositionbyParent(rtScreen.left, rtScreen.top)
    m_FocusEffect.SetPositionbyParent(rtScreen.left, rtScreen.top)

    m_bFocus = False

    CheckInfoWindow()

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    iPtinSlot = PtinSlot(nX, nY)

    if iPtinSlot != INVALID_INDEX:
        FocusEffect(True, iPtinSlot)

        # 슬롯 클릭 이펙트
        if m_iClickEffectedSlot != INVALID_INDEX:
            if m_iClickEffectedSlot == iPtinSlot:
                m_Slot[m_iClickEffectedSlot].ClickEffect(True)
            else:
                m_Slot[m_iClickEffectedSlot].ClickEffect(False)

        if m_Slot[iPtinSlot].GetSerial() != INVALID_SERIAL_ID:
            if m_Slot[iPtinSlot].GetSerialType() == REGULAR_SLOT_ITEM_NOT_IDENTIFICATION:
                if m_byInfoWindowIndex != iPtinSlot:
                    rtScreen = m_pThis.GetScreenRect()
                    GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_UNIDENTIFIED_ITEM, rtScreen.left + m_Slot[iPtinSlot].GetX_fromParent(), rtScreen.top + m_Slot[iPtinSlot].GetY_fromParent(), m_Slot[iPtinSlot].GetItemTable(), DIALOG_WAREHOUSE_1 + m_byWarehouseIndex )
                    m_byInfoWindowIndex = iPtinSlot
            else:
                if m_byInfoWindowIndex != iPtinSlot:
                    rtScreen = m_pThis.GetScreenRect()
                    GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_ITEM, rtScreen.left + m_Slot[iPtinSlot].GetX_fromParent(), rtScreen.top + m_Slot[iPtinSlot].GetY_fromParent(), m_Slot[iPtinSlot].GetSobItem(), DIALOG_WAREHOUSE_1 + m_byWarehouseIndex )
                    m_byInfoWindowIndex = iPtinSlot

            return

        m_byInfoWindowIndex = INVALID_BYTE
        GetInfoWndManager().ShowInfoWindow( False )
    else:
        FocusEffect(False)

        if m_iClickEffectedSlot != INVALID_INDEX:
            m_Slot[m_iClickEffectedSlot].ClickEffect(False)

        m_byInfoWindowIndex = INVALID_BYTE
        GetInfoWndManager().ShowInfoWindow( False )

def OnMouseLeave(self, pComponent) -> "VOID":
    FocusEffect(False)
    m_byInfoWindowIndex = INVALID_BYTE
    GetInfoWndManager().ShowInfoWindow( False )

def OnPaint(self) -> "VOID":
    for i in range(0, NTL_MAX_BANK_ITEM_SLOT):
        m_Slot[i].Paint()

    if m_iSelectedSlot != INVALID_INDEX:
        m_SelectEffect.Render()

    if m_bFocus:
        m_FocusEffect.Render()

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE_TOP_LINKED(DIALOG_WAREHOUSE_1 + m_byWarehouseIndex, key.m_fX, key.m_fY)

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        Show(True)
    else:
        Show(False)

        SelectEffect(False)
        CheckInfoWindow()

    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CWarehouseGui::HandleEvents")

    if msg.Id == g_EventSobInfoUpdate:
        if Logic_IsUpdateType(EVENT_AIUT_ITEM, msg.pData) == False:
            NTL_RETURNVOID()


        # 창고 정보를 업데이트 한다.
        UpdateItems()
    elif msg.Id == g_EventCalcPopupResult:
        pData = SDboEventCalcPopupResult( msg.pData )

        if pData.nSrcPlace == PLACE_WAREHOUSE:
            pItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pData.uiSerial ) )

            # 3개의 창고중에 해당 아이템을 가지고 있는 것을 찾는다
            if m_Slot[pItem.GetItemSlotIdx()].GetSerial() != pItem.GetSerialID():
                return

            GetIconMoveManager().IconMovePickUp( pItem.GetSerialID(), PLACE_WAREHOUSE, pItem.GetItemSlotIdx(), pData.uiValue, m_Slot[pItem.GetItemSlotIdx()].GetTexture())
    elif msg.Id == g_EventIconPopupResult:
        pPacket = SDboEventIconPopupResult( msg.pData )

        if pPacket.nSrcPlace != PLACE_WAREHOUSE:
            return

        # 3개의 창고중에 해당 아이템을 가지고 있는 것을 찾는다
        if m_Slot[pPacket.nSrcSlotIdx].GetSerial() != pPacket.uiSerial:
            return

        if pPacket.nWorkId == PMW_PICKUP:
            GetIconMoveManager().IconMovePickUp( pPacket.uiSerial, PLACE_WAREHOUSE, pPacket.nSrcSlotIdx, m_Slot[pPacket.nSrcSlotIdx].GetCount(), m_Slot[pPacket.nSrcSlotIdx].GetTexture() )
    elif msg.Id == g_EventPickedUpHide:
        nSlotIdx = msg.pData
        if nSlotIdx != PLACE_WAREHOUSE:
            return

        SelectEffect(False)
    elif msg.Id == g_EventEnableItemIcon:
        pData = SDboEventEnableItemIcon( msg.pData )

        if pData.ePlace != PLACE_WAREHOUSE:
            return

        if m_byWarehouseIndex != pData.nPlaceIdx:
            return

        ShowDisableSlot(not pData.bEnable, pData.uiSlotIdx)

    NTL_RETURNVOID()



#////////////////////////////////////////////////////////////////////////
#	CWarehouseCommonGui
#////////////////////////////////////////////////////////////////////////

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CWarehouseGui(pName)
    ,m_uiZenny(0)
,m_hNPCSerial(INVALID_SERIAL_ID)
,m_pMoneyIconTexture(None)
,m_bZennySlotDestination(False)



def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CWarehouseCommonGui::Create" )

    if not CNtlPLGui.Create("", "gui\\BasicBag.srf", "gui\\WarehouseCommon.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    rect: "CRectangle" = None

    Init()

    # 제니 버튼
    m_pZennyButton = (gui.CButton*)GetComponent("btnZenny")
    m_slotZennyButton = m_pZennyButton.SigClicked().Connect(self, CWarehouseCommonGui.ClickedZennyButton)

    # 제니 스태틱
    rect.SetRectWH(56, 36, 82, 14)
    m_pZenny = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_RIGHT )
    m_pZenny.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pZenny.SetText("0")
    m_pZenny.Enable(False)

    m_pMoneyIconTexture = Logic_CreateTexture( MONEYICON_NAME )

    # 제니 슬롯 Destination 이미지
    m_srfZennySlotDestination.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "BasicBag.srf", "srfMoneyBtnWayFocus" ) )
    m_srfZennySlotDestination.SetPositionfromParent(31, 32)

    # sig
    m_slotPostPaint = m_pZennyButton.SigPaint().Connect( self, CWarehouseCommonGui.OnPostPaint )

    LinkMsg(g_EventIconMoveClick)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CWarehouseCommonGui::Destroy")

    Logic_DeleteTexture(m_pMoneyIconTexture)
    m_pMoneyIconTexture = None

    UnLinkMsg(g_EventIconMoveClick)

    CWarehouseGui.Destroy()

    NTL_RETURNVOID()

def SetNPCHandle(self, hHandle) -> "VOID":
    m_hNPCSerial = hHandle

def GetNPCHandle(self) -> "SERIAL_HANDLE":
    return m_hNPCSerial

def ClickedZennyButton(self, pComponent) -> "VOID":
    if GetDialogManager().GetMode() != DIALOGMODE_UNKNOWN:
        return

    if GetIconMoveManager().IsActive():
        # 제니 보관
        GetIconMoveManager().IconMovePutDown(PLACE_SUB_WAREHOUSE_ZENNY, m_hNPCSerial, INVALID_INDEX)
    else:
        if m_uiZenny > 0:
            # 창고에 제니가 있다면...인출
            rect = m_pZennyButton.GetScreenRect()
            CDboEventGenerator.CalcPopupShow(True, INVALID_SERIAL_ID, PLACE_SUB_WAREHOUSE_ZENNY, rect.right, rect.bottom, m_uiZenny)

    SelectEffect(False)

def OnPostPaint(self) -> "VOID":
    if m_bZennySlotDestination:
        rtScreen = m_pThis.GetScreenRect()
        m_srfZennySlotDestination.SetPositionbyParent(rtScreen.left, rtScreen.top)
        m_srfZennySlotDestination.Render()

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CWarehouseCommonGui::HandleEvents")

    CWarehouseGui.HandleEvents(msg)

    if msg.Id == g_EventSobInfoUpdate:
        if Logic_IsUpdateType(EVENT_AIUT_WAREHOUSE, msg.pData) == False:
            NTL_RETURNVOID()


        pEvent = SNtlEventSobInfoUpdate( msg.pData )

        match pEvent.uiParam1:
            case NESWUT_ADD_ZENNY:  # 창고에 제니가 늘었다
                m_uiZenny = GetNtlSLGlobal().GetSobAvatar().GetWarehouse().GetZenny()
                m_pZenny.SetText( m_uiZenny )

                break
            case NESWUT_SUB_ZENNY:  # 창고에 제니가 줄었다
                m_uiZenny = GetNtlSLGlobal().GetSobAvatar().GetWarehouse().GetZenny()
                m_pZenny.SetText( m_uiZenny )
                break
    elif msg.Id == g_EventCalcPopupResult:
        pData = SDboEventCalcPopupResult( msg.pData )
        if pData.nSrcPlace == PLACE_SUB_WAREHOUSE_ZENNY:
            GetIconMoveManager().IconMovePickUp(INVALID_SERIAL_ID, PLACE_SUB_WAREHOUSE_ZENNY, INVALID_INDEX, pData.uiValue, m_pMoneyIconTexture)
    elif msg.Id == g_EventIconMoveClick:
        bPickUp = msg.pData

        if bPickUp:
            if GetIconMoveManager().GetSrcPlace() == PLACE_SUB_BAG_ZENNY:
                m_bZennySlotDestination = True
        else:
            m_bZennySlotDestination = False

    NTL_RETURNVOID()


#////////////////////////////////////////////////////////////////////////
#	CWarehouseBarGui
#////////////////////////////////////////////////////////////////////////

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_hNPCSerial(INVALID_SERIAL_ID)



def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CWarehouseBarGui::Create" )

    if not CNtlPLGui.Create("", "gui\\WarehouseBar.srf", "gui\\WarehouseBar.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    # 1번 창고 버튼
    m_pWarehouseBtn[0] = (gui.CButton*)GetComponent("btn1")
    m_pWarehouseBtn[0].SetToolTip(GetDisplayStringManager().GetString("DST_WAREHOUSE_NAME_1"))
    m_pWarehouseBtn[0].ClickEnable(False)
    m_slotWarehouseBtn[0] = m_pWarehouseBtn[0].SigClicked().Connect(self, CWarehouseBarGui.Clicked_1_Button)

    # 2번 창고 버튼
    m_pWarehouseBtn[1] = (gui.CButton*)GetComponent("btn2")
    m_pWarehouseBtn[1].SetToolTip(GetDisplayStringManager().GetString("DST_WAREHOUSE_NAME_2"))
    m_pWarehouseBtn[1].ClickEnable(False)
    m_slotWarehouseBtn[1] = m_pWarehouseBtn[1].SigClicked().Connect(self, CWarehouseBarGui.Clicked_2_Button)

    # 3번 창고 버튼
    m_pWarehouseBtn[2] = (gui.CButton*)GetComponent("btn3")
    m_pWarehouseBtn[2].SetToolTip(GetDisplayStringManager().GetString("DST_WAREHOUSE_NAME_3"))
    m_pWarehouseBtn[2].ClickEnable(False)
    m_slotWarehouseBtn[2] = m_pWarehouseBtn[2].SigClicked().Connect(self, CWarehouseBarGui.Clicked_3_Button)

    # 공유 창고 버튼
    m_pWarehouseBtn[3] = (gui.CButton*)GetComponent("btnCommon")
    m_pWarehouseBtn[3].SetToolTip(GetDisplayStringManager().GetString("DST_WAREHOUSE_NAME_COMMON"))
    m_pWarehouseBtn[3].ClickEnable(False)
    m_slotWarehouseBtn[3] = m_pWarehouseBtn[3].SigClicked().Connect(self, CWarehouseBarGui.Clicked_Common_Button)

    # 모든 창고 버튼
    m_p_All_Button = (gui.CButton*)GetComponent("btnAll")
    m_p_All_Button.SetToolTip(GetDisplayStringManager().GetString("DST_WAREHOUSE_ALL"))
    m_slot_All_Button = m_p_All_Button.SigClicked().Connect(self, CWarehouseBarGui.ClickedAllButton)

    # 창닫기 버튼
    m_pExitButton= (gui.CButton*)GetComponent("btnExit")
    m_slotCloseButton = m_pExitButton.SigClicked().Connect(self, CWarehouseBarGui.ClickedCloseButton)

    # sig
    m_slotMove = m_pThis.SigMove().Connect( self, CWarehouseBarGui.OnMove )
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect( self, CWarehouseBarGui.OnCaptureMouseDown )

    LinkMsg(g_EventNPCDialogOpen)
    LinkMsg(g_EventSobInfoUpdate)
    LinkMsg(g_EventCharObjDelete)
    LinkMsg(g_EventDialog)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CWarehouseBarGui::Destroy")

    UnLinkMsg(g_EventNPCDialogOpen)
    UnLinkMsg(g_EventSobInfoUpdate)
    UnLinkMsg(g_EventCharObjDelete)
    UnLinkMsg(g_EventDialog)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def RegisterWarehouse(self, byIndex, pWarehouseGui) -> "VOID":
    m_pWareHouseGui[byIndex] = pWarehouseGui

def GetNPCSerial(self) -> "SERIAL_HANDLE":
    return m_hNPCSerial

def Clicked_1_Button(self, pComponent) -> "VOID":
    # 기본 창고
    GetDialogManager().SwitchDialog(DIALOG_WAREHOUSE_1)

def Clicked_2_Button(self, pComponent) -> "VOID":
    pWarehouse = GetNtlSLGlobal().GetSobAvatar().GetWarehouse()
    if pWarehouse.GetSlotSerailID(1) != INVALID_SERIAL_ID:
        GetDialogManager().SwitchDialog(DIALOG_WAREHOUSE_2)

def Clicked_3_Button(self, pComponent) -> "VOID":
    pWarehouse = GetNtlSLGlobal().GetSobAvatar().GetWarehouse()
    if pWarehouse.GetSlotSerailID(2) != INVALID_SERIAL_ID:
        GetDialogManager().SwitchDialog(DIALOG_WAREHOUSE_3)

def Clicked_Common_Button(self, pComponent) -> "VOID":
    pWarehouse = GetNtlSLGlobal().GetSobAvatar().GetWarehouse()
    if pWarehouse.IsHaveCommonWarehouse():
        GetDialogManager().SwitchDialog(DIALOG_WAREHOUSE_COMMON)

def ClickedAllButton(self, pComponent) -> "VOID":
    # 창고가 하나라도 열려있다면 전부 닫는다
    bOpen = False

    pWarehouse = GetNtlSLGlobal().GetSobAvatar().GetWarehouse()
    for i in range(0, NTL_MAX_BANKSLOT_COUNT):
        if pWarehouse.GetSlotSerailID(i) != INVALID_SERIAL_ID:
            if GetDialogManager().IsOpenDialog(DIALOG_WAREHOUSE_1 + i):
                bOpen = True
                break

    for i in range(0, NTL_MAX_BANKSLOT_COUNT):
        if pWarehouse.GetSlotSerailID(i) != INVALID_SERIAL_ID:
            if bOpen:
                if i == 0:
                    GetDialogManager().CloseDialog(DIALOG_WAREHOUSE_1 + i)
                else:
                    GetDialogManager().CloseDialog(DIALOG_WAREHOUSE_1 + i, False)
            else:
                if i == 0:
                    GetDialogManager().OpenDialog(DIALOG_WAREHOUSE_1 + i)
                else:
                    GetDialogManager().OpenDialog(DIALOG_WAREHOUSE_1 + i, INVALID_SERIAL_ID, False)

def ClickedCloseButton(self, pComponent) -> "VOID":
    # 서버에 창고 이용이 끝났음을 알린다
    GetDboGlobal().GetGamePacketGenerator().SendBankEnd()

def CloseWarehouse(self) -> "VOID":
    GetDialogManager().SwitchBag(False)

    m_hNPCSerial = INVALID_SERIAL_ID
    (m_pWareHouseGui[NTL_COMMON_WAREHOUSE]).SetNPCHandle(INVALID_SERIAL_ID)

def OnMove(self, iOldX, iOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()
    MoveLinkedPLGui(rtScreen.left - iOldX, rtScreen.top - iOldY)

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE(DIALOG_WAREHOUSEBAR, key.m_fX, key.m_fY)

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        Show(True)
    else:
        if GetIconMoveManager().GetSrcPlace() == PLACE_WAREHOUSE or GetIconMoveManager().GetSrcPlace() == PLACE_SUB_WAREHOUSE_ZENNY:
            GetIconMoveManager().IconMoveEnd()

        pWorldConcept = GetNtlWorldConcept().FindGradeExtController(WORLD_CONCEPT_SECOND_GRADE)
        if pWorldConcept and pWorldConcept.GetConceptType() == WORLD_PLAY_NPC_COMMU:
            if pWorldConcept.GetState() == WORLD_NPC_WAREHOUSE:
                ClickedCloseButton(None)
        else:
            Show(False)
            Logic_CancelNpcFacing()
            Logic_EndMascotExSkill()

            # 창고 아이템을 버리려고 띄운 메세지 박스를 닫는다
            listMSGBOX: "CMsgBoxManager.LIST_MSGBOX" = None
            GetMsgBoxManager().GetMsgBox("DST_ITEM_CONFIRM_DROP", listMSGBOX)

            for each( CMsgBoxGui* pMsgBox in listMSGBOX )
                hItem = pMsgBox.GetMsgBoxData().sItemInfo.hSerial
                RwUInt8 byWarehouseIndex, bySlot_of_warehouse

                if Logic_FindWarehouseItem(hItem, byWarehouseIndex, bySlot_of_warehouse):
                    GetMsgBoxManager().DeleteMsgBox(pMsgBox)

            for i in range(0, NTL_MAX_BANKSLOT_COUNT):
                if not m_pWareHouseGui[i]:
                    continue

                for k in range(0, NTL_MAX_BANK_ITEM_SLOT):
                    m_pWareHouseGui[i].ShowDisableSlot(False, k)

    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CWarehouseBarGui::HandleEvents")

    if msg.Id == g_EventNPCDialogOpen:
        pData = SDboNpcDialogOpen( msg.pData )

        if pData.eDialog != DIALOG_WAREHOUSEBAR:
            NTL_RETURNVOID()

        if GetDialogManager().IsOpenDialog(DIALOG_WAREHOUSEBAR):
            NTL_RETURNVOID()

        if m_hNPCSerial == pData.hSerialId:
            NTL_RETURNVOID()

        m_hNPCSerial = pData.hSerialId

        # 창고 열기를 서버에 요청한다
        bPacketLock = False
        bSendSuccess = GetDboGlobal().GetGamePacketGenerator().SendBankStart(m_hNPCSerial, bPacketLock)

        if bPacketLock and not bSendSuccess:
            m_hNPCSerial = INVALID_SERIAL_ID

            Logic_CancelNpcFacing()
    elif msg.Id == g_EventSobInfoUpdate:
        if Logic_IsUpdateType(EVENT_AIUT_WAREHOUSE, msg.pData) == False:
            NTL_RETURNVOID()


        pEvent = SNtlEventSobInfoUpdate( msg.pData )

        match pEvent.uiParam1:
            case NESWUT_WAREHOUSE_START:
                # 창고 컨트롤 바 열기
                GetDialogManager().OpenDialog(DIALOG_WAREHOUSEBAR, pEvent.hSerialId, False)

                # 창고 열기
                pWarehouse = GetNtlSLGlobal().GetSobAvatar().GetWarehouse()
                for i in range(0, NTL_MAX_BANKSLOT_COUNT):
                    if pWarehouse.GetSlotSerailID(i) != INVALID_SERIAL_ID:
                        GetDialogManager().OpenDialog(DIALOG_WAREHOUSE_1 + i, INVALID_SERIAL_ID, False)
                NTL_ASSERT(pWarehouse.GetSlotSerailID(0) != INVALID_SERIAL_ID, "CWarehouseBarGui::HandleEvents, Not exist bagic warehouse")

                # 가방 열기
                GetDialogManager().SwitchBag( True )

                # opened by the remote warehouse skill of the mascot
                if pEvent.hSerialId == INVALID_SERIAL_ID:
                    Logic_BeginMascotExSkill()

                # NPC 번호
                m_hNPCSerial = pEvent.hSerialId
                (m_pWareHouseGui[NTL_COMMON_WAREHOUSE]).SetNPCHandle(m_hNPCSerial)

                break
            case NESWUT_BUY_SLOT:
                byCount = 0
                rect = GetPosition()
                pWarehouse = GetNtlSLGlobal().GetSobAvatar().GetWarehouse()
                for i in range(0, NTL_MAX_BANKSLOT_COUNT):
                    if pWarehouse.GetSlotSerailID(i) != INVALID_SERIAL_ID:
                        if byCount == 0:
                            m_pWareHouseGui[i].SetPosition(rect.left, rect.bottom + NTL_LINKED_DIALOG_GAP)
                            rect = m_pWareHouseGui[i].GetPosition()
                        elif byCount == 1:
                            m_pWareHouseGui[i].SetPosition(rect.left, rect.bottom + NTL_LINKED_DIALOG_GAP + 3)
                        elif byCount == 2:
                            m_pWareHouseGui[i].SetPosition(rect.right + NTL_LINKED_DIALOG_GAP, GetPosition().top)
                            rect = m_pWareHouseGui[i].GetPosition()
                        elif byCount == 3:
                            m_pWareHouseGui[i].SetPosition(rect.left, rect.bottom + NTL_LINKED_DIALOG_GAP + 3)

                        m_pWarehouseBtn[i].ClickEnable(True)
                        byCount += 1

                break
            case NESWUT_CLOSE:
                GetNtlWorldConcept().RemoveWorldPlayConcept( WORLD_PLAY_NPC_COMMU )
                Logic_EndMascotExSkill()

                GetDialogManager().CloseDialog(DIALOG_WAREHOUSEBAR, False)
                GetDialogManager().CloseDialog(DIALOG_WAREHOUSE_1, False)
                GetDialogManager().CloseDialog(DIALOG_WAREHOUSE_2, False)
                GetDialogManager().CloseDialog(DIALOG_WAREHOUSE_3, False)
                GetDialogManager().CloseDialog(DIALOG_WAREHOUSE_COMMON, False)

                CloseWarehouse()
                break
    elif msg.Id == g_EventCharObjDelete:
        # 갑자기 캐릭터가 사라졋다
        pDeleteSerial = SERIAL_HANDLE( msg.pData )

        if m_hNPCSerial == *pDeleteSerial:
            # 서버에 창고 이용이 끝났음을 알린다
            GetDboGlobal().GetGamePacketGenerator().SendBankEnd()
    elif msg.Id == g_EventDialog:
        pEvent = msg.pData

        if pEvent.iDestDialog == DIALOG_WAREHOUSEBAR:
            if pEvent.iType == DIALOGEVENT_NPC_BYEBYE:
                # 서버에 창고 이용이 끝났음을 알린다
                GetDboGlobal().GetGamePacketGenerator().SendBankEnd()
            elif pEvent.iType == DIALOGEVENT_OPEN_FAIL_NPC_DIALOG:
                Logic_CancelNpcFacing()

                CloseWarehouse()

    NTL_RETURNVOID()

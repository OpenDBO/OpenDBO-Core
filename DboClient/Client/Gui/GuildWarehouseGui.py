# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GuildWarehouseGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/GuildWarehouseGui.cpp` (1095 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from GuildWarehouseGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from NPCTable import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlGuildWarehouse import *  # noqa: F403 (it is fine)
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
from PopupManager import *  # noqa: F403 (it is fine)


class Anonymous:  # namespace (namespaces are just classes if you squint)
    dGUILDWAREHOUSE_ADDON_INDEX = 0

    dSLOT_ROW = 4
    dSLOT_COLUMN = 4

    dSLOT_START_X = 19
    dSLOT_START_Y = 31

    dSLOT_VER_GAP = 40
    dSLOT_HORI_GAP = 40

    dHEIGHT_GAP = 30 //Height difference between warehouse and general warehouse where zeni can be stored

CGuildWarehouseBar* CGuildWarehouseBar.m_pInstance = None


#////////////////////////////////////////////////////////////////////////
#	CGuildWarehouseGui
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
    NTL_FUNCTION( "CGuildWarehouseGui::Create" )

    if not CNtlPLGui.Create("", "gui\\32Bag.srf", "gui\\GuildWarehouse.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    Init()

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CGuildWarehouseGui::Destroy")

    CheckInfoWindow()

    for i in range(0, NTL_MAX_GUILD_ITEM_SLOT):
        m_Slot[i].Destroy()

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
    rect.SetRectWH(DBOGUI_DIALOG_TITLE_X, DBOGUI_DIALOG_TITLE_Y, 175, 16)
    m_pDialogName = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT )
    m_pDialogName.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pDialogName.Enable(False)

    if m_byWarehouseIndex == 0:
        m_pDialogName.SetText(GetDisplayStringManager().GetString("DST_GUILDWAREHOUSE_TITLE_1"))
    elif m_byWarehouseIndex == 1:
        m_pDialogName.SetText(GetDisplayStringManager().GetString("DST_GUILDWAREHOUSE_TITLE_2"))
    elif m_byWarehouseIndex == 2:
        m_pDialogName.SetText(GetDisplayStringManager().GetString("DST_GUILDWAREHOUSE_TITLE_3"))

    # 창닫기 버튼
    m_pExitButton= (gui.CButton*)GetComponent("btnExit")
    m_slotCloseButton = m_pExitButton.SigClicked().Connect(self, CGuildWarehouseGui.ClickedCloseButton)

    # 슬롯 포커스 이펙트
    m_FocusEffect.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotFocusEffect") )

    # 슬롯 셀렉트 이펙트
    m_SelectEffect.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotGrayedEffect" ) )

    SetupItems()

    LinkMsg(g_EventCalcPopupResult)
    LinkMsg(g_EventIconPopupResult)
    LinkMsg(g_EventPickedUpHide)
    LinkMsg(g_EventEnableItemIcon)

    # sig
    m_slotMouseDown = m_pThis.SigMouseDown().Connect( self, CGuildWarehouseGui.OnMouseDown )
    m_slotMouseUp = m_pThis.SigMouseUp().Connect( self, CGuildWarehouseGui.OnMouseUp )
    m_slotMove = m_pThis.SigMove().Connect( self, CGuildWarehouseGui.OnMove)
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CGuildWarehouseGui.OnMouseMove )
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect( self, CGuildWarehouseGui.OnMouseLeave )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CGuildWarehouseGui.OnPaint )
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect( self, CGuildWarehouseGui.OnCaptureMouseDown )

def RegisterWarehouseIndex(self, byIndex) -> "VOID":
    m_byWarehouseIndex = byIndex

def SetItem(self, pSlotData, byPos) -> "VOID":
    NTL_ASSERT(pSlotData, "CGuildWarehouseGui::SetItem, Invalid guild warehouse slot data pointer")

    if pSlotData.hHandle == INVALID_SERIAL_ID:
        m_Slot[byPos].Clear()
    else:
        m_Slot[byPos].SetIcon(pSlotData.pITEM_TBLDAT.tblidx, pSlotData.byStackcount)

def SetupItems(self) -> "VOID":
    NTL_ASSERT(0 <= m_byWarehouseIndex and m_byWarehouseIndex < NTL_MAX_GUILD_BANK_COUNT, "CGuildWarehouseGui::SetupItems, Invalud guild warehouse of index : " << m_byWarehouseIndex)

    pGuildWarehouse = GetNtlSLGlobal().GetSobAvatar().GetGuildWarehouse()
    rtRect = GetPosition()

    for i in range(0, NTL_MAX_GUILD_ITEM_SLOT):
        pSlotData = pGuildWarehouse.GetItem(m_byWarehouseIndex, i)

        if pSlotData.hHandle == INVALID_SERIAL_ID:
            m_Slot[i].Create(m_pThis, (DIALOG_GUILD_WAREHOUSE_1 + m_byWarehouseIndex), REGULAR_SLOT_ITEM_TABLE, SDS_COUNT | SDS_LOCK)
        else:
            if pSlotData.bNeedToIdentify:
                m_Slot[i].Create(m_pThis, (DIALOG_GUILD_WAREHOUSE_1 + m_byWarehouseIndex), REGULAR_SLOT_ITEM_NOT_IDENTIFICATION, SDS_COUNT | SDS_LOCK)
            else:
                m_Slot[i].Create(m_pThis, (DIALOG_GUILD_WAREHOUSE_1 + m_byWarehouseIndex), REGULAR_SLOT_ITEM_TABLE, SDS_COUNT | SDS_LOCK)

            m_Slot[i].SetIcon(pSlotData.pITEM_TBLDAT.tblidx, pSlotData.byStackcount)

        if m_byWarehouseIndex == dGUILDWAREHOUSE_ADDON_INDEX:
            m_Slot[i].SetPosition_fromParent(dSLOT_START_X + dSLOT_VER_GAP*(i%dSLOT_ROW), dSLOT_START_Y + dHEIGHT_GAP + dSLOT_HORI_GAP*(i/dSLOT_COLUMN))
        else:
            m_Slot[i].SetPosition_fromParent(dSLOT_START_X + dSLOT_VER_GAP*(i%dSLOT_ROW), dSLOT_START_Y + dSLOT_HORI_GAP*(i/dSLOT_COLUMN))

        m_Slot[i].SetParentPosition(rtRect.left, rtRect.top)

def ClickedCloseButton(self, pComponent) -> "VOID":
    GetDialogManager().CloseDialog(DIALOG_GUILD_WAREHOUSE_1 + m_byWarehouseIndex)

def PtinSlot(self, iX, iY) -> "RwInt8":
    for i in range(0, NTL_MAX_GUILD_ITEM_SLOT):
        if m_Slot[i].PtInRect(iX, iY):
            return i

    return INVALID_BYTE

def FocusEffect(self, bPush, iSlotIdx=-1 */) -> "VOID":
    if bPush:
        iX = dSLOT_START_X + dSLOT_VER_GAP*(iSlotIdx%dSLOT_COLUMN)
        iY: "RwInt32" = None
        rect = m_pThis.GetScreenRect()

        if m_byWarehouseIndex == dGUILDWAREHOUSE_ADDON_INDEX:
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

        if m_byWarehouseIndex == dGUILDWAREHOUSE_ADDON_INDEX:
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
    if GetInfoWndManager().GetRequestGui() == DIALOG_GUILD_WAREHOUSE_1 + m_byWarehouseIndex:
        m_byInfoWindowIndex = INVALID_BYTE
        GetInfoWndManager().ShowInfoWindow( False )

def OnMouseDown(self, key) -> "VOID":
    if GetDialogManager().GetMode() != DIALOGMODE_UNKNOWN:
        return

    iPtinSlot = PtinSlot(key.m_fX, key.m_fY)
    if iPtinSlot != INVALID_INDEX:
        m_iMouseDownSlot = iPtinSlot
        m_pThis.CaptureMouse()

        # 클릭 이벤트 시작
        m_iClickEffectedSlot = iPtinSlot
        m_Slot[m_iClickEffectedSlot].ClickEffect(True)
    else:
        if m_iClickEffectedSlot != INVALID_INDEX:
            m_Slot[m_iClickEffectedSlot].ClickEffect(True)

        m_iMouseDownSlot = INVALID_INDEX
        m_iClickEffectedSlot = INVALID_INDEX

def OnMouseUp(self, key) -> "VOID":
    m_pThis.ReleaseMouse()

    # 클릭 이벤트 종료
    if m_iClickEffectedSlot != INVALID_INDEX:
        m_Slot[m_iClickEffectedSlot].ClickEffect(False)
        m_iClickEffectedSlot = INVALID_INDEX

    if not IsShow():
        m_iClickEffectedSlot = INVALID_INDEX
        return

    if m_iMouseDownSlot == INVALID_INDEX:
        return

    if m_Slot[m_iMouseDownSlot].PtInRect(key.m_fX, key.m_fY):
        if m_Slot[m_iMouseDownSlot].IsShowLock() == False:
            if key.m_nID == UD_LEFT_BUTTON:
                pGuildWarehouse = GetNtlSLGlobal().GetSobAvatar().GetGuildWarehouse()

                if GetIconMoveManager().IsActive():
                    # 창고로 물건을 옮긴다. 선택한 아이템의 부모 핸들이 아니라 창고의 인덱스를 보낸다
                    GetIconMoveManager().IconMovePutDown(PLACE_GUILD_WAREHOUSE, m_byWarehouseIndex, m_iMouseDownSlot)
                else:
                    if m_Slot[m_iMouseDownSlot].GetSerial() != INVALID_SERIAL_ID:
                        pSlotData = pGuildWarehouse.GetItem(m_byWarehouseIndex, m_iMouseDownSlot)
                        NTL_ASSERT(pSlotData, "CGuildWarehouseGui::OnMouseUp, Not exist guild warehouse item of index : " << m_byWarehouseIndex << " of slot : " << m_iMouseDownSlot)

                        if key.m_dwVKey & UD_MK_CONTROL:
                            # 창고에서 아이템을 나누기 위해 계산기를 연다
                            rtScreen = m_pThis.GetScreenRect()
                            CDboEventGenerator.CalcPopupShow( True, pSlotData.hHandle, PLACE_GUILD_WAREHOUSE, rtScreen.left, rtScreen.top, m_Slot[m_iMouseDownSlot].GetCount() )
                        else:
                            # 창고에서 물건을 집는다.
                            GetIconMoveManager().IconMovePickUp(pSlotData.hHandle, PLACE_GUILD_WAREHOUSE, m_iMouseDownSlot, pSlotData.byStackcount, m_Slot[m_iMouseDownSlot].GetTexture(), pSlotData.pITEM_TBLDAT.tblidx)

                            SelectEffect(True, m_iMouseDownSlot)
            elif key.m_nID == UD_RIGHT_BUTTON:
                if GetIconMoveManager().IsActive() == False and m_Slot[m_iMouseDownSlot].GetSerial() != INVALID_SERIAL_ID:
                    uiBagIndex: "RwUInt32" = None
                    hBagHandle: "SERIAL_HANDLE" = None
                    uiSlot_of_Bag: "RwUInt32" = None

                    Logic_GetFirstEmptySlot_of_Bag(uiBagIndex, hBagHandle, uiSlot_of_Bag)

                    if uiBagIndex != INVALID_INDEX:
                        pGuildWarehouse = GetNtlSLGlobal().GetSobAvatar().GetGuildWarehouse()
                        pSlotData = pGuildWarehouse.GetItem(m_byWarehouseIndex, m_iMouseDownSlot)
                        NTL_ASSERT(pSlotData, "CGuildWarehouseGui::OnMouseUp, Not exist guild warehouse item of index : " << m_byWarehouseIndex << " of slot : " << m_iMouseDownSlot)

                        # 바로 가방으로 옮긴다
                        Logic_ItemMoveProc(pSlotData.hHandle, PLACE_GUILD_WAREHOUSE, m_iMouseDownSlot, PLACE_BAG, hBagHandle, uiSlot_of_Bag, m_Slot[m_iMouseDownSlot].GetCount())

                        SelectEffect(False)

    m_iMouseDownSlot = INVALID_INDEX

def OnMove(self, iOldX, iOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, NTL_MAX_GUILD_ITEM_SLOT):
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
                    pGuildWarehouse = GetNtlSLGlobal().GetSobAvatar().GetGuildWarehouse()
                    pSlotData = pGuildWarehouse.GetItem(m_byWarehouseIndex, iPtinSlot)
                    NTL_ASSERT(pSlotData, "CGuildWarehouseGui::OnMouseMove, Not exist guild warehouse item of index " << m_byWarehouseIndex << " of slot : " << iPtinSlot)

                    GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_UNIDENTIFIED_ITEM, rtScreen.left + m_Slot[iPtinSlot].GetX_fromParent(), rtScreen.top + m_Slot[iPtinSlot].GetY_fromParent(), pSlotData.pITEM_TBLDAT, DIALOG_GUILD_WAREHOUSE_1 + m_byWarehouseIndex )
                    m_byInfoWindowIndex = iPtinSlot
            else:
                if m_byInfoWindowIndex != iPtinSlot:
                    rtScreen = m_pThis.GetScreenRect()
                    pGuildWarehouse = GetNtlSLGlobal().GetSobAvatar().GetGuildWarehouse()
                    pSlotData = pGuildWarehouse.GetItem(m_byWarehouseIndex, iPtinSlot)
                    NTL_ASSERT(pSlotData, "CGuildWarehouseGui::OnMouseMove, Not exist guild warehouse item of index " << m_byWarehouseIndex << " of slot : " << iPtinSlot)
                    item_Profile: "sITEM_PROFILE" = None

                    item_Profile.handle = pSlotData.hHandle
                    item_Profile.tblidx = pSlotData.pITEM_TBLDAT.tblidx
                    item_Profile.byPlace = pSlotData.byServerPlace
                    item_Profile.byPos = pSlotData.byPos
                    item_Profile.byStackcount = pSlotData.byStackcount
                    item_Profile.byRank = pSlotData.byRank
                    item_Profile.byCurDur = pSlotData.byCurDur
                    item_Profile.bNeedToIdentify = B2b(pSlotData.bNeedToIdentify)
                    item_Profile.byGrade = pSlotData.byGrade
                    item_Profile.byBattleAttribute = pSlotData.byBattleAttribute
                    item_Profile.byRestrictState = pSlotData.byRestrictState

                    memcpy(item_Profile.sOptionSet, pSlotData.sOptionSet, len(sITEM_OPTION_SET))

                    GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_PROFILE_ITEM, rtScreen.left + m_Slot[iPtinSlot].GetX_fromParent(), rtScreen.top + m_Slot[iPtinSlot].GetY_fromParent(), item_Profile, DIALOG_GUILD_WAREHOUSE_1 + m_byWarehouseIndex )
                    m_byInfoWindowIndex = iPtinSlot
        else:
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
    for i in range(0, NTL_MAX_GUILD_ITEM_SLOT):
        m_Slot[i].Paint()

    if m_iSelectedSlot != INVALID_INDEX:
        m_SelectEffect.Render()

    if m_bFocus:
        m_FocusEffect.Render()

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE_TOP_LINKED(DIALOG_GUILD_WAREHOUSE_1 + m_byWarehouseIndex, key.m_fX, key.m_fY)

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        Show(True)
    else:
        Show(False)

        SelectEffect(False)
        CheckInfoWindow()

    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CGuildWarehouseGui::HandleEvents")

    if msg.Id == g_EventCalcPopupResult:
        pEvent = SDboEventCalcPopupResult( msg.pData )

        if pEvent.nSrcPlace == PLACE_GUILD_WAREHOUSE:
            pGuildWarehouse = GetNtlSLGlobal().GetSobAvatar().GetGuildWarehouse()

            # 3개의 창고중에 해당 아이템을 가지고 있는 것을 찾는다
            pSlotData = pGuildWarehouse.GetItem(pEvent.uiSerial)
            NTL_ASSERT(pSlotData, "CGuildWarehouseGui::HandleEvents, Not exist item of handle : " << pEvent.uiSerial <<" in guild warehouse")

            if m_byWarehouseIndex == (pSlotData.byServerPlace - CONTAINER_TYPE_GUILD_FIRST):
                GetIconMoveManager().IconMovePickUp(pSlotData.hHandle, PLACE_GUILD_WAREHOUSE, pSlotData.byPos, pEvent.uiValue, m_Slot[pSlotData.byPos].GetTexture())
    elif msg.Id == g_EventIconPopupResult:
        pEvent = SDboEventIconPopupResult( msg.pData )

        if pEvent.nSrcPlace != PLACE_GUILD_WAREHOUSE:
            return

        # 3개의 창고중에 해당 아이템을 가지고 있는 것을 찾는다
        pGuildWarehouse = GetNtlSLGlobal().GetSobAvatar().GetGuildWarehouse()
        pSlotData = pGuildWarehouse.GetItem(pEvent.uiSerial)
        NTL_ASSERT(pSlotData, "CGuildWarehouseGui::HandleEvents, Not exist item of handle : " << pEvent.uiSerial <<" in guild warehouse")

        if pSlotData.hHandle != pEvent.uiSerial:
            NTL_RETURNVOID()

        if pEvent.nWorkId != PMW_PICKUP:
            NTL_RETURNVOID()

        if m_byWarehouseIndex == (pSlotData.byServerPlace - CONTAINER_TYPE_GUILD_FIRST):
            GetIconMoveManager().IconMovePickUp(pEvent.uiSerial, PLACE_GUILD_WAREHOUSE, pEvent.nSrcSlotIdx, m_Slot[pEvent.nSrcSlotIdx].GetCount(), m_Slot[pEvent.nSrcSlotIdx].GetTexture() )
    elif msg.Id == g_EventPickedUpHide:
        nSlotIdx = msg.pData
        if nSlotIdx != PLACE_GUILD_WAREHOUSE:
            NTL_RETURNVOID()

        SelectEffect(False)
    elif msg.Id == g_EventEnableItemIcon:
        pEvent = SDboEventEnableItemIcon( msg.pData )

        if pEvent.ePlace != PLACE_GUILD_WAREHOUSE:
            NTL_RETURNVOID()

        if m_byWarehouseIndex != pEvent.nPlaceIdx:
            NTL_RETURNVOID()

        ShowDisableSlot(not pEvent.bEnable, pEvent.uiSlotIdx)

    NTL_RETURNVOID()



#////////////////////////////////////////////////////////////////////////
#	CGuildWarehouseAddonGui
#////////////////////////////////////////////////////////////////////////

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CGuildWarehouseGui(pName)
    ,m_pMoneyIconTexture(None)
,m_bZennySlotDestination(False)



def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CGuildWarehouseAddonGui::Create" )

    if not CNtlPLGui.Create("", "gui\\GuildWarehouseAddon.srf", "gui\\GuildWarehouseAddon.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    rect: "CRectangle" = None

    Init()

    # 제니 버튼
    m_pZennyButton = (gui.CButton*)GetComponent("btnZenny")
    m_slotZennyButton = m_pZennyButton.SigClicked().Connect(self, CGuildWarehouseAddonGui.ClickedZennyButton)

    # 제니 스태틱
    rect.SetRectWH(56, 36, 82, 14)
    m_pZenny = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_RIGHT )
    m_pZenny.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pZenny.Enable(False)

    pGuildWarehouse = GetNtlSLGlobal().GetSobAvatar().GetGuildWarehouse()
    m_pZenny.SetText( Logic_FormatZeni(pGuildWarehouse.GetZenny()) )

    m_pMoneyIconTexture = Logic_CreateTexture( MONEYICON_NAME )

    # 제니 슬롯 Destination 이미지
    m_srfZennySlotDestination.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "BasicBag.srf", "srfMoneyBtnWayFocus" ) )
    m_srfZennySlotDestination.SetPositionfromParent(31, 32)

    # sig
    m_slotPostPaint = m_pZennyButton.SigPaint().Connect( self, CGuildWarehouseAddonGui.OnPostPaint )

    LinkMsg(g_EventIconMoveClick)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CGuildWarehouseAddonGui::Destroy")

    Logic_DeleteTexture(m_pMoneyIconTexture)
    m_pMoneyIconTexture = None

    UnLinkMsg(g_EventIconMoveClick)

    CGuildWarehouseGui.Destroy()

    NTL_RETURNVOID()
def SetZenny(self, uiZenny) -> "VOID":
    m_pZenny.SetText(Logic_FormatZeni(uiZenny))

def ClickedZennyButton(self, pComponent) -> "VOID":
    if GetDialogManager().GetMode() != DIALOGMODE_UNKNOWN:
        return

    if GetIconMoveManager().IsActive():
        pGuildWarehouse = GetNtlSLGlobal().GetSobAvatar().GetGuildWarehouse()

        # 제니 보관
        GetIconMoveManager().IconMovePutDown(PLACE_SUB_GUILD_WAREHOUSE_ZENNY, pGuildWarehouse.GetNPCHandle(), INVALID_INDEX)
    else:
        pGuildWarehouse = GetNtlSLGlobal().GetSobAvatar().GetGuildWarehouse()

        if pGuildWarehouse.GetZenny() > 0:
            # 창고에 제니가 있다면...인출
            rect = m_pZennyButton.GetScreenRect()
            CDboEventGenerator.CalcPopupShow(True, INVALID_SERIAL_ID, PLACE_SUB_GUILD_WAREHOUSE_ZENNY, rect.right, rect.bottom, pGuildWarehouse.GetZenny())

    SelectEffect(False)

def OnPostPaint(self) -> "VOID":
    if m_bZennySlotDestination:
        rtScreen = m_pThis.GetScreenRect()
        m_srfZennySlotDestination.SetPositionbyParent(rtScreen.left, rtScreen.top)
        m_srfZennySlotDestination.Render()

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CGuildWarehouseAddonGui::HandleEvents")

    CGuildWarehouseGui.HandleEvents(msg)

    if msg.Id == g_EventCalcPopupResult:
        pEvent = SDboEventCalcPopupResult( msg.pData )
        if pEvent.nSrcPlace == PLACE_SUB_GUILD_WAREHOUSE_ZENNY:
            # 창고(은행)에서 돈을 뺀다
            GetIconMoveManager().IconMovePickUp(INVALID_SERIAL_ID, PLACE_SUB_GUILD_WAREHOUSE_ZENNY, INVALID_INDEX, pEvent.uiValue, m_pMoneyIconTexture)
    elif msg.Id == g_EventIconMoveClick:
        bPickUp = msg.pData

        if bPickUp:
            if GetIconMoveManager().GetSrcPlace() == PLACE_SUB_BAG_ZENNY:
                m_bZennySlotDestination = True
        else:
            m_bZennySlotDestination = False

    NTL_RETURNVOID()


#////////////////////////////////////////////////////////////////////////
#	CGuildWarehouseBar
#////////////////////////////////////////////////////////////////////////

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    for i in range(0, NTL_MAX_GUILD_BANK_COUNT):
        m_pWareHouseGui[i] = None


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CGuildWarehouseBar::Create" )

    if not CNtlPLGui.Create("", "gui\\GuildWarehouseBar.srf", "gui\\GuildWarehouseBar.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    # 1번 창고 버튼
    m_pWarehouseBtn[0] = (gui.CButton*)GetComponent("btnAddon")
    m_pWarehouseBtn[0].SetToolTip(GetDisplayStringManager().GetString("DST_WAREHOUSE_NAME_1"))
    m_slotWarehouseBtn[0] = m_pWarehouseBtn[0].SigClicked().Connect(self, CGuildWarehouseBar.Clicked_1_Button)

    # 2번 창고 버튼
    m_pWarehouseBtn[1] = (gui.CButton*)GetComponent("btn1")
    m_pWarehouseBtn[1].SetToolTip(GetDisplayStringManager().GetString("DST_WAREHOUSE_NAME_2"))
    m_slotWarehouseBtn[1] = m_pWarehouseBtn[1].SigClicked().Connect(self, CGuildWarehouseBar.Clicked_2_Button)

    # 3번 창고 버튼
    m_pWarehouseBtn[2] = (gui.CButton*)GetComponent("btn2")
    m_pWarehouseBtn[2].SetToolTip(GetDisplayStringManager().GetString("DST_WAREHOUSE_NAME_3"))
    m_slotWarehouseBtn[2] = m_pWarehouseBtn[2].SigClicked().Connect(self, CGuildWarehouseBar.Clicked_3_Button)

    # 모든 창고 버튼
    m_p_All_Button = (gui.CButton*)GetComponent("btnAll")
    m_p_All_Button.SetToolTip(GetDisplayStringManager().GetString("DST_WAREHOUSE_ALL"))
    m_slot_All_Button = m_p_All_Button.SigClicked().Connect(self, CGuildWarehouseBar.ClickedAllButton)

    # 창닫기 버튼
    m_pExitButton= (gui.CButton*)GetComponent("btnExit")
    m_slotCloseButton = m_pExitButton.SigClicked().Connect(self, CGuildWarehouseBar.ClickedCloseButton)

    for i in range(0, NTL_MAX_GUILD_BANK_COUNT):
        if i == dGUILDWAREHOUSE_ADDON_INDEX:
            m_pWareHouseGui[i] = NTL_NEW CGuildWarehouseAddonGui("GuildWarehouseAddGui")
        else:
            m_pWareHouseGui[i] = NTL_NEW CGuildWarehouseGui("GuildWarehouseGui")

        m_pWareHouseGui[i].RegisterWarehouseIndex(i)

        if not m_pWareHouseGui[i].Create():
            NTL_RETURN(False)

        CNtlPLGuiManager.GetInstance().AddGui(m_pWareHouseGui[i])
        GetDialogManager().RegistDialog(DIALOG_GUILD_WAREHOUSE_1 + i, m_pWareHouseGui[i], CGuildWarehouseGui.SwitchDialog)

        Link( m_pWareHouseGui[i].GetDialog() )

    # 위치 지정
    rtScreen = m_pThis.GetScreenRect()
    iXPos = rtScreen.left
    iYPos = rtScreen.bottom + NTL_LINKED_DIALOG_GAP

    m_pWareHouseGui[0].SetPosition(iXPos, iYPos)

    iYPos = m_pWareHouseGui[0].GetPosition().bottom + NTL_LINKED_DIALOG_GAP + 3
    m_pWareHouseGui[1].SetPosition(iXPos, iYPos)

    iXPos = m_pWareHouseGui[0].GetPosition().right + NTL_LINKED_DIALOG_GAP
    iYPos = rtScreen.top
    m_pWareHouseGui[2].SetPosition(iXPos, iYPos)


    # sig
    m_slotMove = m_pThis.SigMove().Connect( self, CGuildWarehouseBar.OnMove )
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect( self, CGuildWarehouseBar.OnCaptureMouseDown )

    LinkMsg(g_EventGuildWarehouseNotify)
    LinkMsg(g_EventCharObjDelete)
    LinkMsg(g_EventDialog)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CGuildWarehouseBar::Destroy")

    UnLinkAll()

    for i in range(0, NTL_MAX_GUILD_BANK_COUNT):
        if m_pWareHouseGui[i]:
            GetDialogManager().UnRegistDialog(DIALOG_GUILD_WAREHOUSE_1 + i)
            CNtlPLGuiManager.GetInstance().RemoveGui(m_pWareHouseGui[i])

            m_pWareHouseGui[i].Destroy()
            NTL_DELETE(m_pWareHouseGui[i])

    UnLinkMsg(g_EventGuildWarehouseNotify)
    UnLinkMsg(g_EventCharObjDelete)
    UnLinkMsg(g_EventDialog)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def CreateInstance(self) -> "VOID":
    if m_pInstance:
        return

    m_pInstance = NTL_NEW CGuildWarehouseBar("GuildWarehouseBarGui")
    if not m_pInstance.Create():
        m_pInstance.Destroy()
        return

    CNtlPLGuiManager.GetInstance().AddGui(m_pInstance)
    GetDialogManager().RegistDialog( DIALOG_GUILD_WAREHOUSEBAR, m_pInstance, CGuildWarehouseBar.SwitchDialog )

def DestroyInstance(self) -> "VOID":
    if not m_pInstance:
        return

    GetDialogManager().UnRegistDialog(DIALOG_GUILD_WAREHOUSEBAR)
    GetNtlGuiManager().RemoveGui(m_pInstance)
    m_pInstance.Destroy()
    NTL_DELETE(m_pInstance)

    Logic_CancelNpcFacing()

    if GetIconMoveManager().GetSrcPlace() == PLACE_GUILD_WAREHOUSE or GetIconMoveManager().GetSrcPlace() == PLACE_SUB_GUILD_WAREHOUSE_ZENNY:
        GetIconMoveManager().IconMoveEnd()

    if GetPopupManager().IsVisiblePopupGui( PLACE_GUILD_WAREHOUSE ):
        GetPopupManager().AllPopupClose()

def Clicked_1_Button(self, pComponent) -> "VOID":
    GetDialogManager().SwitchDialog(DIALOG_GUILD_WAREHOUSE_1)

def Clicked_2_Button(self, pComponent) -> "VOID":
    GetDialogManager().SwitchDialog(DIALOG_GUILD_WAREHOUSE_2)

def Clicked_3_Button(self, pComponent) -> "VOID":
    GetDialogManager().SwitchDialog(DIALOG_GUILD_WAREHOUSE_3)

def ClickedAllButton(self, pComponent) -> "VOID":
    # 창고가 하나라도 열려있다면 전부 닫는다

    bAlreadyOpen = False
    for i in range(0, NTL_MAX_GUILD_BANK_COUNT):
        if m_pWareHouseGui[i].IsShow():
            bAlreadyOpen = True
            break

    for i in range(0, NTL_MAX_GUILD_BANK_COUNT):
        if bAlreadyOpen:
            if i == 0:
                GetDialogManager().CloseDialog(DIALOG_GUILD_WAREHOUSE_1 + i)
            else:
                GetDialogManager().CloseDialog(DIALOG_GUILD_WAREHOUSE_1 + i, False)
        else:
            if i == 0:
                GetDialogManager().OpenDialog(DIALOG_GUILD_WAREHOUSE_1 + i)
            else:
                GetDialogManager().OpenDialog(DIALOG_GUILD_WAREHOUSE_1 + i, INVALID_SERIAL_ID, False)

def OnMove(self, iOldX, iOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()
    MoveLinkedPLGui(rtScreen.left - iOldX, rtScreen.top - iOldY)

def ClickedCloseButton(self, pComponent) -> "VOID":
    GetDboGlobal().GetGamePacketGenerator().SendGuildWarehouseEnd()

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE(DIALOG_GUILD_WAREHOUSEBAR, key.m_fX, key.m_fY)

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        for i in range(0, NTL_MAX_GUILD_BANK_COUNT):
            GetDialogManager().OpenDialog(DIALOG_GUILD_WAREHOUSE_1 + i, INVALID_SERIAL_ID, False)

        Show(True)
    else:
        if GetIconMoveManager().GetSrcPlace() == PLACE_GUILD_WAREHOUSE or GetIconMoveManager().GetSrcPlace() == PLACE_SUB_GUILD_WAREHOUSE_ZENNY:
            GetIconMoveManager().IconMoveEnd()

        for i in range(0, NTL_MAX_GUILD_BANK_COUNT):
            GetDialogManager().CloseDialog(DIALOG_GUILD_WAREHOUSE_1 + i, False)

        CNtlSLEventGenerator.GuildWarehousePostEvent(GUILD_WAREHOUSE_EVENT_END)

        # 서버에 길드 창고 이용이 끝났음을 알린다
        GetDboGlobal().GetGamePacketGenerator().SendGuildWarehouseEnd()

        Show(False)

    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CGuildWarehouseBar::HandleEvents")

    if msg.Id == g_EventGuildWarehouseNotify:
        pEvent = SNtlGuildWarehouseNotify( msg.pData )

        if pEvent.byMessage == GUILD_WAREHOUSE_EVENT_SET_ITEM:
            byIndex = pEvent.uiParam
            byPos = pEvent.uiParam2
            pGuildWarehouse = GetNtlSLGlobal().GetSobAvatar().GetGuildWarehouse()
            pSlotData = pGuildWarehouse.GetItem(byIndex, byPos)
            NTL_ASSERT(pSlotData, "CGuildWarehouseBar::HandleEvents, Not exist guild warehouhse slot data of index : " << byIndex << " of slot " << byPos)

            m_pWareHouseGui[byIndex].SetItem(pSlotData, byPos)
        elif pEvent.byMessage == GUILD_WAREHOUSE_EVENT_SET_ZENNY:
            (m_pWareHouseGui[dGUILDWAREHOUSE_ADDON_INDEX]).SetZenny(pEvent.uiParam)
    elif msg.Id == g_EventCharObjDelete:
        # 갑자기 캐릭터가 사라졋다
        pDeleteSerial = SERIAL_HANDLE( msg.pData )
        hNPC = GetNtlSLGlobal().GetSobAvatar().GetGuildWarehouse().GetNPCHandle()

        if hNPC == *pDeleteSerial:
            CNtlSLEventGenerator.GuildWarehousePostEvent(GUILD_WAREHOUSE_EVENT_END)

            # 서버에 길드 창고 이용이 끝났음을 알린다
            GetDboGlobal().GetGamePacketGenerator().SendGuildWarehouseEnd()
    elif msg.Id == g_EventDialog:
        pEvent = msg.pData

        if pEvent.iDestDialog == DIALOG_GUILD_WAREHOUSEBAR:
            if pEvent.iType == DIALOGEVENT_NPC_BYEBYE:
                hNPC = GetNtlSLGlobal().GetSobAvatar().GetGuildWarehouse().GetNPCHandle()
                NTL_ASSERT(hNPC != INVALID_SERIAL_ID, "CGuildWarehouseBar::HandleEvents, Invalid handle of guild warehouse NPC : " << hNPC)

                CNtlSLEventGenerator.GuildWarehousePostEvent(GUILD_WAREHOUSE_EVENT_END)

                # 서버에 길드 창고 이용이 끝났음을 알린다
                GetDboGlobal().GetGamePacketGenerator().SendGuildWarehouseEnd()
            elif pEvent.iType == DIALOGEVENT_OPEN_FAIL_NPC_DIALOG:
                if GetDialogManager().IsOpenDialog(DIALOG_MULTIDIALOG) == False:
                    Logic_CancelNpcFacing()

    NTL_RETURNVOID()

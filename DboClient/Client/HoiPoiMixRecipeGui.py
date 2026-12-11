# -*- coding: utf-8 -*-
"""
DboClient/Client/HoiPoiMixRecipeGui.py

Python module, lovingly hand-ported from `DboClient/Client/HoiPoiMixRecipeGui.cpp` (744 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from HoiPoiMixRecipeGui import *  # noqa: F403 (it is fine)

# Debug
from NtlDebug import *  # noqa: F403 (it is fine)

# Shared
from TableContainer import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)
from ItemMixMachineTable import *  # noqa: F403 (it is fine)
from DynamicObjectTable import *  # noqa: F403 (it is fine)

# Simulation
from NTLSLApi import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLHoipoiMix import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from ntlSobTriggerObjectAttr import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)

# Presentation
from ItemRecipeTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# Client
from DialogManager import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DialogPriority import *  # noqa: F403 (it is fine)

from HoiPoiMixCraftGui import *  # noqa: F403 (it is fine)


dRECIPE_DLG_ITEM_OFFSET_TOP = 10 // 레시피 목록의 가장 윗쪽 오프셋
dRECIPE_DLG_ITEM_HEIGHT = 72 // 레시피 목록의 높이
dRECIPE_DLG_ITEM_HEIGHT_MARGIN = 10 // 레시피 목록의 마진
dRECIPE_DLG_ITEM_VIEW_NUM = 5 // 한 화면에 보이는 레시피 갯수

#////////////////////////////////////////////////////////////////////////
# CRecipeDlgItem
#////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_pThis = None

    m_nIndex = -1
    m_idxTbl = INVALID_TBLIDX

    m_pStbRecipeName = None
    m_pStbRequiredLevel = None
    m_pStbZenny = None
    m_pHoipoiMix = None
    m_bSelect = False

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, nIndex, pParentGui, idxRecipeTbl, byDiscountRate) -> "RwBool":
    m_pHoipoiMix = pParentGui
    m_nIndex = nIndex
    m_idxTbl = idxRecipeTbl

    rect: "CRectangle" = None
    rect.SetRectWH(16, (nIndex * (dRECIPE_DLG_ITEM_HEIGHT + dRECIPE_DLG_ITEM_HEIGHT_MARGIN)) + dRECIPE_DLG_ITEM_OFFSET_TOP, 278, 67)
    m_pThis = NTL_NEW gui.CDialog(rect, pParentGui.GetComponent("dlgRecipeList"), GetNtlGuiManager().GetSurfaceManager())
    m_pThis.AddSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("HoipoiMix.srf", "srfRecipeSlot"))
    m_slotPaint = m_pThis.SigPaint().Connect(self, CRecipeDlgItem.OnPaint)
    m_slotMove = m_pThis.SigMove().Connect(self, CRecipeDlgItem.OnMove)
    m_slotEnterItem = m_pThis.SigMouseEnter().Connect(self, CRecipeDlgItem.OnEnterItem)
    m_slotLeaveItem = m_pThis.SigMouseLeave().Connect(self, CRecipeDlgItem.OnLeaveItem)
    m_slotMouseDown = m_pThis.SigMouseDown().Connect(self, CRecipeDlgItem.OnMouseDown)
    m_slotMouseUp = m_pThis.SigMouseUp().Connect(self, CRecipeDlgItem.OnMouseUp)
    m_slotMouseMove = m_pThis.SigMouseMove().Connect(self, CRecipeDlgItem.OnMouseMove)

    m_pThis.SetClippingMode(True)

    m_pItemRecipeTblDat = API_GetTableContainer().GetItemRecipeTable().FindData(idxRecipeTbl)
    if m_pItemRecipeTblDat == None:
        DBO_FAIL("CRecipeDlgItem::Create - Out of item recipe table index")
        return False

    m_Slot.Create(m_pThis, DIALOG_HOIPOIMIX_RECIPE, REGULAR_SLOT_ITEM_TABLE, SDS_NONE)
    m_Slot.SetPosition_fromParent(9, 17)
    m_Slot.SetIcon(m_pItemRecipeTblDat.asCreateItemTblidx[0].itemTblidx)
    m_Slot.SetClippingMode(True)

    # Recipe Name
    rect.SetRectWH(57, 4, 250, 20)
    m_pStbRecipeName = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager())
    m_pStbRecipeName.CreateFontStd(DEFAULT_FONT, 95, DEFAULT_FONT_ATTR)

    pTextTblDat = API_GetTableContainer().GetTextAllTable().GetItemTbl().FindData(m_pItemRecipeTblDat.dwName)
    if pTextTblDat:
        m_pStbRecipeName.SetText(pTextTblDat.wstrText.c_str())
    else:
        awcErrBuffer = [None] * 32  # was WCHAR[32]
        swprintf_s(awcErrBuffer, 32, L"(ITEM_T_TBL)%d", m_pItemRecipeTblDat.dwName)
        m_pStbRecipeName.SetText(awcErrBuffer)
    m_pStbRecipeName.SetClippingMode(True)
    m_pStbRecipeName.Enable(False)

    # Required Level
    rect.SetRectWH(58, 25, 200, 20)
    m_pStbRequiredLevel = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager())
    m_pStbRequiredLevel.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pStbRequiredLevel.SetTextColor(RGB(148, 221, 255))
    m_pStbRequiredLevel.Enable(False)

    awcBuffer = [None] * 256  # was WCHAR[256]
    swprintf_s(awcBuffer, 256, GetDisplayStringManager().GetString("DST_HOIPOIMIX_REQUIRED_LEVEL"), m_pItemRecipeTblDat.byNeedMixLevel)
    m_pStbRequiredLevel.SetText(awcBuffer)
    m_pStbRequiredLevel.SetClippingMode(True)
    m_pStbRequiredLevel.Enable(False)

    # Zenny Price
    rect.SetRectWH(58, 48, 200, 12)
    m_pStbZenny = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager())
    m_pStbZenny.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pStbZenny.SetTextColor(INFOCOLOR_7)
    m_pStbZenny.SetClippingMode(True)
    swprintf_s(awcBuffer, 256, GetDisplayStringManager().GetString("DST_HOIPOIMIX_REQUIRED_ZENNY"), m_pItemRecipeTblDat.dwNeedMixZenny)
    m_pStbZenny.SetText(awcBuffer)
    m_pStbZenny.Enable(False)

    OnMove(0, 0)

    return True

def Destroy(self) -> "VOID":
    NTL_DELETE(m_pStbZenny)
    NTL_DELETE(m_pStbRequiredLevel)
    NTL_DELETE(m_pStbRecipeName)

    m_Slot.Destroy()

    NTL_DELETE(m_pThis)


def GetRecipeType(self) -> "RwUInt8":
    return m_pItemRecipeTblDat.byRecipeType

def GetRecipeTableIndex(self) -> "TBLIDX":
    return m_idxTbl

def OnPaint(self) -> "VOID":
    if m_pThis.IsVisible():
        m_Slot.Paint()

def OnMove(self, nOldX, nOldY) -> "VOID":
    rect = m_pThis.GetScreenRect()
    m_Slot.SetParentPosition(rect.left, rect.top)

    rtClipping = m_pThis.GetClippingRect()
    m_Slot.SetClippingRect(rtClipping)

def RecipeItemDisposition(self, uiIndex) -> "VOID":
    m_nIndex = uiIndex

    rect: "CRectangle" = None
    sur = GetNtlGuiManager().GetSurfaceManager().GetSurface("HoipoiMix.srf", "srfRecipeSlot")
    rect.SetRectWH(16, (uiIndex * (sur.m_Original.rtRect.GetHeight() + 5 + dRECIPE_DLG_ITEM_HEIGHT_MARGIN)) + dRECIPE_DLG_ITEM_OFFSET_TOP, sur.m_Original.rtRect.GetWidth(), sur.m_Original.rtRect.GetHeight())

    m_pThis.SetPosition(rect)
    m_pThis.SetClippingMode(True)

    rect = m_pThis.GetScreenRect()
    m_Slot.SetParentPosition(rect.left, rect.top)

    rtClipping = m_pThis.GetClippingRect()
    m_Slot.SetClippingMode(True)
    m_Slot.SetClippingRect(rtClipping)


    m_surIcon.SetClippingMode(True)
    m_pStbRecipeName.SetClippingMode(True)
    m_pStbRequiredLevel.SetClippingMode(True)
    m_pStbZenny.SetClippingMode(True)

def Show(self, bShow) -> "VOID":
    m_pThis.Show(B2b(bShow))

def SelectItem(self, bSelect) -> "VOID":
    m_bSelect = bSelect

    if m_bSelect:
        m_pThis.GetSurface().clear()
        m_pThis.AddSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("HoipoiMix.srf", "srfRecipeSlotFocus"))
    else:
        m_pThis.GetSurface().clear()
        m_pThis.AddSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("HoipoiMix.srf", "srfRecipeSlot"))

def OnEnterItem(self, pComponent) -> "VOID":
    if not m_bSelect:
        m_pThis.GetSurface().clear()
        m_pThis.AddSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("HoipoiMix.srf", "srfRecipeSlotFocus"))

def OnLeaveItem(self, pComponent) -> "VOID":
    if not m_bSelect:
        m_pThis.GetSurface().clear()
        m_pThis.AddSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("HoipoiMix.srf", "srfRecipeSlot"))

    m_bMouseDown = False

    if GetInfoWndManager().GetRequestGui() == DIALOG_HOIPOIMIX_RECIPE:
        GetInfoWndManager().ShowInfoWindow(False)

def OnMouseDown(self, key) -> "VOID":
    if key.m_nID != UD_LEFT_BUTTON:
        return

    m_bMouseDown = True

def OnMouseUp(self, key) -> "VOID":
    if key.m_nID != UD_LEFT_BUTTON:
        return

    if m_bMouseDown:
        m_bMouseDown = False

        # Select
        m_pHoipoiMix.SelectRecipe(self)

def OnMouseMove(self, nKeys, nX, nY) -> "VOID":
    rect = m_pThis.GetScreenRect()
    if m_Slot.PtInRect(nX, nY):
        pTblDat = API_GetTableContainer().GetItemRecipeTable().FindData(GetRecipeTableIndex())
        if pTblDat:
            GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_RECIPE, rect.left + m_Slot.GetX_fromParent(), rect.top + m_Slot.GetY_fromParent(), pTblDat, DIALOG_HOIPOIMIX_RECIPE)
        else:
            awcBuffer = [None] * 128  # was WCHAR[128]
            swprintf_s(awcBuffer, 128, L"Invalid recipe table idx %d", GetRecipeTableIndex())
            GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_JUST_WTEXT, rect.left + m_Slot.GetX_fromParent(), rect.top + m_Slot.GetY_fromParent(), awcBuffer, DIALOG_HOIPOIMIX_RECIPE)
    else:
        if GetInfoWndManager().GetRequestGui() == DIALOG_HOIPOIMIX_RECIPE:
            GetInfoWndManager().ShowInfoWindow(False)



#////////////////////////////////////////////////////////////////////////
# CHoiPoiMixRecipeGui
#////////////////////////////////////////////////////////////////////////

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    m_pThis = None
    m_pScbBar = None
    m_byDiscountRate = 0
    m_pSelectDlgItem = None
    m_vecAvatarRecipe.clear()

    m_hObject = INVALID_HOBJECT

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION("CHoiPoiMixRecipeGui::Create")

    if not CNtlPLGui.Create("", "gui\\HoipoiMix.srf", "gui\\HoipoiMixRecipe.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_DEFAULT)

    m_pstbTitle = (gui.CStaticBox*)GetComponent("stbTitle")
    m_pstbTitle.SetText(GetDisplayStringManager().GetString("DST_HOIPOIMIX_GUI_TITLE"))

    m_pbtnClose = (gui.CButton*)GetComponent("btnClose")
    m_slotClickedClose = m_pbtnClose.SigClicked().Connect(self, CHoiPoiMixRecipeGui.OnClickedClose)

    m_ptabHoipoiMix = (gui.CTabButton*)GetComponent("tabHoipoiMix")
    m_slotSelectTab = m_ptabHoipoiMix.SigSelectChanged().Connect(self, CHoiPoiMixRecipeGui.OnSelectTab)

    m_ptabHoipoiMix.AddTab(str(GetDisplayStringManager().GetString("DST_HOIPOIMIX_RECIPE_TAB")), False)
    m_ptabHoipoiMix.SelectTab(RECIPE_TAB)

    m_pdlgRecipe = (gui.CDialog*)GetComponent("dlgRecipe")
    m_pdlgRecipeClip = (gui.CDialog*)GetComponent("dlgRecipeClip")
    m_pdlgRecipeList = (gui.CDialog*)GetComponent("dlgRecipeList")
    m_pScbBar = (gui.CScrollBar*)GetComponent("scbScroll")

    m_pdlgEmptyRecipe = (gui.CDialog*)GetComponent("dlgEmptyRecipe")
    m_pstbEmptyRecipe = (gui.CStaticBox*)GetComponent("stbEmptyRecipe")
    m_pstbEmptyRecipe.SetText(GetDisplayStringManager().GetString("DST_HOIPOIMIX_EMPTY_BY_FILTER"))

    m_pBtnFilter[FILTER_NORMAL] = (gui.CButton*)GetComponent("btnFilter1")
    m_pBtnFilter[FILTER_NORMAL].SetText(GetDisplayStringManager().GetString("DST_HOIPOIMIX_RECIPE_FILTER_NORMAL"))
    m_pBtnFilter[FILTER_WEAPON] = (gui.CButton*)GetComponent("btnFilter2")
    m_pBtnFilter[FILTER_WEAPON].SetText(GetDisplayStringManager().GetString("DST_HOIPOIMIX_RECIPE_FILTER__EVENT"))
    m_pBtnFilter[FILTER_ARMOR] = (gui.CButton*)GetComponent("btnFilter3")
    m_pBtnFilter[FILTER_ARMOR].SetText(GetDisplayStringManager().GetString("DST_HOIPOIMIX_RECIPE_FILTER_NORMAL"))
    m_pBtnFilter[FILTER_ACCESSORY] = (gui.CButton*)GetComponent("btnFilter4")
    m_pBtnFilter[FILTER_ACCESSORY].SetText(GetDisplayStringManager().GetString("DST_HOIPOIMIX_RECIPE_FILTER_SPECIAL"))


    m_pBtnFilter[FILTER_NORMAL].SetDown()
    m_pBtnFilter[FILTER_NORMAL].ClickEnable(False)

    m_slotMove = m_pThis.SigMove().Connect(self, CHoiPoiMixRecipeGui.OnMove)

    m_slotScrollChanged = m_pScbBar.SigValueChanged().Connect(self, CHoiPoiMixRecipeGui.OnScrollChanged)
    m_slotScrollSliderMoved = m_pScbBar.SigSliderMoved().Connect(self, CHoiPoiMixRecipeGui.OnScrollChanged)
    m_slotToggledFilter1 = m_pBtnFilter[FILTER_NORMAL].SigToggled().Connect(self, CHoiPoiMixRecipeGui.OnToggledFilter)
    m_slotToggledFilter2 = m_pBtnFilter[FILTER_WEAPON].SigToggled().Connect(self, CHoiPoiMixRecipeGui.OnToggledFilter)
    m_slotToggledFilter3 = m_pBtnFilter[FILTER_ARMOR].SigToggled().Connect(self, CHoiPoiMixRecipeGui.OnToggledFilter)
    m_slotToggledFilter4 = m_pBtnFilter[FILTER_ACCESSORY].SigToggled().Connect(self, CHoiPoiMixRecipeGui.OnToggledFilter)

    m_slotAbsoluteMouseWheel = GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Connect(self, CHoiPoiMixRecipeGui.OnAbsoluteMouseWheel)

    # create recipe list
    CreateAvatarRecipeList()

    LinkMsg(g_EventNPCDialogOpen)
    LinkMsg(g_EventHoipoiMixRecipeRegNfy)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CHoiPoiMixRecipeGui::Destroy")

    UnLinkMsg(g_EventNPCDialogOpen)
    UnLinkMsg(g_EventHoipoiMixRecipeRegNfy)

    DestroyAvatarRecipeList()

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventNPCDialogOpen:
        pData = SDboNpcDialogOpen(msg.pData)

        if pData.eDialog != DIALOG_HOIPOIMIX_RECIPE:
            return

        if pData.hSerialId == INVALID_SERIAL_ID:
            DBO_FAIL("invalid serial id")
            return

        m_hObject = pData.hSerialId

        pSob = GetNtlSobManager().GetSobObject(pData.hSerialId)
        if pSob.GetClassID() == SLCLASS_TRIGGER_OBJECT:
            pSobAttr = pSob.GetSobAttr()
            pObjTableData = pSobAttr.GetTriggerObjectTbl()
            if pObjTableData.dwFunction & eDBO_TRIGGER_OBJECT_FUNC_HOIPOIMIX:
                # set crafting position
                rect = GetPosition()
                pPLGui = GetDialogManager().GetDialog(DIALOG_HOIPOIMIX_CRAFT)
                pPLGui.SetPosition(rect.right + NTL_LINKED_DIALOG_GAP, rect.top)

                GetDialogManager().OpenDialog(DIALOG_HOIPOIMIX_RECIPE, GetNtlSLGlobal().GetSobAvatar().GetSerialID())

                # select first receipe
                pRecipe = (m_vecAvatarRecipe.size() == 0) ? None : m_vecAvatarRecipe.front()
                SelectRecipe(pRecipe)
    elif msg.Id == g_EventHoipoiMixRecipeRegNfy:
        pNotify = SNtlEventHoipoiMixRecipeRegNfy(msg.pData)

        pItem = NTL_NEW CRecipeDlgItem()
        pItem.Create(0, self, pNotify.idxRecipeTbl, m_byDiscountRate)
        m_vecAvatarRecipe.push_back(pItem)

        if m_pThis.IsVisible():
            CreateRecipeFilterList()
            RecipeDispoisition()

def SwitchDialog(self, bOpen) -> "int":
    Show(bOpen)

    if bOpen:
        CreateRecipeFilterList()
        RecipeDispoisition()

        GetDialogManager().OpenDialog(DIALOG_HOIPOIMIX_CRAFT)
    else:
        m_hObject = INVALID_HOBJECT

        GetDialogManager().CloseDialog(DIALOG_HOIPOIMIX_CRAFT)

        Logic_CancelNpcFacing()

        m_hObject = INVALID_SERIAL_ID


        if GetInfoWndManager().GetRequestGui() == DIALOG_HOIPOIMIX_RECIPE:
            GetInfoWndManager().ShowInfoWindow(False)

    NTL_RETURN(True)

def SelectRecipe(self, pSelectItem) -> None:
    SelectRecipeItem(pSelectItem)

    if not pSelectItem:
        return

    pCraftingGui = GetDialogManager().GetDialog(DIALOG_HOIPOIMIX_CRAFT)
    if pCraftingGui:
        pCraftingGui.SetRecipe(pSelectItem.GetRecipeTableIndex())

def SelectTab(self, eTabIndex) -> None:
    m_eCurTab = eTabIndex

def OnMove(self, iOldX, iOldY) -> None:
    rtScreen = m_pThis.GetScreenRect()

    if iOldX != 0 and iOldY != 0:
        MoveLinkedPLGui(rtScreen.left - iOldX, rtScreen.top - iOldY)

def OnClickedClose(self, pComponent) -> None:
    GetDialogManager().CloseDialog(DIALOG_HOIPOIMIX_RECIPE)

def OnSelectTab(self, nSelectIdx, nPreviousIndex) -> None:
    SelectTab(nSelectIdx)

def OnAbsoluteMouseWheel(self, nFlag, sDelta, pos) -> "VOID":
    nOffset = (m_pScbBar.GetMaxValue() * 0.1) * sDelta
    CAPTURE_MOUSEWHEELMOVE_SCROLLBAR(IsShow(), m_pThis, m_pThis, m_pScbBar, nOffset, pos)

def OnScrollChanged(self, nNewOffset) -> "VOID":
    rtPos = m_pdlgRecipeList.GetPosition()
    m_pdlgRecipeList.SetPosition(rtPos.left, -nNewOffset)

def CreateAvatarRecipeList(self) -> "RwBool":
    DestroyAvatarRecipeList()

    # If you have an Avatar, make a list in Avatar, and if an Avatar is not created before, get information from NtlSLGlobal and make a list.
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()

    wCount = 0
    if pSobAvatar:
        pHoipoiMix = pSobAvatar.GetHoipoiMix()
        wCount = pHoipoiMix.GetRecipeCount()

        pMapRecipeData = pHoipoiMix.GetRecipeData()

        nIndex = 0
        for each(std.pair< RwUInt32, sRECIPE_DATA* > pairData in (*pMapRecipeData))
            pRecipeItem = NTL_NEW CRecipeDlgItem()
            pRecipeItem.Create(nIndex, self, pairData.second.recipeTblidx, m_byDiscountRate)

            m_vecAvatarRecipe.push_back(pRecipeItem)
    else:
        pRecipeInfo = GetNtlSLGlobal().GetAvatarRecipeInfo()

        wCount = pRecipeInfo.wCount

        for i in range(0, pRecipeInfo.wCount):
            pRecipeItem = NTL_NEW CRecipeDlgItem()
            pRecipeItem.Create(i, self, pRecipeInfo.asRecipeData[i].recipeTblidx, m_byDiscountRate)

            m_vecAvatarRecipe.push_back(pRecipeItem)

    return True

def DestroyAvatarRecipeList(self) -> "VOID":
    for each(CRecipeDlgItem* pItem in m_vecAvatarRecipe)
        if m_pSelectDlgItem == pItem:
            m_pSelectDlgItem = None

        pItem.Destroy()
        NTL_DELETE(pItem)

    m_vecAvatarRecipe.clear()

def OnToggledFilter(self, pComponent, bToggled) -> "VOID":
    if bToggled:
        for i in range(0, NUM_FILTER):
            if m_pBtnFilter[i] == pComponent:
                m_pBtnFilter[i].ClickEnable(False)
            else:
                m_pBtnFilter[i].ClickEnable(True)
                m_pBtnFilter[i].SetDown(False)

    CreateRecipeFilterList()
    RecipeDispoisition()

def CreateRecipeFilterList(self) -> "VOID":
    m_vecShowListRecipe.clear()

    bSelectNormal = m_pBtnFilter[FILTER_NORMAL].IsDown()
    bSelectWeapon = m_pBtnFilter[FILTER_WEAPON].IsDown()
    bSelectArmor = m_pBtnFilter[FILTER_ARMOR].IsDown()
    bSelectAccessory = m_pBtnFilter[FILTER_ACCESSORY].IsDown()


    for each(CRecipeDlgItem* pItem in m_vecAvatarRecipe)
        # normal
        if bSelectNormal:
            if pItem.GetRecipeType() == eRECIPE_TYPE_NORMAL:
                m_vecShowListRecipe.push_back(pItem)
        elif bSelectWeapon:  # weapon
            if pItem.GetRecipeType() == eRECIPE_TYPE_MAINWEAPON or pItem.GetRecipeType() == eRECIPE_TYPE_SUBWEAPON:
                m_vecShowListRecipe.push_back(pItem)
        elif bSelectArmor:  # armor
            if pItem.GetRecipeType() == eRECIPE_TYPE_CLOTH_ARMOR or pItem.GetRecipeType() == eRECIPE_TYPE_TECH_ARMOR:
                m_vecShowListRecipe.push_back(pItem)
        elif bSelectAccessory:
            if pItem.GetRecipeType() == eRECIPE_TYPE_ACCESSORY:
                m_vecShowListRecipe.push_back(pItem)

def RecipeDispoisition(self) -> "VOID":
    if not m_pThis.IsVisible():
        return

    for each(CRecipeDlgItem* pItem in m_vecAvatarRecipe)
        pItem.Show(False)

    nDlgHeight = (m_vecShowListRecipe.size() * (dRECIPE_DLG_ITEM_HEIGHT + dRECIPE_DLG_ITEM_HEIGHT_MARGIN)) + dRECIPE_DLG_ITEM_OFFSET_TOP
    m_pdlgRecipeList.SetHeight(nDlgHeight)

    m_pScbBar.SetRange(0, nDlgHeight - m_pdlgRecipeClip.GetHeight())
    m_pScbBar.SetValue(0)

    m_pdlgRecipeList.SetClippingMode(True)

    # ItemDisposition
    nIndex = 0
    for each(CRecipeDlgItem* pItem in m_vecShowListRecipe)
        pItem.RecipeItemDisposition(nIndex += 1)
        pItem.Show(True)

    if nIndex > 0:
        m_pdlgEmptyRecipe.Show(False)
    else:
        m_pdlgEmptyRecipe.Show(True)

def SelectRecipeItem(self, pSelectItem) -> "VOID":
    if m_pSelectDlgItem:
        if m_pSelectDlgItem == pSelectItem:
            return
        else:
            m_pSelectDlgItem.SelectItem(False)

            m_pSelectDlgItem = pSelectItem

            if m_pSelectDlgItem:
                m_pSelectDlgItem.SelectItem(True)
    else:
        m_pSelectDlgItem = pSelectItem

        if m_pSelectDlgItem:
            m_pSelectDlgItem.SelectItem(True)

def DeSelectRecipeItem(self) -> "VOID":
    m_pSelectDlgItem = None

def SelectFirstItem(self) -> "VOID":
    nCount = 0
    for each(CRecipeDlgItem* pItem in m_vecShowListRecipe)
        if nCount == 0:
            SelectRecipe(pItem)

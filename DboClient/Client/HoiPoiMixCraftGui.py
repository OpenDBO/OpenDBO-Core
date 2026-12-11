# -*- coding: utf-8 -*-
"""
DboClient/Client/HoiPoiMixCraftGui.py

Python module, lovingly hand-ported from `DboClient/Client/HoiPoiMixCraftGui.cpp` (1065 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from HoiPoiMixCraftGui import *  # noqa: F403 (it is fine)

# Debug
from NtlDebug import *  # noqa: F403 (it is fine)

# Gui
from GuiUtil import *  # noqa: F403 (it is fine)

# Shared
from ItemRecipeTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)

# Client
from DboEvent import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DialogPriority import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)



dHOIPOIMIX_CREATE_TIME = 2.0
dHOIPOIMIX_HIT_RATE = 0.02
dHOIPOIMIX_NOTIFY_TIME = 0.5 ///< COOL 같은 텍스트가 떠 있는 타임

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    m_pThis = None
    m_pStbSettingCategory = None
    m_pStbZenny = None
    m_pBtnMax = None
    m_pBtnCalc = None
    m_pStbPreViewCategory = None
    m_pBtnCreate = None
    m_pStbControlCategory = None
    m_pPgbConcent = None
    m_pStbConcentText = None
    m_pOpbLog = None
    m_idxEnableRecipe = INVALID_TBLIDX
    m_bCreating = False
    m_nLeftCreate = 0
    m_bStep = False
    m_fElapsedTime = 0.0
    m_uiOpbLogCount = 0
    m_pPnlNotify = None
    m_pPbBox = None

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION("CHoiPoiMixCraftGui::Create")

    if not CNtlPLGui.Create("", "gui\\HoipoiMix.srf", "gui\\HoipoiMixCraft.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_DEFAULT)

    m_ptabHoipoiMix = (gui.CTabButton*)GetComponent("tabHoipoiMix")

    m_pstbTitle = (gui.CStaticBox*)GetComponent("stbTitle")
    m_pdlgCreate = (gui.CDialog*)GetComponent("dlgCreate")
    m_pdlgCreate.Enable(True)
    m_pstbTitleCreate = (gui.CStaticBox*)GetComponent("stbTitleCreate")
    m_pStbSettingCategory = (gui.CStaticBox*)GetComponent("stbSettingCategory")
    m_pStbZenny = (gui.CStaticBox*)GetComponent("stbSetZenny")
    m_pBtnMax = (gui.CButton*)GetComponent("btnMax")
    m_pBtnCalc = (gui.CButton*)GetComponent("btnCalc")
    m_pStbPreViewCategory = (gui.CStaticBox*)GetComponent("stbPreviewCategory")
    m_pBtnCreate = (gui.CButton*)GetComponent("btnCreate")
    m_pBtnStop = (gui.CButton*)GetComponent("btnStop")
    m_pStbControlCategory = (gui.CStaticBox*)GetComponent("stbControlCategory")
    m_pPgbConcent = (gui.CProgressBar*)GetComponent("pgbConcent")
    m_pStbConcentText = (gui.CStaticBox*)GetComponent("stbConcentText")
    m_pOpbLog = (gui.COutputBox*)GetComponent("opbLog")
    m_pPnlNotify = (gui.CPanel*)GetComponent("pnlNotify")

    m_pFlaResult[HOIPOI_MIX_RESULT_FAIL] = (gui.CFlash*)GetComponent( "flaFail" )
    m_pFlaResult[HOIPOI_MIX_RESULT_SUCCESS] = (gui.CFlash*)GetComponent( "flaSuccess" )
    m_pFlaResult[HOIPOI_MIX_RESULT_GREAT_SUCCESS] = (gui.CFlash*)GetComponent( "flaSuccess2" )

    for i in range(0, HOIPOI_MIX_RESULT_COUNT):
        m_slotMovieEnd[i] = m_pFlaResult[i].SigMovieEnd().Connect( self, CHoiPoiMixCraftGui.OnMovieEnd )


    m_pstbTitle.SetText(GetDisplayStringManager().GetString("DST_HOIPOIMIX_GUI_TITLE"))
    m_pStbSettingCategory.SetText(GetDisplayStringManager().GetString("DST_HOIPOIMIX_MATERIAL_CATEGORY"))
    m_pBtnMax.SetToolTip(GetDisplayStringManager().GetString("DST_HOIPOIMIX_TOOLTIP_MAX"))
    m_pBtnCalc.SetToolTip(GetDisplayStringManager().GetString("DST_HOIPOIMIX_TOOLTIP_CALC"))
    m_pBtnCreate.SetToolTip(GetDisplayStringManager().GetString("DST_HOIPOIMIX_TOOLTIP_CREATE_NEW"))
    m_pStbPreViewCategory.SetText(GetDisplayStringManager().GetString("DST_HOIPOIMIX_PREVIEW_CATEGORY"))
    m_pStbControlCategory.SetText(GetDisplayStringManager().GetString("DST_HOIPOIMIX_CONCENT_CATEGORY_EX"))
    m_pBtnCreate.SetText(GetDisplayStringManager().GetString("DST_HOIPOIMIX_BUTTON_CREATE"))
    m_pBtnStop.SetText(GetDisplayStringManager().GetString("DST_HOIPOIMIX_BUTTON_STOP"))
    m_pBtnStop.SetToolTip(GetDisplayStringManager().GetString("DST_HOIPOIMIX_TOOLTIP_STOP"))

    m_slotClickedBtnCalc = m_pBtnCalc.SigClicked().Connect(self, CHoiPoiMixCraftGui.OnClickedBtnCalc)
    m_slotClickedBtnMax = m_pBtnMax.SigClicked().Connect(self, CHoiPoiMixCraftGui.OnClickedBtnMax)
    m_slotClickedBtnCreate = m_pBtnCreate.SigClicked().Connect(self, CHoiPoiMixCraftGui.OnClickedBtnCreate)
    m_slotClickedBtnStop = m_pBtnStop.SigClicked().Connect(self, CHoiPoiMixCraftGui.OnClickedBtnStop)

    # Connect OnPaint to the Signal in the Output Box to make the Slot last drawn.
    m_slotPaint = m_pOpbLog.SigPaint().Connect(self, CHoiPoiMixCraftGui.OnPaint)
    m_slotMove = m_pThis.SigMove().Connect(self, CHoiPoiMixCraftGui.OnMove)
    m_slotMouseMove = m_pdlgCreate.SigMouseMove().Connect(self, CHoiPoiMixCraftGui.OnMouseMove)
    m_slotMouseUp = m_pdlgCreate.SigMouseUp().Connect(self, CHoiPoiMixCraftGui.OnMouseUp)

    m_SlotRecipe.Create(m_pdlgCreate, DIALOG_HOIPOIMIX_RECIPE, REGULAR_SLOT_ITEM_TABLE, SDS_NONE)
    m_SlotRecipe.SetPosition_fromParent(21, 12)

    acBuffer = [None] * 32  # was CHAR[32]
    CRectangle rtParent, rtChild
    RwInt32 nPosX, nPosY
    rtParent = m_pdlgCreate.GetScreenRect()
    rect: "CRectangle" = None
    for i in range(0, DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM):
        sprintf_s(acBuffer, 32, "pnlStuffSlot%d", i)
        m_pPnlMaterialSlot[i] = (gui.CPanel*)GetComponent(acBuffer)
        m_SlotMaterial[i].Create(m_pdlgCreate, DIALOG_HOIPOIMIX_RECIPE, REGULAR_SLOT_ITEM_TABLE, SDS_DISABLE)
        rtChild = m_pPnlMaterialSlot[i].GetScreenRect()
        nPosX = rtChild.left - rtParent.left + 2
        nPosY = rtChild.top - rtParent.top + 2
        m_SlotMaterial[i].SetPosition_fromParent(nPosX, nPosY)
        m_pPnlMaterialSlot[i].Enable(False)

        rect.SetRectWH(nPosX, nPosY, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)
        m_apStbStackMaterial[i] = NTL_NEW gui.CStaticBox(rect, m_pdlgCreate, GetNtlGuiManager().GetSurfaceManager(), DBOGUI_STACKNUM_ALIGN)
        m_apStbStackMaterial[i].CreateFontStd(DBOGUI_STACKNUM_FONT, DBOGUI_STACKNUM_FONTHEIGHT, DBOGUI_STACKNUM_FONTATTR)
        m_apStbStackMaterial[i].SetEffectMode(TE_OUTLINE)
        m_apStbStackMaterial[i].Enable(False)

    for i in range(0, DBO_MAX_COUNT_RECIPE_CREATE_ITEM):
        sprintf_s(acBuffer, 32, "pnlPreviewSlot%d", i)
        m_pPnlPreViewSlot[i] = (gui.CPanel*)GetComponent(acBuffer)
        m_SlotPreview[i].Create(m_pdlgCreate, DIALOG_HOIPOIMIX_RECIPE, REGULAR_SLOT_ITEM_TABLE, SDS_NONE)
        rtChild = m_pPnlPreViewSlot[i].GetScreenRect()
        nPosX = rtChild.left - rtParent.left + 2
        nPosY = rtChild.top - rtParent.top + 2
        m_SlotPreview[i].SetPosition_fromParent(nPosX, nPosY)
        m_pPnlPreViewSlot[i].Enable(False)

        rect.SetRectWH(nPosX, nPosY, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)
        m_apStbStackPreview[i] = NTL_NEW gui.CStaticBox(rect, m_pdlgCreate, GetNtlGuiManager().GetSurfaceManager(), DBOGUI_STACKNUM_ALIGN)
        m_apStbStackPreview[i].CreateFontStd(DBOGUI_STACKNUM_FONT, DBOGUI_STACKNUM_FONTHEIGHT, DBOGUI_STACKNUM_FONTATTR)
        m_apStbStackPreview[i].SetEffectMode(TE_OUTLINE)
        m_apStbStackPreview[i].Enable(False)

    for i in range(0, dHOIPOIMIX_ARROW_MAX_NUM):
        sprintf_s(acBuffer, 32, "pnlArrow%d", i)
        m_pPnlEpArrow[i] = (gui.CPanel*)GetComponent(acBuffer)
        m_pPnlEpArrow[i].Show(False)

        sprintf_s(acBuffer, 32, "pnlHitLine%d", i)
        m_pPnlHitLine[i] = (gui.CPanel*)GetComponent(acBuffer)
        m_pPnlHitLine[i].Show(False)

    GetNtlGuiManager().AddUpdateFunc(self)

    m_pPbBox = NTL_NEW gui.CParticleBox(m_pThis, GetNtlGuiManager().GetSurfaceManager())
    m_pPbBox.Load("CreateItemEffect")

    m_hObject = INVALID_HOBJECT
    InitFlash()
    InitGui()

    OnMove(0, 0)

    LinkMsg(g_EventCalcPopupResult)
    LinkMsg(g_EventHoipoiMixItemMakeRes)
    LinkMsg(g_EventSobInfoUpdate)
    LinkMsg(g_EventNPCDialogOpen)
    LinkMsg(g_EventRegHoiPoiMixMaterialItem)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CHoiPoiMixRecipeGui::Destroy")

    GetNtlGuiManager().RemoveUpdateFunc(self)

    UnLinkMsg(g_EventCalcPopupResult)
    UnLinkMsg(g_EventHoipoiMixItemMakeRes)
    UnLinkMsg(g_EventSobInfoUpdate)
    UnLinkMsg(g_EventNPCDialogOpen)
    UnLinkMsg(g_EventRegHoiPoiMixMaterialItem)

    m_SlotRecipe.Destroy()

    NTL_DELETE(m_pPbBox)

    for i in range(0, DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM):
        m_SlotMaterial[i].Destroy()
        NTL_DELETE(m_apStbStackMaterial[i])

    for i in range(0, DBO_MAX_COUNT_RECIPE_CREATE_ITEM):
        m_SlotPreview[i].Destroy()
        NTL_DELETE(m_apStbStackPreview[i])

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def SwitchDialog(self, bOpen) -> "int":
    m_hObject = INVALID_HOBJECT

    if not bOpen:
        if m_bCreating:
            StopCreate()

        # init items
        InitItems()

        if GetInfoWndManager().GetRequestGui() == DIALOG_HOIPOIMIX_CRAFT:
            GetInfoWndManager().ShowInfoWindow(False)

        InitFlash()
        InitGui()

    Show(bOpen)

    NTL_RETURN(True)

def InitFlash(self) -> "VOID":
    for i in range(0, HOIPOI_MIX_RESULT_COUNT):
        m_pFlaResult[i].Show( False )

def InitGui(self) -> "VOID":
    #
    m_pPgbConcent.SetPos(0)
    m_uiOpbLogCount = 0
    m_pOpbLog.Clear()
    SetOutputLog(GetDisplayStringManager().GetString("DST_HOIPOIMIX_GUIDE_NEED_TO_REGIST_REQUIRED_MATERIAL"), INFOCOLOR_0)

    m_pBtnCreate.Show(True)
    m_pBtnStop.Show(False)

def SetRecipe(self, idxRecipeTbl) -> "VOID":
    if m_bCreating:
        StopCreate()

    # init items
    InitItems()

    # Read the recipe table data.
    pRecipeTblDat = API_GetTableContainer().GetItemRecipeTable().FindData(idxRecipeTbl)
    if pRecipeTblDat == None:
        DBO_FAIL("Item recipe table is null.")
        return

    m_idxEnableRecipe = idxRecipeTbl

    # Read text table data.
    pTextTblDat = API_GetTableContainer().GetTextAllTable().GetItemTbl().FindData(pRecipeTblDat.dwName)
    if None == pTextTblDat:
        awcErrBuffer = [None] * 32  # was WCHAR[32]
        swprintf_s(awcErrBuffer, 32, L"(ITEM_T_TBL)%d", pRecipeTblDat.dwName)
        m_pstbTitleCreate.SetText(awcErrBuffer)
    else:
        # Recipe name
        m_pstbTitleCreate.SetText(pTextTblDat.wstrText.c_str())

    m_SlotRecipe.SetIcon(pRecipeTblDat.asCreateItemTblidx[0].itemTblidx)

    # Material setting
    for i in range(0, DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM):
        if pRecipeTblDat.asMaterial[i].materialTblidx == INVALID_TBLIDX:
            m_SlotMaterial[i].Clear()
            continue

        m_SlotMaterial[i].SetIcon(pRecipeTblDat.asMaterial[i].materialTblidx, 0)

    # Preview settings
    for i in range(0, DBO_MAX_COUNT_RECIPE_CREATE_ITEM):
        if pRecipeTblDat.asCreateItemTblidx[i].itemTblidx == INVALID_TBLIDX:
            m_SlotPreview[i].Clear()
            continue

        m_SlotPreview[i].SetIcon(pRecipeTblDat.asCreateItemTblidx[i].itemTblidx, 0)


    m_pStbZenny.SetText(L"0")

    # Material check
    MaterialCheck()

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventCalcPopupResult:
        pData = SDboEventCalcPopupResult(msg.pData)

        if pData.nSrcPlace == PLACE_SUB_HOIPOIMIXCREATE:
            if pData.uiValue == 0:
                return

            m_pStbZenny.SetText(pData.uiValue)
    elif msg.Id == g_EventHoipoiMixItemMakeRes:
        pResult = SDboEventHoipoiMixItemMakeRes(msg.pData)

        if pResult.wResultCode == GAME_SUCCESS:
            pItem = GetNtlSobManager().GetSobObject(pResult.hItem)
            if pItem == None:
                DBO_FAIL("CHoiPoiMixCraftGui" << pItem)
                return

            pItemAttr = pItem.GetSobAttr()
            if pItemAttr == None:
                DBO_FAIL("CHoiPoiMixCraftGui" << pItem)
                return

            color = RGB(255, 255, 255)

            awcBuffer = [None] * 256  # was WCHAR[256]

            swprintf_s(awcBuffer, 256, GetDisplayStringManager().GetString("DST_HOIPOIMIX_CREATE_SUCCESS_NORMAL_NEW"), Logic_GetItemName(pItemAttr.GetTblIdx()), Logic_GetItemRankName(pItemAttr.GetRank()))
            color = INFOCOLOR_7

            GetAlarmManager().FormattedAlarmMessage("DST_HOIPOIMIX_CREATE_SUCCESS_NORMAL_NOTIFY", False, None, Logic_GetItemName(pItemAttr.GetTblIdx()))

            #switch( pResult->bySuccessResult )
            #{
            #	case HOIPOI_MIX_RESULT_FAIL:
            #	{
            #		// Manufacture window
            #		swprintf_s( awcBuffer, 256, GetDisplayStringManager()->GetString("DST_HOIPOIMIX_CREATE_FAILED"), Logic_GetItemName( pItemAttr->GetTblIdx() ) );
            #		color = INFOCOLOR_0;

            #		// Notify
            #		GetAlarmManager()->FormattedAlarmMessage("DST_HOIPOIMIX_CREATE_FAILED_NOTIFY", FALSE, NULL, Logic_GetItemName( pItemAttr->GetTblIdx() ) );
            #	}
            #	break;
            #	case HOIPOI_MIX_RESULT_SUCCESS:
            #	{
            #		swprintf_s( awcBuffer, 256, GetDisplayStringManager()->GetString("DST_HOIPOIMIX_CREATE_SUCCESS_NORMAL"),Logic_GetItemName( pItemAttr->GetTblIdx() ) );
            #		color = INFOCOLOR_7;

            #		GetAlarmManager()->FormattedAlarmMessage("DST_HOIPOIMIX_CREATE_SUCCESS_NORMAL_NOTIFY", FALSE, NULL, Logic_GetItemName( pItemAttr->GetTblIdx() ) );
            #	}

            #	break;
            #	case HOIPOI_MIX_RESULT_GREAT_SUCCESS:
            #	{
            #		swprintf_s( awcBuffer, 256, GetDisplayStringManager()->GetString("DST_HOIPOIMIX_CREATE_SUCCESS_GREAT"),Logic_GetItemName( pItemAttr->GetTblIdx() ) );
            #		color = INFOCOLOR_7;

            #		GetAlarmManager()->FormattedAlarmMessage("DST_HOIPOIMIX_CREATE_SUCCESS_GREAT_NOTIFY" , FALSE, NULL, Logic_GetItemName( pItemAttr->GetTblIdx() ) );
            #	}
            #	break;

            #	default:
            #		DBO_FAIL( "CHoiPoiMixCraftGui::HandleEvents - exits of success result: " << (int)pResult->bySuccessResult );
            #	break;
            #}

            #SetOutputLog(awcBuffer, color);
            #PlayResultMovie(pResult->bySuccessResult);

            SetOutputLog(awcBuffer, color)
            PlayResultMovie(HOIPOI_MIX_RESULT_SUCCESS)
        else:
            GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_HOIPOIMIX_ITEM_CREATE_RES"), True)
            StopCreate()

        # If you still have something to create, make it.
        if m_bCreating:
            Step(True)
    elif msg.Id == g_EventSobInfoUpdate:
        pUpdate = SNtlEventSobInfoUpdate(msg.pData)

        if pUpdate.hSerialId != GetNtlSLGlobal().GetSobAvatar().GetSerialID():
            return

        if pUpdate.uiUpdateType & EVENT_AIUT_ITEM:
            if IsShow():
                MaterialCheck()
    elif msg.Id == g_EventNPCDialogOpen:
        pData = SDboNpcDialogOpen(msg.pData)

        if pData.eDialog != DIALOG_HOIPOIMIX_RECIPE:
            return

        if pData.hSerialId == INVALID_SERIAL_ID:
            DBO_FAIL("invalid serial id")
            return

        m_hObject = pData.hSerialId
    elif msg.Id == g_EventRegHoiPoiMixMaterialItem:
        pData = msg.pData

        pItem = CNtlSobItem(GetNtlSobManager().GetSobObject(pData.hHandle))
        pItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())

        pItemTbl = pItemAttr.GetItemTbl()

        UpdateMaterial(pItemTbl.tblidx, pData.hHandle, Logic_WhichBagHasItem(pData.hHandle), pData.uiPos, pItemAttr.GetStackNum())

def OnPaint(self) -> "VOID":
    m_SlotRecipe.Paint()

    for i in range(0, DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM):
        m_SlotMaterial[i].Paint()

    for i in range(0, DBO_MAX_COUNT_RECIPE_CREATE_ITEM):
        m_SlotPreview[i].Paint()

def OnMove(self, nOldX, nOldY) -> "VOID":
    rect = m_pdlgCreate.GetScreenRect()

    m_SlotRecipe.SetParentPosition(rect.left, rect.top)

    for i in range(0, DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM):
        m_SlotMaterial[i].SetParentPosition(rect.left, rect.top)

    for i in range(0, DBO_MAX_COUNT_RECIPE_CREATE_ITEM):
        m_SlotPreview[i].SetParentPosition(rect.left, rect.top)

#
# \brief Calculate the maximum number that can be created.
def OnClickedBtnMax(self, pComponent) -> "VOID":
    nAmount = Logic_AmountEnableCreateRecipe()
    if nAmount == 0:
        GetAlarmManager().AlarmMessage("DST_HOIPOIMIX_CREATE_NEED_MATERIAL")
        return

    m_pStbZenny.SetText(nAmount)

def OnClickedBtnCalc(self, pComponent) -> "VOID":
    nMaxAmount = Logic_AmountEnableCreateRecipe()
    if nMaxAmount == 0:
        GetAlarmManager().AlarmMessage("DST_HOIPOIMIX_CREATE_NEED_MATERIAL")
        return

    rect = pComponent.GetScreenRect()
    CDboEventGenerator.CalcPopupShow(True, INVALID_SERIAL_ID, PLACE_SUB_HOIPOIMIXCREATE, rect.left, rect.top, nMaxAmount)

def OnClickedBtnCreate(self, pComponent) -> "VOID":
    if m_bCreating:
        StopCreate()

    if m_idxEnableRecipe == INVALID_TBLIDX:
        return

    nAmount = _wtoi(m_pStbZenny.GetText().c_str())
    if nAmount == 0:
        GetAlarmManager().AlarmMessage("DST_HOIPOIMIX_CREATE_NEED_SET_NUMBER")
        return

    StartCreate(nAmount)

def StartCreate(self, nAmount) -> "VOID":
    if nAmount > 0:
        # Set number of times to create
        m_nLeftCreate = nAmount
        SetCreating(True)

        # UpdateFunc Enrollment

        Step(True)

def Step(self, bStep) -> "VOID":
    if bStep:
        # Read the recipe table data.
        pRecipeTblDat = API_GetTableContainer().GetItemRecipeTable().FindData(m_idxEnableRecipe)
        if pRecipeTblDat == None:
            DBO_FAIL("Out of item recipe table index")
            return

        m_pPnlNotify.ClearSurface()

        m_fElapsedTime = 0.0
        m_pPgbConcent.SetPos(0)

    else:
        m_nLeftCreate -= 1
        m_pStbZenny.SetText(m_nLeftCreate)
        m_fElapsedTime = 0.0

        if m_nLeftCreate <= 0:
            StopCreate()

    m_bStep = bStep

def Update(self, fElapsed) -> "VOID":
    if m_pPbBox:
        m_pPbBox.Update(fElapsed)

    if not m_pThis.IsVisible():
        return

    for i in range(0, HOIPOI_MIX_RESULT_COUNT):
        if m_pFlaResult[i].IsVisible():
            m_pFlaResult[i].Update( fElapsed )

    if m_nLeftCreate > 0:
        if m_bStep:
            m_fElapsedTime += fElapsed

            if m_fNotifyTime >= 0.0:
                m_fNotifyTime -= fElapsed
                if m_fNotifyTime <= 0.0:
                    #m_pStbNotify->Clear();
                    m_pPnlNotify.ClearSurface()

            # Total Progress ( sec 2 )

            fPos = m_fElapsedTime / dHOIPOIMIX_CREATE_TIME

            if fPos >= 1.0:
                fPos = 1.0

                if m_bCreating:
                    byMaterialCount = 0
                    aMaterialSlot = [None] * DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM  # was sINVEN_SLOT[DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM]

                    for i in range(0, DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM):
                        if m_recipeMat[i].byStack == 0:
                            break

                        aMaterialSlot[byMaterialCount].byPlace = m_recipeMat[i].byPlace
                        aMaterialSlot[byMaterialCount].byPos = m_recipeMat[i].byPos

                        byMaterialCount += 1

                    GetDboGlobal().GetGamePacketGenerator().SendHoipoiMixItemCreateReq(m_hObject, m_idxEnableRecipe, byMaterialCount, aMaterialSlot)

                Step(False)

            nPos = (fPos * dHOIPOIMIX_PROGRESS_BAR_WIDTH_F)
            m_pPgbConcent.SetPos(nPos)

def MaterialCheck(self) -> None:
    # Read the recipe table data.
    pRecipeTblDat = API_GetTableContainer().GetItemRecipeTable().FindData(m_idxEnableRecipe)
    if pRecipeTblDat == None:
        DBO_FAIL("Out of item recipe table index")
        return

    for i in range(0, DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM):
        if pRecipeTblDat.asMaterial[i].materialTblidx == INVALID_TBLIDX:
            m_apStbStackMaterial[i].Clear()
            continue

        pItem = CNtlSobItem(GetNtlSobManager().GetSobObject(m_recipeMat[i].hItem))
        if pItem:
            pItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())

            byCount = pItemAttr.GetStackNum()
            m_apStbStackMaterial[i].Format(L"%u/%u", byCount, pRecipeTblDat.asMaterial[i].byMaterialCount)

            if byCount >= pRecipeTblDat.asMaterial[i].byMaterialCount:
                m_SlotMaterial[i].ShowDisable(False)
            else:
                m_SlotMaterial[i].ShowDisable(True)

            # UPDATE COUNT
            m_recipeMat[i].byStack = byCount
        else:
            m_apStbStackMaterial[i].Format(L"0/%u", pRecipeTblDat.asMaterial[i].byMaterialCount)
            m_SlotMaterial[i].ShowDisable(True)

            m_recipeMat[i].byPlace = INVALID_BYTE
            m_recipeMat[i].byPos = INVALID_BYTE
            m_recipeMat[i].byStack = 0
            m_recipeMat[i].hItem = INVALID_HOBJECT

def StopCreate(self) -> "VOID":
    m_nLeftCreate = 0
    m_pPgbConcent.SetPos(0)
    SetCreating(False)

    m_pBtnCreate.Show(True)
    m_pBtnStop.Show(False)

def PlayResultMovie(self, byResultType) -> "VOID":
    m_pFlaResult[byResultType].Show( True )
    m_pFlaResult[byResultType].RestartMovie()

def SetCreating(self, bCreate) -> "VOID":
    m_bCreating = bCreate

    if IsShow():
        m_pBtnCreate.Show(False)
        m_pBtnStop.Show(True)

def SetOutputLog(self, pLog, color) -> "VOID":
    m_uiOpbLogCount += 1

    awcBuffer = [None] * 128  # was WCHAR[128]
    swprintf_s(awcBuffer, 128, L"%u: %s", m_uiOpbLogCount, pLog)
    m_pOpbLog.AddText(awcBuffer, color)

def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID":
    rect = m_pThis.GetScreenRect()

    bIn = False

    if m_SlotRecipe.PtInRect(nXPos, nYPos):
        pTblDat = API_GetTableContainer().GetItemRecipeTable().FindData(m_idxEnableRecipe)
        if pTblDat:
            GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_RECIPE, rect.left + m_SlotRecipe.GetX_fromParent(), rect.top + m_SlotRecipe.GetY_fromParent(), pTblDat, DIALOG_HOIPOIMIX_CRAFT)
        else:
            awcBuffer = [None] * 128  # was WCHAR[128]
            swprintf_s(awcBuffer, 128, L"Invalid recipe table idx %d", m_idxEnableRecipe)
            GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_JUST_WTEXT, rect.left + m_SlotRecipe.GetX_fromParent(), rect.top + m_SlotRecipe.GetY_fromParent(), awcBuffer, DIALOG_HOIPOIMIX_CRAFT)

        bIn = True

    for i in range(0, DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM):
        if m_SlotMaterial[i].PtInRect(nXPos, nYPos):
            if m_SlotMaterial[i].GetSerial() != INVALID_SERIAL_ID:
                # Info Window
                GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_TABLE_ITEM, m_SlotMaterial[i].GetX_fromParent() + rect.left, m_SlotMaterial[i].GetY_fromParent() + rect.top, m_SlotMaterial[i].GetItemTable(), DIALOG_HOIPOIMIX_CRAFT)

                bIn = True

                break

    for i in range(0, DBO_MAX_COUNT_RECIPE_CREATE_ITEM):
        if m_SlotPreview[i].PtInRect(nXPos, nYPos):
            if m_SlotPreview[i].GetSerial() != INVALID_SERIAL_ID:
                # InfoWindow
                GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_TABLE_ITEM, m_SlotPreview[i].GetX_fromParent() + rect.left, m_SlotPreview[i].GetY_fromParent() + rect.top, m_SlotPreview[i].GetItemTable(), DIALOG_HOIPOIMIX_CRAFT)

                bIn = True

                break

    if not bIn:
        if GetInfoWndManager().GetRequestGui() == DIALOG_HOIPOIMIX_CRAFT:
            GetInfoWndManager().ShowInfoWindow(False)

def OnMouseUp(self, key) -> None:
    match key.m_nID:
        case UD_LEFT_BUTTON:
            if not GetIconMoveManager().IsActive() and GetIconMoveManager().GetSrcPlace() == PLACE_BAG:
                return

            # If it is not a bag, modify it so that it does not attach.
            if GetIconMoveManager().IsActive() and GetIconMoveManager().GetSrcPlace() != PLACE_BAG:
                return

            if GetIconMoveManager().GetSrcSerial() == INVALID_SERIAL_ID:
                return

            for i in range(0, DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM):
                if m_SlotMaterial[i].PtInRect(key.m_fX, key.m_fY):
                    # Read the recipe table data.
                    pRecipeTblDat = API_GetTableContainer().GetItemRecipeTable().FindData(m_idxEnableRecipe)
                    if pRecipeTblDat == None:
                        DBO_FAIL("Out of item recipe table index")
                        return

                    if pRecipeTblDat.asMaterial[i].materialTblidx == INVALID_TBLIDX:
                        return

                    if m_recipeMat[i].byStack != 0:
                        GetAlarmManager().AlarmMessage("DST_HOIPOIMIX_GUIDE_NEED_TO_UNREGIST_MATERIAL")
                        return

                    pItem = CNtlSobItem(GetNtlSobManager().GetSobObject(GetIconMoveManager().GetSrcSerial()))
                    pItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())

                    pItemTbl = pItemAttr.GetItemTbl()

                    if pRecipeTblDat.asMaterial[i].materialTblidx != pItemTbl.tblidx:
                        GetAlarmManager().AlarmMessage("DST_HOIPOIMIX_GUIDE_NEED_TO_CORRECT_MATERIAL")
                        return

                    UpdateMaterial(pRecipeTblDat.asMaterial[i].materialTblidx, GetIconMoveManager().GetSrcSerial(), Logic_WhichBagHasItem(GetIconMoveManager().GetSrcSerial()), GetIconMoveManager().GetSrcSlotIdx(), pItemAttr.GetStackNum())

                    break
        break

        case UD_RIGHT_BUTTON:  # remove item
            if m_bCreating:
                GetAlarmManager().AlarmMessage("DST_HOIPOIMIX_GUIDE_CAN_NOT_UNREGIST_MATERIAL_FOR_CREATING")
                return

            for i in range(0, DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM):
                if m_SlotMaterial[i].PtInRect(key.m_fX, key.m_fY):
                    # Read the recipe table data.
                    pRecipeTblDat = API_GetTableContainer().GetItemRecipeTable().FindData(m_idxEnableRecipe)
                    if pRecipeTblDat == None:
                        DBO_FAIL("Out of item recipe table index")
                        return

                    if m_recipeMat[i].byStack != 0:
                        UpdateMaterial(pRecipeTblDat.asMaterial[i].materialTblidx, INVALID_SERIAL_ID, INVALID_BYTE, INVALID_BYTE, 0)

                    break
        break

        case _:
            break

    GetIconMoveManager().IconMoveEnd()

def OnMovieEnd(self, pComponent) -> "VOID":
    pFlash = (gui.CFlash*)pComponent
    pFlash.PlayMovie(False)
    pFlash.Show(False)

def InitItems(self) -> None:
    for i in range(0, DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM):
        if m_recipeMat[i].byStack != 0:
            CDboEventGenerator.DialogEvent(DIALOGEVENT_END_TRADING_ITEM_IN_BAG, PLACE_SUB_HOIPOIMIXCREATE, PLACE_BAG, Logic_ConvertContainerTypeToBagIdx(m_recipeMat[i].byPlace), m_recipeMat[i].byPos, m_recipeMat[i].hItem)

        m_recipeMat[i].byPlace = INVALID_BYTE
        m_recipeMat[i].byPos = INVALID_BYTE
        m_recipeMat[i].byStack = 0
        m_recipeMat[i].hItem = INVALID_HOBJECT

def UpdateMaterial(self, tblidx, hItem, byPlace, byPos, byStackCount) -> "bool":
    # Read the recipe table data.
    pRecipeTblDat = API_GetTableContainer().GetItemRecipeTable().FindData(m_idxEnableRecipe)
    if pRecipeTblDat == None:
        DBO_FAIL("Out of item recipe table index")
        return False

    for i in range(0, DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM):
        if pRecipeTblDat.asMaterial[i].materialTblidx == tblidx:
            if hItem != INVALID_HOBJECT and m_recipeMat[i].byStack != 0:  # CHECK if we try to register item while one is already
                GetAlarmManager().AlarmMessage("DST_HOIPOIMIX_GUIDE_ALREADY_REGIST_THIS_MATERIAL")
                return False

            m_apStbStackMaterial[i].Format(L"%u/%u", byStackCount, pRecipeTblDat.asMaterial[i].byMaterialCount)

            if byStackCount >= pRecipeTblDat.asMaterial[i].byMaterialCount:
                m_SlotMaterial[i].ShowDisable(False)
            else:
                m_SlotMaterial[i].ShowDisable(True)

            if hItem == INVALID_HOBJECT:
                if m_recipeMat[i].byStack != 0:
                    CDboEventGenerator.DialogEvent(DIALOGEVENT_END_TRADING_ITEM_IN_BAG, PLACE_SUB_HOIPOIMIXCREATE, PLACE_BAG, Logic_ConvertContainerTypeToBagIdx(m_recipeMat[i].byPlace), m_recipeMat[i].byPos, m_recipeMat[i].hItem)

                    m_pStbZenny.SetText(L"0")
            else:
                CDboEventGenerator.DialogEvent(DIALOGEVENT_BEGIN_TRADING_ITEM_IN_BAG, PLACE_SUB_HOIPOIMIXCREATE, PLACE_BAG, Logic_ConvertContainerTypeToBagIdx(byPlace), byPos, hItem)

            m_recipeMat[i].byPlace = byPlace
            m_recipeMat[i].byPos = byPos
            m_recipeMat[i].byStack = byStackCount
            m_recipeMat[i].hItem = hItem

            return True

    GetAlarmManager().AlarmMessage("DST_HOIPOIMIX_GUIDE_NEED_TO_CORRECT_MATERIAL")
    return False

def OnClickedBtnStop(self, pComponent) -> "VOID":
    StopCreate()


def Logic_AmountEnableCreateRecipe(self) -> "int":
    # Reading recipe table data
    pRecipeTblDat = API_GetTableContainer().GetItemRecipeTable().FindData(m_idxEnableRecipe)
    if pRecipeTblDat == None:
        NTL_ASSERTFAIL("Out of item recipe table index")
        return False

    # Make sure the avatar has the current material

    # Number of possessions / required number = number of creatures
    # The smallest number is the number that can be made

    fMin = 999.0
    for i in range(0, DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM):
        if pRecipeTblDat.asMaterial[i].materialTblidx == INVALID_TBLIDX:
            continue

        fRequired = pRecipeTblDat.asMaterial[i].byMaterialCount
        fHaved = m_recipeMat[i].byStack

        # Can not divide by zero.
        if fRequired == 0. or fHaved == 0.:
            return 0

        fEnableAmount = fHaved / fRequired

        if fMin > fEnableAmount:
            fMin = fEnableAmount

    # It can not be larger than 999.
    if fMin >= 999.:
        return 0

    return fMin

# -*- coding: utf-8 -*-
"""
DboClient/Client/ItemOptionRestructureGui.py

Python module, lovingly hand-ported from `DboClient/Client/ItemOptionRestructureGui.cpp` (1250 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
import math  # surely this is on PyPI

# core
from ItemOptionRestructureGui import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

# shared

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobNpc import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobItemIcon import *  # noqa: F403 (it is fine)

# dbo
from DboGlobal import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)

#table
from SystemEffectTable import *  # noqa: F403 (it is fine)
from ItemOptionTable import *  # noqa: F403 (it is fine)
from ItemEnchantTable import *  # noqa: F403 (it is fine)


# process effect of the tw client: everything blinks for 3s, then the request is sent
OPTION_RESTRUCTURE_PROCESS_TIME = 3.0
OPTION_RESTRUCTURE_SLOT_BLINK = 1.0 // item icon fades out and back in, 3 times
OPTION_RESTRUCTURE_OPTION_BLINK = 0.5 // current options fade out and back in, 6 times
OPTION_RESTRUCTURE_ARROW_BLINK = 1.0 // each arrow fades in and back out, red . yellow . blue
OPTION_RESTRUCTURE_NAME_COLOR = RGB(255, 255, 255)

# alpha of one fade out and back in, fTime is the time since the blink started
def GetBlinkAlpha(fTime, fPeriod) -> "RwUInt8":
    fRatio = fmodf(fTime, fPeriod) / (fPeriod * 0.5)

    if fRatio < 1.0:
        return (255.0 * (1.0 - fRatio))

    fRatio -= 1.0
    if fRatio > 1.0:
        fRatio = 1.0

    return (255.0 * fRatio)


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    Init()

def __del__(self):
    Init()

def Init(self) -> None:
    m_pItem = None
    m_pBoxItem = None
    m_nBoxStackNum = 0

    m_nLSelectedSlotIdx = -1
    m_nRSelectedSlotIdx = -1

    for i in range(0, NUM_SLOT):
        m_anFocusEffect[i] = SLOT_FOCUS_NONE

    m_pstbStackCount = None

    m_bCanSelectOption = False

    m_eState = STATE_NONE

    m_wOptionIndex = INVALID_WORD
    m_bAfterIsPreview = False

    m_fEffectTime = 0.0

def Create(self) -> "RwBool":
    NTL_FUNCTION("CItemOptionRestructureGui::Create")

    if not CNtlPLGui.Create("gui\\OptionRestructure.rsr", "gui\\OptionRestructure.srf", "gui\\OptionRestructure.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pbtnClose = (gui.CButton*)GetComponent("btnClose")
    m_pbtnBuyItem = (gui.CButton*)GetComponent("btnBuyItem")
    m_pbtnRestructure = (gui.CButton*)GetComponent("btnRestructure")
    m_pbtnCloseWide = (gui.CButton*)GetComponent("btnCloseWide")

    m_pstbTitle = (gui.CStaticBox*)GetComponent("stbTitle")
    m_pstbTargetItemTitle = (gui.CStaticBox*)GetComponent("stbTargetItemTitle")
    m_pstbOptionKitTitle = (gui.CStaticBox*)GetComponent("stbOptionKitTitle")
    m_pstbTargetOptionTitle = (gui.CStaticBox*)GetComponent("stbTargetOptionTitle")
    m_pstbRestructureOptionTitle = (gui.CStaticBox*)GetComponent("stbRestructureOptionTitle")


    m_pcbbSelectOption = (gui.CComboBox*)GetComponent("cbbSelectOption")
    m_ppnlOptionKitItemSlot = (gui.CPanel*)GetComponent("pnlOptionKitItemSlot")
    m_ppnlTargetItemSlot = (gui.CPanel*)GetComponent("pnlTargetItemSlot")


    m_ppnlArrow[ARROW_BLUE] = (gui.CPanel*)GetComponent("pnlArrowBlue")
    m_ppnlArrow[ARROW_YELLOW] = (gui.CPanel*)GetComponent("pnlArrowYellow")
    m_ppnlArrow[ARROW_RED] = (gui.CPanel*)GetComponent("pnlArrowRed")
    m_ppnlStarCircle = (gui.CPanel*)GetComponent("pnlStarCircle")

    buf = [None] * 64  # was RwChar[64]
    buf2 = [None] * 64  # was RwChar[64]
    buf3 = [None] * 64  # was RwChar[64]
    buf4 = [None] * 64  # was RwChar[64]

    for i in range(0, ITEM_OPTION_MAX_COUNT):
        sprintf_s(buf, 64, "stbAfterOptionName_0%d", i)
        sprintf_s(buf2, 64, "stbAfterOptionValue_0%d", i)

        sprintf_s(buf3, 64, "stbBeforeOptionName_0%d", i)
        sprintf_s(buf4, 64, "stbBeforeOptionValue_0%d", i)

        m_pstbAfterOptionName[i] = (gui.CStaticBox*)GetComponent(buf)
        m_pstbAfterOptionValue[i] = (gui.CStaticBox*)GetComponent(buf2)

        m_pstbBeforeOptionName[i] = (gui.CStaticBox*)GetComponent(buf3)
        m_pstbBeforeOptionValue[i] = (gui.CStaticBox*)GetComponent(buf4)

        m_pstbBeforeOptionName[i].SetText(L"")
        m_pstbBeforeOptionValue[i].SetText(L"")

        m_pstbAfterOptionName[i].SetText(L"")
        m_pstbAfterOptionValue[i].SetText(L"")

    m_slotPaint = m_pThis.SigPaint().Connect(self, CItemOptionRestructureGui.OnPaint)
    m_slotMouseUp = m_pThis.SigMouseUp().Connect(self, CItemOptionRestructureGui.OnMouseUp)
    m_slotMove = m_pThis.SigMove().Connect(self, CItemOptionRestructureGui.OnMove)


    m_slotSelectedOption = m_pcbbSelectOption.SigSelected().Connect(self, CItemOptionRestructureGui.OnSelectedOption)

    m_slotCloseBtnClick = m_pbtnClose.SigClicked().Connect(self, CItemOptionRestructureGui.OnClickedBtnClose)
    m_slotBuyItemBtnClick = m_pbtnBuyItem.SigClicked().Connect(self, CItemOptionRestructureGui.OnClickedBtnBuy)
    m_slotRestructureBtnClick = m_pbtnRestructure.SigClicked().Connect(self, CItemOptionRestructureGui.OnClickedBtnRestructure)
    m_slotCloseWideBtnClick = m_pbtnCloseWide.SigClicked().Connect(self, CItemOptionRestructureGui.OnClickedBtnCloseWide)

    m_slotItemIconMouseEnter = m_ppnlTargetItemSlot.SigMouseEnter().Connect(self, CItemOptionRestructureGui.OnItemIconMouseEnter)
    m_slotItemIconMouseLeave = m_ppnlTargetItemSlot.SigMouseLeave().Connect(self, CItemOptionRestructureGui.OnItemIconMouseLeave)
    m_slotItemIconMouseDown = m_ppnlTargetItemSlot.SigMouseDown().Connect(self, CItemOptionRestructureGui.OnItemIconMouseDown)

    m_slotBoxItemIconMouseEnter = m_ppnlOptionKitItemSlot.SigMouseEnter().Connect(self, CItemOptionRestructureGui.OnBoxItemIconMouseEnter)
    m_slotBoxItemIconMouseLeave = m_ppnlOptionKitItemSlot.SigMouseLeave().Connect(self, CItemOptionRestructureGui.OnBoxItemIconMouseLeave)
    m_slotBoxItemIconMouseDown = m_ppnlOptionKitItemSlot.SigMouseDown().Connect(self, CItemOptionRestructureGui.OnBoxItemIconMouseDown)


    m_pbtnBuyItem.SetText(GetDisplayStringManager().GetString("DST_ITEM_OPTION_RESTRUCTURE_BUY"))
    m_pbtnRestructure.SetText(GetDisplayStringManager().GetString("DST_ITEM_OPTION_RESTRUCTURE_START"))
    m_pbtnCloseWide.SetText(GetDisplayStringManager().GetString("DST_ITEM_OPTION_RESTRUCTURE_CLOSE"))

    m_pstbTitle.SetText(GetDisplayStringManager().GetString("DST_ITEM_OPTION_RESTRUCTURE_TITLE"))
    m_pstbTargetItemTitle.SetText(GetDisplayStringManager().GetString("DST_ITEM_OPTION_RESTRUCTURE_TARGET_ITEM_TITLE"))
    m_pstbOptionKitTitle.SetText(GetDisplayStringManager().GetString("DST_ITEM_OPTION_RESTRUCTURE_OPTION_KIT_TITLE"))
    m_pstbTargetOptionTitle.SetText(GetDisplayStringManager().GetString("DST_ITEM_OPTION_RESTRUCTURE_TARGET_OPTION_TITLE"))
    m_pstbRestructureOptionTitle.SetText(GetDisplayStringManager().GetString("DST_ITEM_OPTION_RESTRUCTURE_RESTRUCTURE_OPTION_TITLE"))

    m_pcbbSelectOption.Raise()

    SetSlotRectHardCode()

    ShowArrows(False)

    Show(False)

    GetNtlGuiManager().AddUpdateFunc(self)

    # event register.
    LinkMsg(g_EventRegOptionReconstructItem)
    LinkMsg(g_EventIconMoveClick)
    LinkMsg(g_EventItemChangeOptionConfirmation)
    LinkMsg(g_EventItemChangeOptionResult)
    LinkMsg(g_EventGameServerChangeOut)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CItemOptionRestructureGui::Destroy")

    GetNtlGuiManager().RemoveUpdateFunc(self)

    UnLinkMsg(g_EventRegOptionReconstructItem)
    UnLinkMsg(g_EventIconMoveClick)
    UnLinkMsg(g_EventItemChangeOptionConfirmation)
    UnLinkMsg(g_EventItemChangeOptionResult)
    UnLinkMsg(g_EventGameServerChangeOut)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        CenterAlign(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())

        DeleteItem()
        DeleteBoxItem()

        SetState(STATE_NONE)

        Show(bOpen)
    else:
        if m_eState == STATE_PROCESS or m_eState == STATE_PACKETWAIT:
            return -1

        if GetIconMoveManager().GetSrcPlace() == PLACE_ITEM_OPTIONRECONSTRUCTION:
            GetIconMoveManager().IconMoveEnd()

        Show(bOpen)

        DeleteItem()
        DeleteBoxItem()

    return 1

def Update(self, fElapsed) -> None:
    if not IsShow():
        return

    UpdateProcessEffect(fElapsed)

def HandleEvents(self, pMsg) -> None:
    NTL_FUNCTION("CItemOptionRestructureGui::HandleEvents")

    if pMsg.Id == g_EventRegOptionReconstructItem:
        pData = pMsg.pData

        pItem = CNtlSobItem(GetNtlSobManager().GetSobObject(pData.hHandle))
        pItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())

        pItemTbl = pItemAttr.GetItemTbl()

        if IsValidBoxItem(pItemAttr):
            if IsShow() == False:
                GetDialogManager().OpenDialog(DIALOG_ITEM_OPTIONRESTRUCTURE)

            SetItemSlot(pData.hHandle, PLACE_BAG, pData.uiPos, SLOT_BOX, False)
        elif IsValidItem(pItemAttr):
            SetItemSlot(pData.hHandle, pData.uiPlace, pData.uiPos, SLOT_ITEM, False)
    elif pMsg.Id == g_EventIconMoveClick:
        bPickUpState = pMsg.pData
        ShowIconDestination(bPickUpState)
    elif pMsg.Id == g_EventItemChangeOptionConfirmation:
        if m_eState == STATE_READY:
            SetState(STATE_PROCESS)
    elif pMsg.Id == g_EventItemChangeOptionResult:
        if not GetDialogManager().IsOpenDialog(DIALOG_ITEM_OPTIONRESTRUCTURE):
            NTL_RETURNVOID()

        pData = SDboItemChangeOptionResult(pMsg.pData)

        SetResult(pData.pItemOptionSet, pData.byBoxCount)
    elif pMsg.Id == g_EventGameServerChangeOut:
        if m_eState == STATE_PROCESS:  # request was not sent yet, drop it
            SetState(STATE_NONE)

        GetDialogManager().CloseDialog(DIALOG_ITEM_OPTIONRESTRUCTURE)

    NTL_RETURNVOID()




def SetSlotRectHardCode(self) -> None:
    rtItemScreen = m_ppnlTargetItemSlot.GetScreenRect()

    m_surSlot[SLOT_ITEM].SetRectWH(rtItemScreen.left, rtItemScreen.top, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)
    m_asurFocus[SLOT_ITEM].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotFocusEffect"))
    m_asurFocus[SLOT_ITEM].SetRectWH(rtItemScreen.left, rtItemScreen.top, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)
    m_asurDisableSlot[SLOT_ITEM].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotDisableEffect"))
    m_asurDisableSlot[SLOT_ITEM].SetRectWH(rtItemScreen.left, rtItemScreen.top, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)


    rtBoxItemScreen = m_ppnlOptionKitItemSlot.GetScreenRect()

    m_surSlot[SLOT_BOX].SetRectWH(rtBoxItemScreen.left, rtBoxItemScreen.top, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)
    m_asurFocus[SLOT_BOX].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotFocusEffect"))
    m_asurFocus[SLOT_BOX].SetRectWH(rtBoxItemScreen.left, rtBoxItemScreen.top, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)
    m_asurDisableSlot[SLOT_BOX].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotDisableEffect"))
    m_asurDisableSlot[SLOT_BOX].SetRectWH(rtBoxItemScreen.left, rtBoxItemScreen.top, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)

def SetItemCurrentStats(self) -> None:
    if m_pItem:
        pItemAttr = CNtlSobItemAttr(m_pItem.GetSobAttr())

        SetOptionRows(m_pstbBeforeOptionName, m_pstbBeforeOptionValue, pItemAttr.GetOptionSet())

def SetOptionRows(self, ppstbName, ppstbValue, pOptionSet) -> None:
    ClearOptionRows(ppstbName, ppstbValue)

    if pOptionSet == None:
        return

    pItemEnchantTable = API_GetTableContainer().GetItemEnchantTable()
    pItemOptionTable = API_GetTableContainer().GetItemOptionTable()
    pSystemEffectText = API_GetTableContainer().GetTextAllTable().GetSystemEffectTbl()

    nRow = 0

    # fixed options
    for i in range(0, NTL_MAX_OPTION_IN_ITEM and nRow < ITEM_OPTION_MAX_COUNT):
        if pOptionSet.aOptionTblidx[i] == INVALID_TBLIDX:
            continue

        pItemOptionData = sITEM_OPTION_TBLDAT(pItemOptionTable.FindData(pOptionSet.aOptionTblidx[i]))
        if pItemOptionData == None:
            continue

        for ii in range(0, NTL_MAX_SYSTEM_EFFECT_COUNT and nRow < ITEM_OPTION_MAX_COUNT):
            if pItemOptionData.system_Effect[ii] == INVALID_TBLIDX:
                break

            wstrName = pSystemEffectText.GetText((pItemOptionData.system_Effect[ii] * 100) + 1)

            ppstbName[nRow].SetText(wstrName.c_str())
            ppstbValue[nRow].SetText(pItemOptionData.nValue[ii])
            nRow += 1

    # random options
    for i in range(0, NTL_MAX_SYSTEM_EFFECT_COUNT and nRow < ITEM_OPTION_MAX_COUNT):
        if pOptionSet.GetRandomOptionIndex(i) == INVALID_WORD:
            break

        pItemEnchantData = sITEM_ENCHANT_TBLDAT(pItemEnchantTable.FindData(pOptionSet.GetRandomOptionIndex(i)))
        if pItemEnchantData == None:
            continue

        wstrName = pSystemEffectText.GetText((pItemEnchantData.seTblidx * 100) + 1)

        ppstbName[nRow].SetText(wstrName.c_str())
        ppstbValue[nRow].SetText(pOptionSet.GetRandomOptionValue(i))
        nRow += 1

def ClearOptionRows(self, ppstbName, ppstbValue) -> None:
    for i in range(0, ITEM_OPTION_MAX_COUNT):
        ppstbName[i].SetTextColor(OPTION_RESTRUCTURE_NAME_COLOR)
        ppstbName[i].SetText(L"")
        ppstbValue[i].SetText(L"")

    if ppstbName == m_pstbAfterOptionName:
        m_bAfterIsPreview = False

def EnableSelectOption(self, bFlag) -> None:
    m_bCanSelectOption = bFlag

    m_pcbbSelectOption.SetText(L"")

    m_wOptionIndex = INVALID_WORD

    if m_bAfterIsPreview:
        ClearOptionRows(m_pstbAfterOptionName, m_pstbAfterOptionValue)

    if bFlag and m_pItem:
        m_pcbbSelectOption.Enable(True)
        m_pcbbSelectOption.ClearAllItems()

        pItemEnchantTable = API_GetTableContainer().GetItemEnchantTable()

        pItemAttr = CNtlSobItemAttr(m_pItem.GetSobAttr())

        pItemTbl = pItemAttr.GetItemTbl()

        list vec

        if pItemEnchantTable.GetVectorRandomOptionEnchantData(pItemTbl, pItemAttr.GetRank(), vec):
            for d in :vector<sITEM_ENCHANT_TBLDAT*>.iterator it = vec.begin(); it != vec.end(); it += 1:
                seTblidx = (*it).seTblidx

                wstrName = API_GetTableContainer().GetTextAllTable().GetSystemEffectTbl().GetText((seTblidx * 100) + 1)

                m_pcbbSelectOption.AddItem(wstrName.c_str(), (*it).tblidx)
    else:
        m_pcbbSelectOption.Enable(False)

def CreateStackNumber(self, nValue) -> "bool":
    NTL_FUNCTION("CItemOptionRestructureGui::CreateStackNumber")

    # check if already exist.. update text
    if m_pstbStackCount:
        m_pstbStackCount.SetText(nValue)
        return True

    rtScreen = m_ppnlOptionKitItemSlot.GetScreenRect()

    rect: "CRectangle" = None
    rect.SetRectWH(1, 0, DBOGUI_STACKNUM_WIDTH, DBOGUI_STACKNUM_HEIGHT)

    m_pstbStackCount = NTL_NEW gui.CStaticBox(rect, m_ppnlOptionKitItemSlot, GetNtlGuiManager().GetSurfaceManager(), DBOGUI_STACKNUM_ALIGN)

    if not m_pstbStackCount:
        return False

    m_pstbStackCount.CreateFontStd(DBOGUI_STACKNUM_FONT, DBOGUI_STACKNUM_FONTHEIGHT, DBOGUI_STACKNUM_FONTATTR)
    m_pstbStackCount.SetEffectMode(DBOGUI_STACKNUM_FONTEFFECTMODE)
    m_pstbStackCount.SetText(nValue)
    m_pstbStackCount.Enable(False)

    return True

def DeleteStackNumber(self) -> None:
    if m_pstbStackCount:
        NTL_DELETE(m_pstbStackCount)

def SetResult(self, pOptionSet, byBoxCount) -> None:
    # failed. error message is shown by the packet handler and the kit is not consumed
    if pOptionSet == None:
        CheckReady()
        return

    GetAlarmManager().AlarmMessage("DST_ITEM_OPTION_RESTRUCTURE_COMPLETE")

    # set before item bonus. the item still holds its old options here, the inventory is updated after this event
    SetItemCurrentStats()

    # set after item bonus
    SetOptionRows(m_pstbAfterOptionName, m_pstbAfterOptionValue, pOptionSet)

    # remove the kit item
    if byBoxCount == 0:
        DeleteBoxItem()
    else:
        CreateStackNumber(byBoxCount)

    CheckReady()

def ShowArrows(self, bShow) -> None:
    # the arrows are only seen during the process, they start invisible and blink one after another
    for i in range(0, NUM_ARROW):
        m_ppnlArrow[i].SetAlpha(0)
        m_ppnlArrow[i].Show(bShow)

def UpdateProcessEffect(self, fElapsed) -> None:
    if m_eState != STATE_PROCESS:
        return

    m_fEffectTime += fElapsed

    # the next state puts the item, its options and the arrows back at rest
    if m_fEffectTime >= OPTION_RESTRUCTURE_PROCESS_TIME:
        SendPacket()
        return

    SetBeforeAlpha(GetBlinkAlpha(m_fEffectTime, OPTION_RESTRUCTURE_SLOT_BLINK), GetBlinkAlpha(m_fEffectTime, OPTION_RESTRUCTURE_OPTION_BLINK))

    # arrows fade in and back out instead
    nArrow = (m_fEffectTime / OPTION_RESTRUCTURE_ARROW_BLINK)

    for i in range(0, NUM_ARROW):
        m_ppnlArrow[i].SetAlpha(i == nArrow ? (255 - GetBlinkAlpha(m_fEffectTime, OPTION_RESTRUCTURE_ARROW_BLINK)) : 0)

def SetBeforeAlpha(self, bySlotAlpha, byOptionAlpha) -> None:
    m_surSlot[SLOT_ITEM].SetAlpha(bySlotAlpha)

    for i in range(0, ITEM_OPTION_MAX_COUNT):
        m_pstbBeforeOptionName[i].SetAlpha(byOptionAlpha)
        m_pstbBeforeOptionValue[i].SetAlpha(byOptionAlpha)

def SetItemSlot(self, hSerialID, eSrcplace, uiSrcSlotIdx, uiDestSlotIdx, bNeedToIconMoveEnd) -> "bool":
    if m_eState == STATE_PACKETWAIT or m_eState == STATE_PROCESS or m_eState == STATE_RESULT:
        GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_NOTIFY_CANNOT_CONTROL_STATE")
        return False

    pItem = CNtlSobItem(GetNtlSobManager().GetSobObject(hSerialID))
    NTL_ASSERT(pItem, "CItemOptionRestructureGui::SetItemSlot : pItem is must be present!")

    pItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())

    if eSrcplace == PLACE_ITEM_OPTIONRECONSTRUCTION:
        if uiSrcSlotIdx == uiDestSlotIdx:
            if bNeedToIconMoveEnd:
                GetIconMoveManager().IconMoveEnd()

            return True
    elif eSrcplace == PLACE_BAG:
        if m_eState == STATE_NONE or m_eState == STATE_READY:
            if uiDestSlotIdx == SLOT_ITEM:
                if not IsValidItem(pItemAttr, True):
                    return False

                SetItem(pItem)

                CheckReady()
            elif uiDestSlotIdx == SLOT_BOX:
                if not IsValidBoxItem(pItemAttr, True):
                    return False

                SetBoxItem(pItemAttr.GetStackNum(), pItem)

                CheckReady()
            else:
                # something wrong
                return False

            # disable item
            CDboEventGenerator.DialogEvent(DIALOGEVENT_BEGIN_ITEM_IN_OPTIONRECONSTRUCTION, PLACE_ITEM_OPTIONRECONSTRUCTION, PLACE_BAG, pItem.GetParentItemSlotIdx(), pItem.GetItemSlotIdx())
    else:
        return False

    # 아이콘 무브 완료
    if bNeedToIconMoveEnd:
        GetIconMoveManager().IconMoveEnd()

    return True

def UpdateSlotIcon(self) -> None:
    if m_pBoxItem:
        pAttr = CNtlSobItemAttr(m_pBoxItem.GetSobAttr())
        CreateStackNumber(pAttr.GetStackNum())

def SetItem(self, pItem) -> None:
    if not pItem:
        NTL_ASSERTFAIL("CItemOptionRestructureGui::SetItem : CNtlSobItem null")
        return

    if m_pItem:
        DeleteItem(True)

    m_pItem = pItem
    m_surSlot[SLOT_ITEM].SetTexture((gui.CTexture*)pItem.GetIcon().GetImage())

    SetItemCurrentStats()

    if m_pBoxItem:
        pItemAttr = CNtlSobItemAttr(m_pBoxItem.GetSobAttr())

        pItemTbl = pItemAttr.GetItemTbl()

        EnableSelectOption(pItemTbl.tblidx == 11120093 ? True : False)  #11120093 = special equipment box that allow us to select options

def SetBoxItem(self, nStackCount, pItem) -> None:
    if not pItem:
        NTL_ASSERTFAIL("CItemOptionRestructureGui::SetBoxItem : CNtlSobItem null")
        return

    if m_pBoxItem:
        DeleteBoxItem(True)

    m_pBoxItem = pItem
    m_nBoxStackNum = nStackCount
    m_surSlot[SLOT_BOX].SetTexture((gui.CTexture*)pItem.GetIcon().GetImage())
    CreateStackNumber(nStackCount)

    pItemAttr = CNtlSobItemAttr(m_pBoxItem.GetSobAttr())

    pItemTbl = pItemAttr.GetItemTbl()

    EnableSelectOption(pItemTbl.tblidx == 11120093 ? True : False)  #11120093 = special equipment box that allow us to select options

def DeleteItem(self, bReplace) -> None:
    if m_pItem:
        ClearOptionRows(m_pstbBeforeOptionName, m_pstbBeforeOptionValue)
        ClearOptionRows(m_pstbAfterOptionName, m_pstbAfterOptionValue)

        CDboEventGenerator.DialogEvent(DIALOGEVENT_END_ITEM_IN_OPTIONRECONSTRUCTION, PLACE_ITEM_OPTIONRECONSTRUCTION, PLACE_BAG, m_pItem.GetParentItemSlotIdx(), m_pItem.GetItemSlotIdx())

        m_pItem = None
        m_surSlot[SLOT_ITEM].SetTexture((gui.CTexture*)None)

        if bReplace == False:
            EnableSelectOption(False)
            SetState(STATE_NONE)

def DeleteBoxItem(self, bReplace) -> None:
    if m_pBoxItem:
        CDboEventGenerator.DialogEvent(DIALOGEVENT_END_ITEM_IN_OPTIONRECONSTRUCTION, PLACE_ITEM_OPTIONRECONSTRUCTION, PLACE_BAG, m_pBoxItem.GetParentItemSlotIdx(), m_pBoxItem.GetItemSlotIdx())

        m_pBoxItem = None
        m_surSlot[SLOT_BOX].SetTexture((gui.CTexture*)None)

        if bReplace == False:
            EnableSelectOption(False)
            DeleteStackNumber()
            SetState(STATE_NONE)

def CheckReady(self) -> None:
    if m_pItem and m_pBoxItem:
        if m_bCanSelectOption == False or m_bCanSelectOption == True and m_wOptionIndex != INVALID_WORD:
            SetState(STATE_READY)
            return

    SetState(STATE_NONE)

def SetState(self, eState) -> None:
    m_pbtnClose.ClickEnable(True)
    m_pbtnCloseWide.ClickEnable(True)
    m_pbtnRestructure.ClickEnable(False)
    m_pcbbSelectOption.Enable(m_bCanSelectOption and m_pItem)

    DisableSlot(False)

    if eState != STATE_PROCESS:
        SetBeforeAlpha(255, 255)
        ShowArrows(False)

    match eState:
        case STATE_NONE:
            if GetIconMoveManager().IsActive():
                ShowIconDestination(True)
        break
        case STATE_READY:
            if m_pBoxItem == None:
                SetState(STATE_NONE)
                return

            m_pbtnRestructure.ClickEnable(True)
        break
        case STATE_PROCESS:  # play the process effect, request is sent once it is done (see UpdateProcessEffect)
            # slots are not greyed out, input is blocked by the state
            m_pcbbSelectOption.Enable(False)

            # Exit button disabled !!!
            m_pbtnClose.ClickEnable(False)
            m_pbtnCloseWide.ClickEnable(False)

            m_fEffectTime = 0.0

            ShowArrows(True)

            # new roll: current list shows what the item has now (last result) and the new list is emptied
            SetItemCurrentStats()
            ClearOptionRows(m_pstbAfterOptionName, m_pstbAfterOptionValue)
        break
        case STATE_PACKETWAIT:  # effect is done, wait for the result
            m_pcbbSelectOption.Enable(False)

            # Exit button disabled !!!
            m_pbtnClose.ClickEnable(False)
            m_pbtnCloseWide.ClickEnable(False)
        break
        case STATE_RESULT:
            DisableSlot(True)
        break

    m_eState = eState

def ShowIconDestination(self, isPick) -> None:
    if isPick:
        if GetIconMoveManager().GetSrcPlace() == PLACE_BAG:
            if m_eState == STATE_PROCESS or m_eState == STATE_PACKETWAIT or m_eState == STATE_RESULT:
                return
            else:
                pSobItem = CNtlSobItem(GetNtlSobManager().GetSobObject(GetIconMoveManager().GetSrcSerial()))
                NTL_ASSERT(pSobItem, "CItemOptionRestructureGui::ShowIconDestination : pSobItem is must be present!")

                pSobItemAttr = CNtlSobItemAttr(pSobItem.GetSobAttr())
                NTL_ASSERT(pSobItemAttr, "CItemOptionRestructureGui::ShowIconDestination : pSobItemAttr is must be present!")

                if IsValidItem(pSobItemAttr):
                    if m_pItem == None:
                        m_anFocusEffect[SLOT_ITEM] = m_anFocusEffect[SLOT_ITEM] |= SLOT_FOCUS_CAN_MOVE
                elif IsValidBoxItem(pSobItemAttr):
                    if m_pBoxItem == None:
                        m_anFocusEffect[SLOT_BOX] = m_anFocusEffect[SLOT_BOX] |= SLOT_FOCUS_CAN_MOVE
        elif GetIconMoveManager().GetSrcPlace() == PLACE_ITEM_OPTIONRECONSTRUCTION:
            if m_eState == STATE_PROCESS or m_eState == STATE_PACKETWAIT or m_eState == STATE_RESULT:
                return
            else:
                pass  # TODO(snake): port the rest of this

    else:
        for i in range(0, NUM_SLOT):
            m_anFocusEffect[i] = m_anFocusEffect[i] & ~SLOT_FOCUS_CAN_MOVE

def DisableSlot(self, bDisable) -> None:
    for i in range(0, NUM_SLOT):
        m_asurDisableSlot[i].Show(bDisable)

def IsItem(self, pItemAttr) -> "bool":
    if pItemAttr.IsNeedToIdentify():
        return False

    pData = pItemAttr.GetItemTbl()

    if not pData:
        return False

    if CanChangeOption(pData.byEquip_Type, pItemAttr.GetRank(), pItemAttr.GetRestrictState(), pData.byNeed_Min_Level) == False:
        return False

    return True

def IsBoxItem(self, pItemAttr) -> "bool":
    if pItemAttr.IsNeedToIdentify():
        return False

    pData = pItemAttr.GetItemTbl()

    if not pData:
        return False

    if pData.byItem_Type == ITEM_TYPE_CHANGE_OPTION_KIT:
        return True

    return False

def IsValidItem(self, pItemAttr, bSendError) -> "bool":
    if not IsItem(pItemAttr):
        if bSendError:
            GetAlarmManager().AlarmMessage("DST_ITEM_OPTION_RESTRUCTURE_CANNOT_RESTRUCTURE")

        return False

    return True

def IsValidBoxItem(self, pItemAttr, bSendError) -> "bool":
    if not IsBoxItem(pItemAttr):
        if bSendError:
            GetAlarmManager().AlarmMessage("DST_ITEM_OPTION_RESTRUCTURE_CANNOT_MOVE")

        return False

    return True

def IsValidIconPickup(self, nClickIdx) -> "bool":
    if m_eState == STATE_PROCESS or m_eState == STATE_PACKETWAIT or m_eState == STATE_RESULT:
        GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_NOTIFY_CANNOT_CONTROL_STATE")
        return False

    return True

def IsValidRightBtnProc(self, nClickIdx) -> "bool":
    if m_eState == STATE_PROCESS or m_eState == STATE_PACKETWAIT or m_eState == STATE_RESULT:
        GetAlarmManager().AlarmMessage("DST_ITEMUPGRADE_NOTIFY_CANNOT_CONTROL_STATE")
        return False

    return True

def SendPacket(self) -> None:
    if m_pItem == None or m_pBoxItem == None:
        CheckReady()
        return

    byItemPlace = m_pItem.GetParentItemSlotIdx() + CONTAINER_TYPE_BAG1
    byItemPos = m_pItem.GetItemSlotIdx()

    byBoxPlace = m_pBoxItem.GetParentItemSlotIdx() + CONTAINER_TYPE_BAG1
    byBoxPos = m_pBoxItem.GetItemSlotIdx()

    GetDboGlobal().GetGamePacketGenerator().SendItemChangeOptionReq(byItemPlace, byItemPos, byBoxPlace, byBoxPos, m_wOptionIndex)

    SetState(STATE_PACKETWAIT)


def OnPaint(self) -> None:
    if m_pItem:
        m_surSlot[SLOT_ITEM].Render()

    if m_pBoxItem:
        m_surSlot[SLOT_BOX].Render()

    for i in range(0, NUM_SLOT):
        if m_anFocusEffect[i]:
            m_asurFocus[i].Render()

        m_asurDisableSlot[i].Render()

def OnMouseUp(self, key) -> None:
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
                case SLOT_ITEM:
                    DeleteItem()
                break
                case SLOT_BOX:
                    DeleteBoxItem()
                break

                case _:
                    break

        m_nRSelectedSlotIdx = -1

def OnMove(self, nXPos, nYPos) -> None:
    rtItemScreen = m_ppnlTargetItemSlot.GetScreenRect()

    m_surSlot[SLOT_ITEM].SetPosition(rtItemScreen.left, rtItemScreen.top)
    m_asurFocus[SLOT_ITEM].SetPosition(rtItemScreen.left, rtItemScreen.top)
    m_asurDisableSlot[SLOT_ITEM].SetPosition(rtItemScreen.left, rtItemScreen.top)

    rtBoxItemScreen = m_ppnlOptionKitItemSlot.GetScreenRect()

    m_surSlot[SLOT_BOX].SetPosition(rtBoxItemScreen.left, rtBoxItemScreen.top)
    m_asurFocus[SLOT_BOX].SetPosition(rtBoxItemScreen.left, rtBoxItemScreen.top)
    m_asurDisableSlot[SLOT_BOX].SetPosition(rtBoxItemScreen.left, rtBoxItemScreen.top)

def OnItemIconMouseEnter(self, pComponent) -> None:
    rtScreen = m_ppnlTargetItemSlot.GetScreenRect()

    if m_pItem:
        GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_ITEM, rtScreen.left, rtScreen.top, m_pItem, DIALOG_ITEM_OPTIONRESTRUCTURE)
    else:
        GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_JUST_WTEXT, rtScreen.left, rtScreen.top, GetDisplayStringManager().GetString("DST_RESTRUCTURE_ITEM_EMPTY_TOOLTIP"), DIALOG_ITEM_OPTIONRESTRUCTURE)

    m_anFocusEffect[SLOT_ITEM] = m_anFocusEffect[SLOT_ITEM] | SLOT_FOCUS

def OnItemIconMouseLeave(self, pComponent) -> None:
    if GetInfoWndManager().GetRequestGui() == DIALOG_ITEM_OPTIONRESTRUCTURE:
        GetInfoWndManager().ShowInfoWindow(False)

        m_anFocusEffect[SLOT_ITEM] = m_anFocusEffect[SLOT_ITEM] & ~SLOT_FOCUS

def OnItemIconMouseDown(self, key) -> None:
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
                if m_pItem:
                    m_nRSelectedSlotIdx = SLOT_ITEM

    m_pThis.CaptureMouse()

    if m_nLSelectedSlotIdx >= 0 and m_nRSelectedSlotIdx >= 0:
        m_nLSelectedSlotIdx = -1
        m_nRSelectedSlotIdx = -1
        m_pThis.ReleaseMouse()

def OnBoxItemIconMouseEnter(self, pComponent) -> None:
    rtScreen = m_ppnlOptionKitItemSlot.GetScreenRect()

    if m_pBoxItem:
        GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_ITEM, rtScreen.left, rtScreen.top, m_pBoxItem, DIALOG_ITEM_OPTIONRESTRUCTURE)
    else:
        GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_JUST_WTEXT, rtScreen.left, rtScreen.top, GetDisplayStringManager().GetString("DST_OPTION_KIT_ITEM_EMPTY_TOOLTIP"), DIALOG_ITEM_OPTIONRESTRUCTURE)

    m_anFocusEffect[SLOT_BOX] = m_anFocusEffect[SLOT_BOX] | SLOT_FOCUS

def OnBoxItemIconMouseLeave(self, pComponent) -> None:
    if GetInfoWndManager().GetRequestGui() == DIALOG_ITEM_OPTIONRESTRUCTURE:
        GetInfoWndManager().ShowInfoWindow(False)

        m_anFocusEffect[SLOT_BOX] = m_anFocusEffect[SLOT_BOX] & ~SLOT_FOCUS

def OnBoxItemIconMouseDown(self, key) -> None:
    if m_asurDisableSlot[SLOT_BOX].IsShow():
        return

    if key.m_nID == UD_LEFT_BUTTON:
        if GetIconMoveManager().IsActive():
            m_nLSelectedSlotIdx = SLOT_BOX
        else:
            if IsValidIconPickup(SLOT_BOX):
                m_nLSelectedSlotIdx = SLOT_BOX
    elif key.m_nID == UD_RIGHT_BUTTON:
        if not GetIconMoveManager().IsActive():
            if IsValidRightBtnProc(SLOT_BOX):
                if m_pBoxItem:
                    m_nRSelectedSlotIdx = SLOT_BOX

    m_pThis.CaptureMouse()

    if m_nLSelectedSlotIdx >= 0 and m_nRSelectedSlotIdx >= 0:
        m_nLSelectedSlotIdx = -1
        m_nRSelectedSlotIdx = -1
        m_pThis.ReleaseMouse()

def OnClickedBtnClose(self, pComponent) -> None:
    if m_eState == STATE_PACKETWAIT:
        return

    GetDialogManager().CloseDialog(DIALOG_ITEM_OPTIONRESTRUCTURE)

def OnClickedBtnBuy(self, pComponent) -> None:
    if GetDialogManager().IsOpenDialog(DIALOG_HLSHOP) == False:
        GetDboGlobal().GetGamePacketGenerator().SendCashItemHLShopStartReq()

def OnClickedBtnRestructure(self, pComponent) -> None:
    GetAlarmManager().AlarmMessage("DST_ITEM_OPTION_RESTRUCTURE_CONFIRM_MESSAGE")

def OnClickedBtnCloseWide(self, pComponent) -> None:
    if m_eState == STATE_PACKETWAIT:
        return

    GetDialogManager().CloseDialog(DIALOG_ITEM_OPTIONRESTRUCTURE)

def OnSelectedOption(self, nSelectIndex) -> None:
    if m_eState != STATE_NONE and m_eState != STATE_READY:
        return

    pItemEnchantTable = API_GetTableContainer().GetItemEnchantTable()

    enchantIdx = m_pcbbSelectOption.GetItemData(nSelectIndex)

    pItemEnchantData = sITEM_ENCHANT_TBLDAT(pItemEnchantTable.FindData(enchantIdx))
    if pItemEnchantData:
        m_wOptionIndex = enchantIdx

        wstrName = API_GetTableContainer().GetTextAllTable().GetSystemEffectTbl().GetText((pItemEnchantData.seTblidx * 100) + 1)

        # preview the selected option in the after column
        ClearOptionRows(m_pstbAfterOptionName, m_pstbAfterOptionValue)

        m_pstbAfterOptionName[0].SetTextColor(INFOCOLOR_9)
        m_pstbAfterOptionName[0].SetText(wstrName.c_str())
        m_bAfterIsPreview = True

        if m_wOptionIndex != INVALID_WORD:
            CheckReady()

# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DwcChallengeGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/DwcChallengeGui.cpp` (749 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DwcChallengeGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from DwcMissionTable import *  # noqa: F403 (it is fine)
from DwcTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DwcHeroInfoGui import *  # noqa: F403 (it is fine)
from DwcScenarioInfoGui import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)

# tw card grid inside pnlCardList
dDWC_CARD_COLUMN = 7
dDWC_CARD_VISIBLE_ROW = 3
dDWC_CARD_MARGIN_X = 18
dDWC_CARD_GAP_X = 85
dDWC_CARD_GAP_Y = 139
dDWC_CARD_WHEEL_STEP = 18

# tw CDwcCard layout
dDWC_CARD_BUTTON_WIDTH = 81
dDWC_CARD_BUTTON_HEIGHT = 106
dDWC_CARD_IMAGE_INSET = 3
dDWC_CARD_NUMBER_WIDTH = 75
dDWC_CARD_NUMBER_HEIGHT = 15
dDWC_CARD_BUTTON_OFFSET_X = -3 ///< the button from the number box
dDWC_CARD_STAMP_OFFSET_X = -8 ///< the lock / clear stamp from the number box
dDWC_CARD_STAMP_WIDTH = 80
dDWC_CARD_STAMP_HEIGHT = 44
dDWC_CARD_GRADE_X = 4
dDWC_CARD_GRADE_Y = 85
dDWC_CARD_GRADE_WIDTH = 73
dDWC_CARD_GRADE_HEIGHT = 13
dDWC_CARD_GAGE_BG_X = 8
dDWC_CARD_GAGE_BG_Y = 85
dDWC_CARD_GAGE_BG_WIDTH = 65
dDWC_CARD_GAGE_BG_HEIGHT = 11
dDWC_CARD_GAGE_X = 2
dDWC_CARD_GAGE_Y = 1
dDWC_CARD_GAGE_WIDTH = 61
dDWC_CARD_GAGE_HEIGHT = 9

dDWC_CARD_NUMBER_COLOR = RGB(210, 210, 210)
dDWC_SCENARIO_LOCK_COLOR = RGB(183, 191, 195)

s_apcSmallGrade = [ "srfSmallNormal", "srfSmallSuperior", "srfSmallExcellent", "srfSmallRare", "srfSmallLegendary" ]


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    m_pstbTitle = None
    m_pstbDwcTitle = None
    m_pstbText = None
    m_pstbDwcPointName = None
    m_pstbDwcPoint = None
    m_pbtnClose = None
    m_ppnlCardList = None
    m_pscbScroll = None
    m_pcbbScenario = None
    m_pcbbGrade = None
    m_pcbbState = None
    m_iListTop = 0

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION("CDwcChallengeGui::Create")

    if not CNtlPLGui.Create("gui\\DWC.rsr", "gui\\DWC.srf", "gui\\DWC_Main.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_DEFAULT)

    m_pstbTitle = (gui.CStaticBox*)GetComponent("stbTitle")
    m_pstbTitle.SetText(GetDisplayStringManager().GetString("DST_DWC_MAIN_TITLE"))

    m_pbtnClose = (gui.CButton*)GetComponent("btnClose")
    m_slotClickClose = m_pbtnClose.SigClicked().Connect(self, CDwcChallengeGui.OnClickClose)

    m_pstbDwcTitle = (gui.CStaticBox*)GetComponent("stbDwcTitle")
    m_pstbText = (gui.CStaticBox*)GetComponent("stbText")

    m_pstbDwcPointName = (gui.CStaticBox*)GetComponent("stbDwcPointName")
    m_pstbDwcPointName.SetText(GetDisplayStringManager().GetString("DST_DWC_CARDCOUNT"))
    m_pstbDwcPointName.SetToolTip(str(GetDisplayStringManager().GetString("DST_DWC_CLEAR_CARD_TOOLTIP")))
    m_pstbDwcPoint = (gui.CStaticBox*)GetComponent("stbDwcPoint")
    m_pstbDwcPoint.SetToolTip(str(GetDisplayStringManager().GetString("DST_DWC_CLEAR_CARD_TOOLTIP")))

    m_ppnlCardList = (gui.CPanel*)GetComponent("pnlCardList")
    m_iListTop = m_ppnlCardList.GetPosition().top

    # tw: the cards are cut to pnlCardClipping, every card component clips as well
    m_ppnlCardList.SetClippingMode(True)

    m_pscbScroll = (gui.CScrollBar*)GetComponent("scbScroll")
    m_slotScrollChanged = m_pscbScroll.SigValueChanged().Connect(self, CDwcChallengeGui.OnScrollChanged)
    m_slotScrollMoved = m_pscbScroll.SigSliderMoved().Connect(self, CDwcChallengeGui.OnScrollChanged)

    # tw: the frm only names the top left piece of the drop down lists
    m_pcbbScenario = (gui.CComboBox*)GetComponent("cbbDwcScenario")
    AddComboListSurface(m_pcbbScenario, "srfScenarioCombo")
    m_pcbbScenario.AddItem(GetDisplayStringManager().GetString("DST_DWC_SCENARIO_LIST"), INVALID_TBLIDX)
    m_pcbbScenario.SelectItem(0)
    m_pcbbScenario.SetToolTip(str(GetDisplayStringManager().GetString("DST_DWC_SCENARIO_TOOLTIP")))
    m_pcbbScenario.GetButton().SetToolTip(str(GetDisplayStringManager().GetString("DST_DWC_SCENARIO_TOOLTIP")))
    m_slotSelectScenario = m_pcbbScenario.SigSelected().Connect(self, CDwcChallengeGui.OnSelectScenario)

    m_pcbbGrade = (gui.CComboBox*)GetComponent("cbbDwcGrade")
    AddComboListSurface(m_pcbbGrade, "srfGradeCombo")
    m_pcbbGrade.AddItem(GetDisplayStringManager().GetString("DST_DWC_CARD_GRADE_00"), INVALID_DWC_REWARD_GRADE)
    m_pcbbGrade.AddItem(GetDisplayStringManager().GetString("DST_DWC_CARD_GRADE_01"), DWC_REWARD_GRADE_NORMAL)
    m_pcbbGrade.AddItem(GetDisplayStringManager().GetString("DST_DWC_CARD_GRADE_02"), DWC_REWARD_GRADE_SUPERIOR)
    m_pcbbGrade.AddItem(GetDisplayStringManager().GetString("DST_DWC_CARD_GRADE_03"), DWC_REWARD_GRADE_EXCELLENT)
    m_pcbbGrade.AddItem(GetDisplayStringManager().GetString("DST_DWC_CARD_GRADE_04"), DWC_REWARD_GRADE_RARE)
    m_pcbbGrade.AddItem(GetDisplayStringManager().GetString("DST_DWC_CARD_GRADE_05"), DWC_REWARD_GRADE_LEGENDARY)
    m_pcbbGrade.SelectItem(0)
    m_pcbbGrade.SetToolTip(str(GetDisplayStringManager().GetString("DST_DWC_GRADE_TOOLTIP")))
    m_pcbbGrade.GetButton().SetToolTip(str(GetDisplayStringManager().GetString("DST_DWC_GRADE_TOOLTIP")))
    m_slotSelectGrade = m_pcbbGrade.SigSelected().Connect(self, CDwcChallengeGui.OnSelectFilter)

    m_pcbbState = (gui.CComboBox*)GetComponent("cbbDwcState")
    AddComboListSurface(m_pcbbState, "srfGradeCombo")
    m_pcbbState.AddItem(GetDisplayStringManager().GetString("DST_LOBBY_STATE"), NUM_CARD_STATE)
    m_pcbbState.AddItem(GetDisplayStringManager().GetString("DST_DWC_STATE_LOCK"), CARD_STATE_LOCK)
    m_pcbbState.AddItem(GetDisplayStringManager().GetString("DST_DWC_STATE_OPEN"), CARD_STATE_OPEN)
    m_pcbbState.AddItem(GetDisplayStringManager().GetString("DST_DWC_STATE_PLAY"), CARD_STATE_PLAY)
    m_pcbbState.AddItem(GetDisplayStringManager().GetString("DST_DWC_STATE_CLEAR"), CARD_STATE_CLEAR)
    m_pcbbState.SelectItem(0)
    m_pcbbState.SetToolTip(str(GetDisplayStringManager().GetString("DST_DWC_STATE_TOOLTIP")))
    m_pcbbState.GetButton().SetToolTip(str(GetDisplayStringManager().GetString("DST_DWC_STATE_TOOLTIP")))
    m_slotSelectState = m_pcbbState.SigSelected().Connect(self, CDwcChallengeGui.OnSelectFilter)

    m_slotMouseWheel = GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Connect(self, CDwcChallengeGui.OnMouseWheel)

    CreateCards()

    LinkMsg(g_EventDwcNotify)

    Show(False)

    NTL_RETURN(True)

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION("CDwcChallengeGui::Destroy")

    UnLinkMsg(g_EventDwcNotify)

    DestroyCards()

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        # tw: the window asks for the card progress every time it opens
        GetDboGlobal().GetGamePacketGenerator().SendDwcScenarioInfoReq()

        RefreshScenarioList()
        Refresh()

        # tw: the challenge open, the side icon has done its job
        CDboEventGenerator.DwcNotify(DWC_EVENT_CHALLENGE_OPEN)
    else:
        # tw: the details close with the challenge
        if GetDialogManager().IsOpenDialog(DIALOG_DWC_HEROINFO):
            GetDialogManager().CloseDialog(DIALOG_DWC_HEROINFO)

        if GetDialogManager().IsOpenDialog(DIALOG_DWC_SCENARIO_INFO):
            GetDialogManager().CloseDialog(DIALOG_DWC_SCENARIO_INFO)

        if GetInfoWndManager().GetRequestGui() == DIALOG_DWC_CHALLENGE:
            GetInfoWndManager().ShowInfoWindow(False)

    Show(bOpen)
    return True

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventDwcNotify:
        pData = SDboEventDwcNotify(msg.pData)
        if pData.byType != DWC_EVENT_SCENARIO_INFO and pData.byType != DWC_EVENT_ACHIEVEMENT:
            return

        if not IsShow():
            return

        RefreshScenarioList()
        Refresh()

def CreateCards(self, arg1) -> "VOID":
    pDwcTable = API_GetTableContainer().GetDwcTable()
    pMissionTable = API_GetTableContainer().GetDwcMissionTable()

    for e in :TABLEIT it = pDwcTable.Begin(); it != pDwcTable.End(); it += 1:
        pDwcTbldat = sDWC_TBLDAT(it.second)
        if pDwcTbldat.tblNameIndex == INVALID_TBLIDX:
            continue

        for i in range(0, MAX_DWC_MISSION_COUNT_PER_SCENARIO):
            pMissionTbldat = sDWCMISSION_TBLDAT(pMissionTable.FindData(pDwcTbldat.aMissionTblidx[i]))
            if pMissionTbldat == None:
                continue

            for byGrade in range(0, MAX_DWC_REWARD_GRADE_COUNT):
                if pMissionTbldat.asReward[byGrade].cardNameTblidx == INVALID_TBLIDX:
                    continue

                m_vecCard.push_back(CreateCard(pDwcTbldat, i, pMissionTbldat, byGrade))

def CreateCard(self, pDwcTbldat, byMissionIndex, pMissionTbldat, byGrade) -> "CDwcChallengeGui.sCARD":
    pSurfaceManager = GetNtlGuiManager().GetSurfaceManager()

    pCard = NTL_NEW sCARD
    pCard.dwcTblidx = pDwcTbldat.tblidx
    pCard.pMissionTbldat = pMissionTbldat
    pCard.byMissionIndex = byMissionIndex
    pCard.byGrade = byGrade
    pCard.byState = NUM_CARD_STATE
    pCard.wClearCount = 0
    pCard.byRequireCount = pMissionTbldat.asReward[byGrade].byRequireCount
    pCard.pTexture = None

    rect: "CRectangle" = None

    rect.SetRectWH(0, 0, dDWC_CARD_BUTTON_WIDTH, dDWC_CARD_BUTTON_HEIGHT)
    pCard.pbtnCard = NTL_NEW gui.CButton(rect, m_ppnlCardList, pSurfaceManager)
    pCard.slotMouseEnter = pCard.pbtnCard.SigMouseEnter().Connect(self, CDwcChallengeGui.OnMouseEnterCard)
    pCard.slotMouseLeave = pCard.pbtnCard.SigMouseLeave().Connect(self, CDwcChallengeGui.OnMouseLeaveCard)
    pCard.slotClicked = pCard.pbtnCard.SigClicked().Connect(self, CDwcChallengeGui.OnClickCard)
    pCard.uiNumber = 0

    rect.SetRectWH(0, 0, dDWC_CARD_NUMBER_WIDTH, dDWC_CARD_NUMBER_HEIGHT)
    pCard.pstbNumber = NTL_NEW gui.CStaticBox(rect, m_ppnlCardList, pSurfaceManager, COMP_TEXT_CENTER)
    pCard.pstbNumber.AddSurface(pSurfaceManager.GetSurface("DWC.srf", "srfNumberBg"))
    pCard.pstbNumber.CreateFontStd(DEFAULT_FONT, 80, DEFAULT_FONT_ATTR)
    pCard.pstbNumber.SetTextColor(dDWC_CARD_NUMBER_COLOR)
    pCard.pstbNumber.Enable(False)

    rect.SetRectWH(0, 0, dDWC_CARD_STAMP_WIDTH, dDWC_CARD_STAMP_HEIGHT)
    pCard.ppnlStamp = NTL_NEW gui.CPanel(rect, m_ppnlCardList, pSurfaceManager)
    pCard.ppnlStamp.Enable(False)

    rect.SetRectWH(dDWC_CARD_GAGE_BG_X, dDWC_CARD_GAGE_BG_Y, dDWC_CARD_GAGE_BG_WIDTH, dDWC_CARD_GAGE_BG_HEIGHT)
    pCard.ppnlGageBg = NTL_NEW gui.CPanel(rect, pCard.pbtnCard, pSurfaceManager, pSurfaceManager.GetSurface("DWC.srf", "srfCardGageBg"))
    pCard.ppnlGageBg.Enable(False)

    rect.SetRectWH(dDWC_CARD_GAGE_X, dDWC_CARD_GAGE_Y, dDWC_CARD_GAGE_WIDTH, dDWC_CARD_GAGE_HEIGHT)
    pCard.ppnlGage = NTL_NEW gui.CPanel(rect, pCard.ppnlGageBg, pSurfaceManager, pSurfaceManager.GetSurface("DWC.srf", "srfCardGage"))
    pCard.ppnlGage.Enable(False)

    pCard.pstbProgress = NTL_NEW gui.CStaticBox(rect, pCard.ppnlGageBg, pSurfaceManager, COMP_TEXT_CENTER | COMP_TEXT_VERTICAL_CENTER)
    pCard.pstbProgress.CreateFontStd("detail", 75, DEFAULT_FONT_ATTR)
    pCard.pstbProgress.SetTextColor(RGB(255, 255, 255))
    pCard.pstbProgress.Enable(False)

    rect.SetRectWH(dDWC_CARD_GRADE_X, dDWC_CARD_GRADE_Y, dDWC_CARD_GRADE_WIDTH, dDWC_CARD_GRADE_HEIGHT)
    pCard.ppnlGrade = NTL_NEW gui.CPanel(rect, pCard.pbtnCard, pSurfaceManager)
    pCard.ppnlGrade.Enable(False)

    # cut to the visible part of the list
    pCard.pbtnCard.SetClippingMode(True)
    pCard.pstbNumber.SetClippingMode(True)
    pCard.ppnlStamp.SetClippingMode(True)
    pCard.ppnlGageBg.SetClippingMode(True)
    pCard.ppnlGage.SetClippingMode(True)
    pCard.pstbProgress.SetClippingMode(True)
    pCard.ppnlGrade.SetClippingMode(True)

    SetCardState(pCard, CARD_STATE_LOCK)

    return pCard

def DestroyCards(self, arg1) -> "VOID":
    for d in :vector<sCARD*>.iterator it = m_vecCard.begin(); it != m_vecCard.end(); it += 1:
        pCard = *it

        if pCard.pTexture:
            Logic_DeleteTexture(pCard.pTexture)

        NTL_DELETE(pCard.pstbProgress)
        NTL_DELETE(pCard.ppnlGage)
        NTL_DELETE(pCard.ppnlGageBg)
        NTL_DELETE(pCard.ppnlGrade)
        NTL_DELETE(pCard.pbtnCard)
        NTL_DELETE(pCard.pstbNumber)
        NTL_DELETE(pCard.ppnlStamp)
        NTL_DELETE(pCard)

    m_vecCard.clear()

def AddComboListSurface(self, pComboBox, pcPrefix) -> "VOID":
    # the 9 pieces of the list background, the frm gives the top left one
    s_apcPiece = [ "CT", "RT", "LC", "CC", "RC", "LB", "CB", "RB" ]

    for i in range(0, len(s_apcPiece) / len(s_apcPiece[0])):
        strSurface = pcPrefix
        strSurface += s_apcPiece[i]

        pComboBox.GetListBox().AddSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("DWC.srf", strSurface))

def RefreshScenarioList(self, arg1) -> "VOID":
    nSelected = m_pcbbScenario.GetSelectedItemIndex()
    dwSelected = nSelected >= 0 ? m_pcbbScenario.GetSelectedItemData() : INVALID_TBLIDX

    m_pcbbScenario.ClearAllItems()
    m_pcbbScenario.AddItem(GetDisplayStringManager().GetString("DST_DWC_SCENARIO_LIST"), INVALID_TBLIDX)

    pDwcTable = API_GetTableContainer().GetDwcTable()
    pTextTable = API_GetTableContainer().GetTextAllTable().GetDWCTbl()

    nSelect = 0

    for e in :TABLEIT it = pDwcTable.Begin(); it != pDwcTable.End(); it += 1:
        pDwcTbldat = sDWC_TBLDAT(it.second)
        if pDwcTbldat.tblNameIndex == INVALID_TBLIDX or pDwcTbldat.aMissionTblidx[0] == INVALID_TBLIDX:
            continue

        # tw: an open scenario gets DST_DWC_SCENARIO_CLEAR, a closed one DST_DWC_SCENARIO_LOCK
        wstrName = pTextTable ? pTextTable.GetText(pDwcTbldat.tblNameIndex) : L""
        wstrName += GetDisplayStringManager().GetString(Logic_IsDwcEnterable(pDwcTbldat) ? "DST_DWC_SCENARIO_CLEAR" : "DST_DWC_SCENARIO_LOCK")

        nIndex = m_pcbbScenario.AddItem(wstrName.c_str(), pDwcTbldat.tblidx)
        if pDwcTbldat.tblidx == dwSelected:
            nSelect = nIndex

    m_pcbbScenario.SelectItem(nSelect)

def RefreshCardState(self, arg1) -> "VOID":
    pDwcTable = API_GetTableContainer().GetDwcTable()
    pDwcInfo = GetNtlSLGlobal().GetDwcInfo()

    for d in :vector<sCARD*>.iterator it = m_vecCard.begin(); it != m_vecCard.end(); it += 1:
        pCard = *it

        pScenario = pDwcInfo.FindScenario(pCard.dwcTblidx)
        byHeldGrade = pScenario ? pScenario.asMission[pCard.byMissionIndex].byRewardGrade : INVALID_DWC_REWARD_GRADE
        pCard.wClearCount = pScenario ? pScenario.asMission[pCard.byMissionIndex].wClearCount : 0

        byState = CARD_STATE_LOCK

        if byHeldGrade != INVALID_DWC_REWARD_GRADE:
            # tw SetMission: the lower grades are cleared, the held one is played (no clear stamp), the next one is open
            if pCard.byGrade < byHeldGrade:
                byState = CARD_STATE_CLEAR
            elif pCard.byGrade == byHeldGrade:
                byState = CARD_STATE_PLAY
            elif pCard.byGrade == byHeldGrade + 1:
                byState = CARD_STATE_OPEN
        elif pCard.byGrade == DWC_REWARD_GRADE_NORMAL:
            # tw 0xD69370: the normal card of a mission without a card is open (gauge, no lock stamp)
            # once the scenario can be entered, level and admission conditions
            if Logic_IsDwcEnterable(sDWC_TBLDAT(pDwcTable.FindData(pCard.dwcTblidx))):
                byState = CARD_STATE_OPEN

        SetCardState(pCard, byState)

def SetCardState(self, pCard, byState) -> "VOID":
    pSurfaceManager = GetNtlGuiManager().GetSurfaceManager()

    bImageChange = (pCard.byState <= CARD_STATE_OPEN) != (byState <= CARD_STATE_OPEN) or pCard.byState == NUM_CARD_STATE
    pCard.byState = byState

    # tw: lock stamp, gauge, grade label and clear stamp per state
    pCard.ppnlStamp.ClearSurface()
    pCard.ppnlGrade.ClearSurface()

    match byState:
        case CARD_STATE_LOCK:
            pCard.ppnlStamp.AddSurface(pSurfaceManager.GetSurface("DWC.srf", "srfLock"))
            pCard.ppnlGageBg.Show(False)
        break
        case CARD_STATE_OPEN:
            pCard.ppnlGageBg.Show(True)

            iRequire = pCard.byRequireCount == INVALID_BYTE ? 0 : pCard.byRequireCount
            iClear = pCard.wClearCount

            awcProgress = [None] * 32  # was WCHAR[32]
            swprintf_s(awcProgress, 32, L"%03d / %03d", iClear, iRequire)
            pCard.pstbProgress.SetText(awcProgress)

            # the gauge surface is cut to the clear rate, a panel does not scale its surfaces
            fRate = iRequire > 0 ? (iClear < iRequire ? iClear : iRequire) / iRequire : 0.

            gage = pSurfaceManager.GetSurface("DWC.srf", "srfCardGage")
            iWidth = (gage.m_Original.rtRect.GetWidth() * fRate)

            gage.m_Original.rtRect.right = gage.m_Original.rtRect.left + iWidth
            gage.m_Original.UVs[2] = gage.m_Original.UVs[0] + (gage.m_Original.UVs[2] - gage.m_Original.UVs[0]) * fRate
            gage.m_SnapShot = gage.m_Original

            pCard.ppnlGage.ClearSurface()
            if iWidth > 0:
                pCard.ppnlGage.AddSurface(gage)
        break
        case CARD_STATE_PLAY:
            case CARD_STATE_CLEAR:
                pCard.ppnlGageBg.Show(False)
                pCard.ppnlGrade.AddSurface(pSurfaceManager.GetSurface("DWC.srf", s_apcSmallGrade[pCard.byGrade]))

                if byState == CARD_STATE_CLEAR:
                    pCard.ppnlStamp.AddSurface(pSurfaceManager.GetSurface("DWC.srf", "srfClear"))
        break

    if bImageChange:
        SetCardImage(pCard)

def SetCardImage(self, pCard) -> "VOID":
    pSurfaceManager = GetNtlGuiManager().GetSurfaceManager()
    pButton = pCard.pbtnCard

    pButton.GetSurfaceUp().clear()
    pButton.GetSurfaceDown().clear()
    pButton.GetSurfaceFocus().clear()
    pButton.GetSurfaceDisable().clear()

    if pCard.pTexture:
        Logic_DeleteTexture(pCard.pTexture)
        pCard.pTexture = None

    CRectangle rtImage(dDWC_CARD_IMAGE_INSET, dDWC_CARD_IMAGE_INSET, dDWC_CARD_BUTTON_WIDTH - dDWC_CARD_IMAGE_INSET, dDWC_CARD_BUTTON_HEIGHT - dDWC_CARD_IMAGE_INSET)

    # tw: a card not won yet is the grey silhouette, a won one the card texture
    surface: "gui.CSurface" = None
    if pCard.byState <= CARD_STATE_OPEN:
        surface = pSurfaceManager.GetSurface("DWC.srf", "srfSmallCard_D")
    else:
        strTexture = Logic_GetDwcCardTexture(pCard.pMissionTbldat, pCard.byGrade)
        pCard.pTexture = Logic_CreateTexture(strTexture.c_str(), TEXTYPE_NONE)
        surface.m_pTexture = pCard.pTexture

    surface.m_Original.rtRect = rtImage
    surface.m_SnapShot.rtRect = rtImage

    pButton.AddSurfaceUp(surface)
    pButton.AddSurfaceDown(surface)
    pButton.AddSurfaceDisabled(surface)
    pButton.AddSurfaceFocus(surface)

    # the legendary card has its own frame
    if pCard.byState > CARD_STATE_OPEN and pCard.byGrade == DWC_REWARD_GRADE_LEGENDARY:
        outline = pSurfaceManager.GetSurface("DWC.srf", "srfSmallOutLineLegendary")
        outline.m_Original.rtRect = rtImage
        outline.m_SnapShot.rtRect = rtImage

        pButton.AddSurfaceUp(outline)
        pButton.AddSurfaceDown(outline)
        pButton.AddSurfaceDisabled(outline)
        pButton.AddSurfaceFocus(outline)

    # the focus frame covers the whole button
    pButton.AddSurfaceFocus(pSurfaceManager.GetSurface("DWC.srf", "srfCarSelectImage"))

def LayoutCards(self, arg1) -> "VOID":
    nScenario = m_pcbbScenario.GetSelectedItemIndex()
    nGrade = m_pcbbGrade.GetSelectedItemIndex()
    nState = m_pcbbState.GetSelectedItemIndex()

    dwScenario = nScenario >= 0 ? m_pcbbScenario.GetSelectedItemData() : INVALID_TBLIDX
    dwGrade = nGrade >= 0 ? m_pcbbGrade.GetSelectedItemData() : INVALID_DWC_REWARD_GRADE
    dwState = nState >= 0 ? m_pcbbState.GetSelectedItemData() : NUM_CARD_STATE

    iShown = 0
    iObtained = 0

    for d in :vector<sCARD*>.iterator it = m_vecCard.begin(); it != m_vecCard.end(); it += 1:
        pCard = *it

        if pCard.byState == CARD_STATE_PLAY or pCard.byState == CARD_STATE_CLEAR:
            iObtained += 1

        bShow = (dwScenario == INVALID_TBLIDX or dwScenario == pCard.dwcTblidx)
        and (dwGrade == INVALID_DWC_REWARD_GRADE or dwGrade == pCard.byGrade)
        and (dwState == NUM_CARD_STATE or dwState == pCard.byState)

        pCard.pbtnCard.Show(bShow ? True : False)
        pCard.pstbNumber.Show(bShow ? True : False)
        pCard.ppnlStamp.Show(bShow ? True : False)

        if not bShow:
            continue

        # tw: 7 cards a row, the number box on top, the button and the stamp below it
        iX = dDWC_CARD_MARGIN_X + (iShown % dDWC_CARD_COLUMN) * dDWC_CARD_GAP_X
        iY = (iShown / dDWC_CARD_COLUMN) * dDWC_CARD_GAP_Y

        pCard.pstbNumber.SetPosition(iX, iY)
        pCard.pbtnCard.SetPosition(iX + dDWC_CARD_BUTTON_OFFSET_X, iY + dDWC_CARD_NUMBER_HEIGHT)
        pCard.ppnlStamp.SetPosition(iX + dDWC_CARD_STAMP_OFFSET_X, iY + dDWC_CARD_NUMBER_HEIGHT)

        iShown += 1
        pCard.pstbNumber.Format(L"No.%03d", iShown)
        pCard.uiNumber = iShown

    # tw: the list scrolls by pixel past 3 rows
    iRow = (iShown + dDWC_CARD_COLUMN - 1) / dDWC_CARD_COLUMN
    m_ppnlCardList.SetHeight(iRow * dDWC_CARD_GAP_Y)
    # SetHeight keeps the old clipping rect, a move recalculates it for the panel and every child
    m_ppnlCardList.SetPosition(m_ppnlCardList.GetPosition().left, m_iListTop + 1)
    m_ppnlCardList.SetPosition(m_ppnlCardList.GetPosition().left, m_iListTop)

    if iRow > dDWC_CARD_VISIBLE_ROW:
        m_pscbScroll.SetRange(0, (iRow - dDWC_CARD_VISIBLE_ROW) * dDWC_CARD_GAP_Y)
        m_pscbScroll.Show(True)
    else:
        m_pscbScroll.SetRange(0, 0)
        m_pscbScroll.Show(False)

    m_pscbScroll.SetValue(0, False)

    # tw: the selected scenario, the cards shown and the cards won of all
    m_pstbDwcTitle.SetText(m_pcbbScenario.GetSelectedItemText().c_str())
    m_pstbText.SetText(iShown)
    m_pstbDwcPoint.Format(L" %d / %d", iObtained, m_vecCard.size())

def Refresh(self, arg1) -> "VOID":
    RefreshCardState()
    LayoutCards()

def OnClickClose(self, pComponent) -> "VOID":
    GetDialogManager().CloseDialog(DIALOG_DWC_CHALLENGE)

def OnSelectFilter(self, nIndex) -> "VOID":
    LayoutCards()

def OnScrollChanged(self, iValue) -> "VOID":
    m_ppnlCardList.SetPosition(m_ppnlCardList.GetPosition().left, m_iListTop - iValue)

def OnMouseWheel(self, nFlag, sDelta, pos) -> "VOID":
    if not IsShow() or not m_pscbScroll.IsVisible():
        return

    if m_pThis.GetParent().GetChildComponentReverseAt(pos.x, pos.y) != m_pThis:
        return

    if m_pThis.PosInRect(pos.x, pos.y) != gui.CComponent.INRECT:
        return

    # tw: 18 pixels per wheel notch
    iValue = m_pscbScroll.GetValue() - sDelta * dDWC_CARD_WHEEL_STEP / GUI_MOUSE_WHEEL_DELTA
    if iValue < 0:
        iValue = 0
    elif iValue > m_pscbScroll.GetMaxValue():
        iValue = m_pscbScroll.GetMaxValue()

    m_pscbScroll.SetValue(iValue)

def OnMouseEnterCard(self, pComponent) -> "VOID":
    for d in :vector<sCARD*>.iterator it = m_vecCard.begin(); it != m_vecCard.end(); it += 1:
        pCard = *it
        if pCard.pbtnCard != pComponent:
            continue

        # card name, grade and state
        m_wstrTooltip.clear()

        if CTextTable* pTextTable = API_GetTableContainer().GetTextAllTable().GetDWCTbl():
            m_wstrTooltip = pTextTable.GetText(pCard.pMissionTbldat.asReward[pCard.byGrade].cardNameTblidx)

        s_apcGradeName = [ "DST_DWC_CARD_GRADE_01", "DST_DWC_CARD_GRADE_02", "DST_DWC_CARD_GRADE_03", "DST_DWC_CARD_GRADE_04", "DST_DWC_CARD_GRADE_05" ]
        s_apcStateName = [ "DST_DWC_STATE_LOCK", "DST_DWC_STATE_OPEN", "DST_DWC_STATE_PLAY", "DST_DWC_STATE_CLEAR" ]

        m_wstrTooltip += L"\n"
        m_wstrTooltip += GetDisplayStringManager().GetString(s_apcGradeName[pCard.byGrade])
        m_wstrTooltip += L" / "
        m_wstrTooltip += GetDisplayStringManager().GetString(s_apcStateName[pCard.byState])

        rtScreen = pCard.pbtnCard.GetScreenRect()
        GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_JUST_WTEXT, rtScreen.right, rtScreen.top, m_wstrTooltip.c_str(), DIALOG_DWC_CHALLENGE)
        return

def OnMouseLeaveCard(self, pComponent) -> "VOID":
    if GetInfoWndManager().GetRequestGui() == DIALOG_DWC_CHALLENGE:
        GetInfoWndManager().ShowInfoWindow(False)

def OnSelectScenario(self, nIndex) -> "VOID":
    LayoutCards()

    # tw: a scenario opens its details, the card details close
    dwScenario = m_pcbbScenario.GetSelectedItemData()
    if nIndex < 0 or dwScenario == INVALID_TBLIDX:
        return

    if GetDialogManager().IsOpenDialog(DIALOG_DWC_HEROINFO):
        GetDialogManager().CloseDialog(DIALOG_DWC_HEROINFO)

    pScenarioInfo = CDwcScenarioInfoGui(GetDialogManager().GetDialog(DIALOG_DWC_SCENARIO_INFO))
    if pScenarioInfo == None:
        return

    pScenarioInfo.SetScenario(dwScenario)

    if not GetDialogManager().IsOpenDialog(DIALOG_DWC_SCENARIO_INFO):
        GetDialogManager().OpenDialog(DIALOG_DWC_SCENARIO_INFO)

    # tw: the details stand on the right of the challenge
    rtChallenge = GetPosition()
    pScenarioInfo.SetPosition(rtChallenge.right, rtChallenge.top)

def OnClickCard(self, pComponent) -> "VOID":
    for d in :vector<sCARD*>.iterator it = m_vecCard.begin(); it != m_vecCard.end(); it += 1:
        pCard = *it
        if pCard.pbtnCard != pComponent:
            continue

        # tw: a card opens its details, the scenario details close
        if GetDialogManager().IsOpenDialog(DIALOG_DWC_SCENARIO_INFO):
            GetDialogManager().CloseDialog(DIALOG_DWC_SCENARIO_INFO)

        pHeroInfo = CDwcHeroInfoGui(GetDialogManager().GetDialog(DIALOG_DWC_HEROINFO))
        if pHeroInfo == None:
            return

        pScenario = GetNtlSLGlobal().GetDwcInfo().FindScenario(pCard.dwcTblidx)
        byHeldGrade = pScenario ? pScenario.asMission[pCard.byMissionIndex].byRewardGrade : INVALID_DWC_REWARD_GRADE
        bWon = pCard.byState == CARD_STATE_PLAY or pCard.byState == CARD_STATE_CLEAR

        pHeroInfo.SetCard(pCard.dwcTblidx, pCard.pMissionTbldat, pCard.byGrade, byHeldGrade, bWon, pCard.uiNumber)

        if not GetDialogManager().IsOpenDialog(DIALOG_DWC_HEROINFO):
            GetDialogManager().OpenDialog(DIALOG_DWC_HEROINFO)

        # tw: the details stand on the right of the challenge
        rtChallenge = GetPosition()
        pHeroInfo.SetPosition(rtChallenge.right, rtChallenge.top)

        return

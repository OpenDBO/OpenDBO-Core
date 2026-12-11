# -*- coding: utf-8 -*-
"""
DboClient/Client/PlayerTitleGui.py

Python module, lovingly hand-ported from `DboClient/Client/PlayerTitleGui.cpp` (505 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from PlayerTitleGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from CharTitleTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation

# dbo
from DboGlobal import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)


TITLE_LIST_X = 21
TITLE_LIST_Y = 40
TITLE_LIST_MARGIN = 4
TITLE_ITEM_WITH = 274
TITLE_ITEM_HEIGHT = 19

TITLE_ITEM_COLOR_AVAILABLE = RGB(255, 255, 255)
TITLE_ITEM_COLOR_UNAVAILABLE = RGB(180, 180, 180)
TITLE_ITEM_COLOR_DOWN = RGB(255, 219, 71)


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    def m_pDialogName(arg0) -> ",":
        m_nButtonIndex = 0
        m_uiActiveCharTitleIndex = INVALID_TBLIDX
        m_nSelectedButton = -1
        m_uiSelectedTitleIndex = INVALID_TBLIDX

def __del__(self):
    Destroy()

def Create(self) -> "RwBool":
    NTL_FUNCTION("CPlayerTitleGui::Create")

    if not CNtlPLGui.Create("", "gui\\playertitle.srf", "gui\\playertitle.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    rect: "CRectangle" = None

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_pDialogName = (gui.CStaticBox*)GetComponent("sttDialogTitle")
    m_pDialogName.SetText(GetDisplayStringManager().GetString("DST_CHAR_TITLE"))

    m_pExitButton = (gui.CButton*)GetComponent("ExitButton")
    m_slotCloseButton = m_pExitButton.SigClicked().Connect(self, CPlayerTitleGui.CloseButtonClicked)

    m_pBtnHelp = (gui.CButton*)GetComponent("btnHelp")
    m_slotClickedBtnHelp = m_pBtnHelp.SigClicked().Connect(self, CPlayerTitleGui.OnClickedBtnHelp)

    m_pSbTitleScroll = (gui.CScrollBar*)GetComponent("scbTitleScroll")
    m_slotScroll = m_pSbTitleScroll.SigValueChanged().Connect(self, CPlayerTitleGui.OnTitleScrollChanged)
    m_slotScrollMove = m_pSbTitleScroll.SigSliderMoved().Connect(self, CPlayerTitleGui.OnTitleScrollChanged)

    m_pSbEffectScroll = (gui.CScrollBar*)GetComponent("scbEffectScroll")

    m_pApplyButton = (gui.CButton*)GetComponent("btnApply")
    m_slotApplyButton = m_pApplyButton.SigToggled().Connect(self, CPlayerTitleGui.OnApplyToggled)

    m_psttApply = (gui.CStaticBox*)GetComponent("sttApply")
    m_psttApply.SetText(GetDisplayStringManager().GetString("DST_OPTION_OK"))

    CreateInfoStaticBox()

    m_InfoList.Create(m_pThis, self, CPlayerTitleGui.OnCreateItem, CPlayerTitleGui.OnDestroyItem, CPlayerTitleGui.OnClickedItem, TITLE_LIST_X, TITLE_LIST_Y, TITLE_LIST_MARGIN, TITLE_LIST_MAX_VISIBLE)


    m_srfEffectBar.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("gui\\playertitle.srf", "TitleEffectHeadLine"))
    m_srfEffectBar.SetPositionfromParent(10, 346)

    m_EffectBackSurface.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface("gui\\playertitle.srf", "srfEffectInfoPanelLeft"))
    m_EffectBackSurface.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface("gui\\playertitle.srf", "srfEffectInfoPanelCenter"))
    m_EffectBackSurface.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface("gui\\playertitle.srf", "srfEffectInfoPanelRight"))
    m_EffectBackSurface.SetSize(290, 90)
    m_EffectBackSurface.SetPositionfromParent(16, 365)


    rect.SetRectWH(31, 348, 123, 13)
    m_pEffectStatic = NTL_NEW gui.CStaticBox(rect, GetDialog(), GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT)
    m_pEffectStatic.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pEffectStatic.SetText(GetDisplayStringManager().GetString("DST_ITEM_ADDITIONAL_EFFECT"))
    m_pEffectStatic.Enable(False)

    m_pEffectBox = (gui.COutputBox*)GetComponent("EffecteContent")
    m_pEffectBox.CreateFontStd("detail", DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pEffectBox.SetLineSpace(3)
    m_pEffectBox.SetMaxLine(NTL_MAX_CHAR_TITLE_EFFECT)
    m_pEffectBox.ShowScrollBar(False)
    m_pEffectBox.SetTextColor(RGB(255, 210, 0))

    # sig
    m_slotPaint = m_pThis.SigPaint().Connect(self, CPlayerTitleGui.OnPaint)
    m_slotMove = m_pThis.SigMove().Connect(self, CPlayerTitleGui.OnMove)
    m_slotCaptureWheelMove = m_pThis.SigMouseWheel().Connect(self, CPlayerTitleGui.OnCaptureWheelMove)

    # Link
    LinkMsg(g_EventCharTitleSelectRes)
    LinkMsg(g_EventCharTitleUpdate)

    # load titles
    LoadCharTitleInfo()

    Show(False)
    m_InfoList.Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CPlayerTitleGui::Destroy")

    m_InfoList.Destroy()

    for d in :vector<sTITLES*>.iterator it = m_vecTitles.begin(); it != m_vecTitles.end();:
        pTitle = *it

        it = m_vecTitles.erase(it)

        del pTitle

    UnLinkMsg(g_EventCharTitleSelectRes)
    UnLinkMsg(g_EventCharTitleUpdate)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def CloseButtonClicked(self, pComponent) -> "VOID":
    if not Logic_CanMouseInput_in_Tutorial(ETL_MOUSE_INPUT_TYPE_COMMUNITY_WND_CLOSE_BTN):
        return

    GetDialogManager().CloseDialog(DIALOG_PLAYER_TITLE)

def OnMove(self, iOldX, iOldY) -> "VOID":
    rtScreen = GetPosition()

    m_srfEffectBar.SetPositionbyParent(rtScreen.left, rtScreen.top)
    m_EffectBackSurface.SetPositionbyParent(rtScreen.left, rtScreen.top)

def OnPaint(self) -> "VOID":
    m_srfEffectBar.Render()
    m_EffectBackSurface.Render()

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show(bOpen)
    m_InfoList.Show(bOpen)

    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CPlayerTitleGui::HandleEvents")

    if msg.Id == g_EventCharTitleSelectRes:
        pData = SDboEventCharTitleSelectRes(msg.pData)

        SelectCharTitle(pData.uiTitle)
    elif msg.Id == g_EventCharTitleUpdate:
        pData = SDboEventCharTitleUpdate(msg.pData)

        UpdateCharTitle(pData.uiTitle, pData.bDelete)

    NTL_RETURNVOID()

def OnClickedBtnHelp(self, pComponent) -> "VOID":
    pass  # TODO(snake): port the rest of this
    #CDboEventGenerator::OpenHelpContent(DIALOG_COMMUNITY);

def OnToggled(self, pComponent, bToggled) -> "VOID":
    if bToggled == False:
        m_nSelectedButton = -1

def OnCaptureWheelMove(self, nFlag, sDelta, pos) -> "VOID":
    if not IsShow():
        return

    nDelta = m_pSbTitleScroll.GetValue() - sDelta / GUI_MOUSE_WHEEL_DELTA
    nDelta = max(0, min(nDelta, m_pSbTitleScroll.GetMaxValue()))

    m_pSbTitleScroll.SetValue(nDelta)

def OnTitleScrollChanged(self, nNewOffset) -> "VOID":
    m_InfoList.SetValue(nNewOffset)
    UpdateTitleInfo()

def OnCreateItem(self) -> "gui.CButton":
    pButton = NTL_NEW gui.CButton(CRectangle(0, 0, TITLE_ITEM_WITH, TITLE_ITEM_HEIGHT), L"", None, GetNtlGuiManager().GetSurfaceManager())

    pButton.AddSurfaceDown(GetNtlGuiManager().GetSurfaceManager().GetSurface("gui\\playertitle.srf", "srfTitleListFoc"))

    pButton.SetTextStyle(0)
    pButton.SetTextCoord(20, 4)
    pButton.SetTextDownCoordDiff(0, 0)
    pButton.SetToggleMode(True)
    pButton.SetTextFont(DETAIL_FONT, 90, None)

    pButton.ApplyText()

    m_slotListWheelMove[m_nButtonIndex] = pButton.SigMouseWheel().Connect(self, CPlayerTitleGui.OnCaptureWheelMove)
    m_slotToggled[m_nButtonIndex] = pButton.SigToggled().Connect(self, CPlayerTitleGui.OnToggled)
    m_nButtonIndex += 1

    return pButton

def OnDestroyItem(self, pButton) -> None:
    NTL_DELETE(pButton)

def OnClickedItem(self, iIndex) -> None:
    CButtonList<CPlayerTitleGui, sTITLES*>.SItem sItem = m_InfoList.GetItem(iIndex)
    pTitle = sTITLES(sItem.TData)

    m_pEffectBox.Clear()

    m_uiSelectedTitleIndex = pTitle.titleIdx
    m_nSelectedButton = iIndex

    # set effect text
    for i in range(0, pTitle.nEffectCount):
        m_pEffectBox.AddText(pTitle.wstrEffect[i].c_str())

    if pTitle.bRegistered:
        if m_uiActiveCharTitleIndex == m_uiSelectedTitleIndex:
            m_pApplyButton.SetDown(True)
        else:
            m_pApplyButton.SetDown(False)

        m_psttApply.Show(True)
        m_pApplyButton.Show(True)
    else:
        m_psttApply.Show(False)
        m_pApplyButton.Show(False)

def OnApplyToggled(self, pComponent, bToggle) -> None:
    # check if we try tick-off the current selected title..
    if bToggle == False:
        m_pApplyButton.SetDown(True)  # set the tick again
        return

    # send packet to select title
    if GetDboGlobal().GetGamePacketGenerator().SendCharTitleSelectReq(m_uiSelectedTitleIndex) == False:
        GetAlarmManager().AlarmMessage("DST_ITEM_CAN_NOT_MOVE_ERROR_PACKET_SEND")
        m_pApplyButton.SetDown(False)

def CreateInfoStaticBox(self) -> None:
    rectBackSpace: "CRectangle" = None
    for i in range(0, TITLE_LIST_MAX_VISIBLE):
        rectBackSpace.left = TITLE_LIST_X
        rectBackSpace.right = rectBackSpace.left + TITLE_ITEM_WITH
        rectBackSpace.top = TITLE_LIST_Y + i * (TITLE_ITEM_HEIGHT + TITLE_LIST_MARGIN)
        rectBackSpace.bottom = rectBackSpace.top + TITLE_ITEM_HEIGHT

        m_pPnlBackSpace[i] = NTL_NEW gui.CPanel(rectBackSpace, m_pThis, GetNtlGuiManager().GetSurfaceManager(), GetNtlGuiManager().GetSurfaceManager().GetSurface("gui\\playertitle.srf", "srfTitleBackSpace"))

def RefreshTitleList(self) -> None:
    nCurValue = m_InfoList.GetValue()
    m_InfoList.SetValue(nCurValue)
    UpdateTitleInfo()

def UpdateTitleInfo(self, uiTitleIdx=0*/) -> None:
    nCurValue = m_InfoList.GetValue()
    for i in range(nCurValue, nCurValue + TITLE_LIST_MAX_VISIBLE):
        if i >= m_InfoList.GetSize():
            break

        CButtonList<CPlayerTitleGui, sTITLES*>.SItem sItem = m_InfoList.GetItem(i)

        pTitle = sTITLES(sItem.TData)

        if uiTitleIdx == None or pTitle.titleIdx == uiTitleIdx:
            if pTitle.bRegistered:  # is registered?
                pButton = m_InfoList.GetButton(i - nCurValue)
                if pButton:
                    if i == m_nSelectedButton:
                        pButton.Toggle()
                    elif pButton.IsDown():
                        nTmp = m_nSelectedButton
                        pButton.Toggle()
                        m_nSelectedButton = nTmp

                    pButton.SetTextUpColor(TITLE_ITEM_COLOR_AVAILABLE)
                    pButton.SetTextFocusColor(TITLE_ITEM_COLOR_AVAILABLE)
                    pButton.SetTextDownColor(TITLE_ITEM_COLOR_DOWN)
                    pButton.ApplyText()
            else:  # not registered
                pButton = m_InfoList.GetButton(i - nCurValue)
                if pButton:
                    if i == m_nSelectedButton:
                        pButton.Toggle()
                    elif pButton.IsDown():
                        nTmp = m_nSelectedButton
                        pButton.Toggle()
                        m_nSelectedButton = nTmp

                    pButton.SetTextUpColor(TITLE_ITEM_COLOR_UNAVAILABLE)
                    pButton.SetTextFocusColor(TITLE_ITEM_COLOR_UNAVAILABLE)
                    pButton.SetTextDownColor(TITLE_ITEM_COLOR_DOWN)
                    pButton.ApplyText()

            # If the update is for one title, it ends without updating after finishing update.
            if pTitle.titleIdx == uiTitleIdx:
                break

    nMax = m_InfoList.GetSize() - TITLE_LIST_MAX_VISIBLE
    m_pSbTitleScroll.SetRange(0, max(0, nMax))
    m_pSbTitleScroll.SetValue(nCurValue)

def LoadCharTitleInfo(self) -> None:
    #const WCHAR* wchInvalidTitle = GetDisplayStringManager()->GetString("DST_CHARTITLE_INVALID");

    pDefaultTitle = sTITLES
    m_vecTitles.push_back(pDefaultTitle)

    pDefaultTitle.bRegistered = True
    pDefaultTitle.titleIdx = INVALID_TBLIDX

    # add default title
    m_InfoList.AddItem(GetDisplayStringManager().GetString("DST_CHARTITLE_NOSELECT"), pDefaultTitle)

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    pTitleIndexFlag = pAvatarInfo.abyTitleIndexFlag

    # load all titles
    pTitleTextTable = API_GetTableContainer().GetTextAllTable().GetCharTitleTbl()
    pTable = API_GetTableContainer().GetCharTitleTable()

    for e in :TABLEIT it = pTable.Begin(); it != pTable.End(); it += 1:
        pTblData = it.second
        if pTblData:
            pTitle = sTITLES
            m_vecTitles.push_back(pTitle)

            pTitle.titleIdx = pTblData.tblidx

            # check if has title
            if Logic_IsExistFlag(pTitleIndexFlag, pTblData.tblidx - 1, -1):
                pTitle.bRegistered = True
            else:
                pTitle.bRegistered = False

            # add title
            m_InfoList.AddItem(pTitleTextTable.GetText(pTblData.tblNameIndex).c_str(), pTitle)

            if pTitle.bRegistered:
                if pTblData.tblidx == pAvatarInfo.sCharPf.charTitle:
                    m_uiActiveCharTitleIndex = pTblData.tblidx

            # set effect text
            for i in range(0, NTL_MAX_CHAR_TITLE_EFFECT):
                if pTblData.atblSystem_Effect_Index[i] == INVALID_TBLIDX:
                    break

                if Logic_GetSystemEffectText(pTblData.atblSystem_Effect_Index[i], pTblData.abySystem_Effect_Value[i], pTitle.wstrEffect[i], pTblData.abySystem_Effect_Type[i]) == False:
                    DBO_WARNING_MESSAGE("Couldnt read system effect text for title id: " << pTblData.tblidx)

                pTitle.nEffectCount += 1

    UpdateTitleInfo()

def SelectCharTitle(self, uiIndex) -> None:
    m_uiActiveCharTitleIndex = uiIndex

    if m_uiActiveCharTitleIndex == m_uiSelectedTitleIndex:
        m_pApplyButton.SetDown(True)

def UpdateCharTitle(self, uiIndex, bDelete) -> None:
    if m_uiActiveCharTitleIndex == uiIndex and bDelete:
        if m_uiActiveCharTitleIndex == m_uiSelectedTitleIndex:
            m_pApplyButton.SetDown(False)

        m_uiActiveCharTitleIndex = INVALID_TBLIDX

    for d in :vector<sTITLES*>.iterator it = m_vecTitles.begin(); it != m_vecTitles.end(); it += 1:
        pTitle = *it
        if pTitle.titleIdx == uiIndex:
            if bDelete:
                pTitle.bRegistered = False
            else:
                pTitle.bRegistered = True

            UpdateTitleInfo(uiIndex)
            break

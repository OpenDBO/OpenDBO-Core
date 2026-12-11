# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ContractGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/ContractGui.cpp` (274 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from ContractGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlStorageManager import *  # noqa: F403 (it is fine)

# dbo
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from LoginStageState import *  # noqa: F403 (it is fine)
from DialogPriority import *  # noqa: F403 (it is fine)


dPOSITION_Y_ADJUST = (56)


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION("CContractGui::Create")

    if not CNtlPLGui.Create("gui\\Contract.rsr", "gui\\Contract.srf", "gui\\Contract.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority( dDIALOGPRIORITY_MAINMENU )

    rect: "CRectangle" = None

    # 약관 설명
    m_pContractHtml = (gui.CHtmlBox*)GetComponent("hbxContract")
    m_pContractHtml.SetLineSpace(8)

    m_pTitleText = (gui.CStaticBox*)GetComponent("stbDialogName")
    m_pTitleText.SetText(GetDisplayStringManager().GetString("DST_CONTRACT_TITLE"))

    # 계약 내용을 읽어 달라는 내용
    m_pPleaseRead = (gui.CStaticBox*)GetComponent("stbPleaseRead")
    m_pPleaseRead.SetText( GetDisplayStringManager().GetString("DST_CONTRACT_PLEASE_READ") )

    # Accept button
    m_pAgreementButton = (gui.CButton*)GetComponent("btnAgreement")
    m_pAgreementButton.SetText( GetDisplayStringManager().GetString("DST_CONTRACT_ACCEPT") )
    m_slotOKButton = m_pAgreementButton.SigClicked().Connect( self, CContractGui.OnClicked_AgreementButton)

    # OK button
    m_pOKButton = (gui.CButton*)GetComponent("btnOK")
    m_pOKButton.SetText( GetDisplayStringManager().GetString("DST_LOBBY_OK") )
    m_slotAgreementButton = m_pOKButton.SigClicked().Connect( self, CContractGui.OnClicked_OKButton)

    # Cancel 버튼
    m_pCancelButton = (gui.CButton*)GetComponent("btnCancel")
    m_pCancelButton.SetText( GetDisplayStringManager().GetString("DST_CONTRACT_NOT_ACCEPT") )
    m_slotCancelButton = m_pCancelButton.SigClicked().Connect( self, CContractGui.OnClicked_CancelButton)

    # 검은 배경
    m_srfBackground.SetColor(0, 0, 0, 100)

    # default value
    m_pTitleText.Show(True)
    m_pAgreementButton .Show(False)
    m_pOKButton .Show(False)
    m_pCancelButton .Show(False)

    LocateComponent(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())

    # sig
    m_slotServerScrollChanged = m_pContractHtml.GetScrollBar().SigValueChanged().Connect( self, CContractGui.OnScrollChanged )
    m_slotServerScrollSliderMoved = m_pContractHtml.GetScrollBar().SigSliderMoved().Connect( self, CContractGui.OnScrollChanged )
    m_slotCaptureWheelMove = GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Connect( self, CContractGui.OnCaptureWheelMove )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CContractGui.OnPaint )

    LinkMsg(g_EventLoginMessage)
    LinkMsg(g_EventLogInStageStateEnter)
    LinkMsg(g_EventResize)

    Show(False)

    m_bContinueLogin = False

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CContractGui::Destroy")

    Popup(False)

    UnLinkMsg(g_EventLoginMessage)
    UnLinkMsg(g_EventLogInStageStateEnter)
    UnLinkMsg(g_EventResize)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def LocateComponent(self, iWidth, iHeight) -> "VOID":
    rtRect: "CRectangle" = None

    rtRect.left = 0
    rtRect.top = 0
    rtRect.right = GetDboGlobal().GetScreenWidth()
    rtRect.bottom = GetDboGlobal().GetScreenHeight()

    m_srfBackground.SetRect(rtRect)


    SetPosition((rtRect.GetWidth() - m_pThis.GetWidth())/2, (rtRect.GetHeight() - m_pThis.GetHeight())/2 + dPOSITION_Y_ADJUST)

def OnClicked_AgreementButton(self, pComponent) -> "VOID":
    GetNtlStorageManager().SetData(dSTORAGE_SYSTEM_ETC_CONTRACT, GetDboGlobal().GetContractVersion() )
    GetDboGlobal().SetGameContract(True)
    Logic_SaveSystemOption()

    if m_bContinueLogin == True:  # check if contract shown because player tried to login
        # remember it for this account so it is only asked on its first login
        Logic_SaveAccountContractAccepted()

        m_bContinueLogin = False
        GetLogInStageState().ChangeState(LOGIN_STATE_IDLE)

    Show(False)
    Popup(False)

def OnClicked_OKButton(self, pComponent) -> "VOID":
    Show(False)
    Popup(False)

    m_pOKButton.Show(False)

def OnClicked_CancelButton(self, pComponent) -> "VOID":
    pUserData = GetDboGlobal().GetUserData()
    pLoginPacketGenerator = GetDboGlobal().GetLoginPacketGenerator()

    pLoginPacketGenerator.SendLogOutReq(pUserData.wchUserID, False)

    PostQuitMessage(0)

def OnScrollChanged(self, iOffset) -> "VOID":
    iValue = m_pContractHtml.GetScrollBar().GetValue()
    iMaxValue = m_pContractHtml.GetScrollBar().GetMaxValue()

    if iValue == iMaxValue:
        m_pAgreementButton.ClickEnable(True)

def OnCaptureWheelMove(self, iFlag, sDelta, pos) -> "VOID":
    if not IsShow():
        return

    if m_pThis.GetParent().GetChildComponentReverseAt( pos.x, pos.y ) != m_pThis:
        return

    if m_pThis.PosInRect( pos.x, pos.y ) != gui.CComponent.INRECT:
        return


    iValue = m_pContractHtml.GetScrollBar().GetValue()
    iMaxValue = m_pContractHtml.GetScrollBar().GetMaxValue()
    iDelta = iValue - (sDelta*18) / GUI_MOUSE_WHEEL_DELTA

    if iDelta < 0:
        iDelta = 0
    elif iDelta > iMaxValue:
        iDelta = iMaxValue

    m_pContractHtml.GetScrollBar().SetValue(iDelta)

def OnPaint(self) -> "VOID":
    m_srfBackground.Render()

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CContractGui::HandleEvents")

    if msg.Id == g_EventLoginMessage:
        pEvent = SDboEventLoginMessage( msg.pData )

        if LOGIN_EVENT_FINISH_LOADING_AND_MOVIE == pEvent.byMessage:
            pwcContract = GetDboGlobal().GetContract()
            m_pContractHtml.SetHtmlFromMemory(pwcContract, wcslen(pwcContract))
        elif LOGIN_EVENT_SHOW_CONTRACT_PAGE == pEvent.byMessage:
            # Check if terms are accepted on this session, if the version of the contract previously accepted is the current version,
            # or if the page was opened explicitly via a "view terms" button (isButton) -- in all cases just show the Ok button.
            if GetDboGlobal().IsAcceptGameContract() or GetDboGlobal().GetContractVersion() == GetNtlStorageManager().GetIntData(dSTORAGE_SYSTEM_ETC_CONTRACT) or pEvent.isButton:
                m_pOKButton.Show(True)

                m_pAgreementButton .Show(False)
                m_pCancelButton .Show(False)
                m_pPleaseRead .Show(False)
            else:
                m_pOKButton.Show(False)

                # The m_pAgreementButton button is enabled only after you have read through the terms.
                m_pAgreementButton .ClickEnable(False)
                m_pAgreementButton .Show(True)
                m_pCancelButton .Show(True)
                m_pPleaseRead .Show(True)

            Show(True)
            Popup(True)
    elif msg.Id == g_EventLogInStageStateEnter:
        pStageEnter = SDboEventLogInStageStateEnter(msg.pData)

        if LOGIN_STATE_CONTRACT == pStageEnter.byState:
            # read from the top, a contract that fits without scrolling never reaches OnScrollChanged
            m_pContractHtml.GetScrollBar().SetValue(0)
            m_pAgreementButton.ClickEnable(m_pContractHtml.GetScrollBar().GetMaxValue() == 0)
            m_pAgreementButton.Show(True)
            m_pCancelButton.Show(True)
            m_pPleaseRead.Show(True)

            Show(True)
            Popup(True)

            m_bContinueLogin = True
    elif msg.Id == g_EventResize:
        pPacket = SNtlPLEventResize( msg.pData )
        LocateComponent(pPacket.iWidht, pPacket.iHeight)

    NTL_RETURNVOID()

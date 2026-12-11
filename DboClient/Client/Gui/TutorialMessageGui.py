# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TutorialMessageGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/TutorialMessageGui.cpp` (291 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from TutorialMessageGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from QuestTextDataTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlWorldConceptTutorial import *  # noqa: F403 (it is fine)

# dbo
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)

dBACKGROUND_FLASH = "\\tutorial\\Tu_bg.swf"


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CTutorialMessageGui::Create" )

    if not CNtlPLGui.Create("", "", "gui\\TutorialMessage.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_TUTORIAL_FOCUS)

    m_pflashBackground = (gui.CFlash*)GetComponent("flaExample")

    m_pMessage = (gui.CHtmlBox*)GetComponent("hbxMessage")

    m_pSkipButton = (gui.CButton*)GetComponent( "btnSkip" )
    m_slotSkipButton = m_pSkipButton.SigClicked().Connect(self, CTutorialMessageGui.OnClick_SkipButton)

    # default parameta
    m_ShowHideMessage.fRemainTime = 0.
    m_ShowHideMessage.fElapsedTime = 0.
    m_ShowHideMessage.bShow = False

    m_ChangeColor.fRemainTime = 0.
    m_ChangeColor.fElapsedTime = 0.
    m_ChangeColor.srcColor.red = 0
    m_ChangeColor.srcColor.green= 0
    m_ChangeColor.srcColor.blue = 0
    m_ChangeColor.srcColor.blue = 255
    m_ChangeColor.destColor = m_ChangeColor.srcColor


    GetNtlGuiManager().AddUpdateFunc( self )

    # sig
    m_slotMove = m_pThis.SigMove().Connect( self, CTutorialMessageGui.OnMove )

    LinkMsg(g_EventTLDefaultSkin)
    LinkMsg(g_EventTLGuideMsg_ShowHide)
    LinkMsg(g_EventTLGuideMsg_ChangeColor)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CTutorialMessageGui::Destroy")

    GetNtlGuiManager().RemoveUpdateFunc( self )

    UnLinkMsg(g_EventTLDefaultSkin)
    UnLinkMsg(g_EventTLGuideMsg_ShowHide)
    UnLinkMsg(g_EventTLGuideMsg_ChangeColor)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    if IsShow() == False:
        return

    m_pflashBackground.Update(fElapsed)


    # 메세지 알파 변경
    if m_ShowHideMessage.fRemainTime > 0.:
        byAlpha: "RwUInt8" = None

        m_ShowHideMessage.fElapsedTime += fElapsed
        if m_ShowHideMessage.fElapsedTime >= m_ShowHideMessage.fRemainTime:
            m_ShowHideMessage.fElapsedTime = m_ShowHideMessage.fRemainTime

        if m_ShowHideMessage.bShow:
            byAlpha = CNtlMath.Interpolation(0., 255., m_ShowHideMessage.fElapsedTime/m_ShowHideMessage.fRemainTime)
        else:
            byAlpha = CNtlMath.Interpolation(255., 0., m_ShowHideMessage.fElapsedTime/m_ShowHideMessage.fRemainTime)


        m_pMessage.SetAlpha(byAlpha)

        if m_ShowHideMessage.fElapsedTime == m_ShowHideMessage.fRemainTime:
            m_ShowHideMessage.fRemainTime = 0.

            if not m_ShowHideMessage.bShow:
                m_pflashBackground.Unload()

    # 색상 변경
    if m_ChangeColor.fRemainTime > 0.:
        m_ChangeColor.fElapsedTime += fElapsed
        if m_ChangeColor.fElapsedTime >= m_ChangeColor.fRemainTime:
            m_ChangeColor.fElapsedTime = m_ChangeColor.fRemainTime


        #RwRGBA curColor = CNtlMath::Interpolation(m_ChangeColor.srcColor, m_ChangeColor.destColor, m_ChangeColor.fElapsedTime/m_ChangeColor.fRemainTime);

        if m_ChangeColor.fElapsedTime == m_ChangeColor.fRemainTime:
            m_ChangeColor.fRemainTime = 0.

def OnClick_SkipButton(self, pComponent) -> "VOID":
    pWorldConcept = CNtlWorldConceptTutorial( GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_TUTORIAL) )
    if not pWorldConcept:
        return

    pWorldConcept.NextStep()

def OnMove(self, iOldX, iOldY) -> "VOID":
    # 기획의 변경으로 화면 중앙 정렬에서 화면 상단 정렬로 변경
    rtFlashBackground = m_pflashBackground.GetFrameResolution()

    CRectangle rtRect, rtButton

    rtRect.left = (GetDboGlobal().GetScreenWidth() - rtFlashBackground.GetWidth())/2 + m_DefaultMessageStyle.iOffsetBackgroundX
    rtRect.top = GetDboGlobal().GetScreenHeight()/2 + m_DefaultMessageStyle.iOffsetBackgroundY
    rtRect.right = rtRect.left + rtFlashBackground.GetWidth()
    rtRect.bottom = rtRect.top + rtFlashBackground.GetHeight()

    m_pThis.SetPosition(rtRect)


    rtButton.left = 0
    rtButton.top = 0
    rtButton.right = rtFlashBackground.GetWidth()
    rtButton.bottom = rtFlashBackground.GetHeight()

    m_pSkipButton.SetPosition(rtButton)
    m_pflashBackground.SetPosition(rtButton)


    iRealMeesageX = (GetDboGlobal().GetScreenWidth() - m_pMessage.GetWidth())/2 + m_DefaultMessageStyle.iOffsetX
    iRealMeesageY = GetDboGlobal().GetScreenHeight()/2 + m_DefaultMessageStyle.iOffsetY
    m_pMessage.SetPosition(iRealMeesageX - rtRect.left, iRealMeesageY - rtRect.top)

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show(bOpen)
    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CTutorialMessageGui::HandleEvents")

    if msg.Id == g_EventTLDefaultSkin:
        pEvent = SNtlEventTLDefaultSkin( msg.pData )

        m_DefaultMessageStyle.strFontName = pEvent.pFontName
        m_DefaultMessageStyle.FontColor = pEvent.rgbFontColor
        m_DefaultMessageStyle.FontBackgroundColor = pEvent.rgbFontBackColor
        m_DefaultMessageStyle.byFontSize = pEvent.nFontSize
        m_DefaultMessageStyle.byAlign = pEvent.uiFontAllign
        m_DefaultMessageStyle.iOffsetX = pEvent.vFontOffset.x
        m_DefaultMessageStyle.iOffsetY = pEvent.vFontOffset.y
        m_DefaultMessageStyle.iOffsetBackgroundX = pEvent.vMsgLayerOffset.x
        m_DefaultMessageStyle.iOffsetBackgroundY = pEvent.vMsgLayerOffset.y
    elif msg.Id == g_EventTLGuideMsg_ShowHide:
        pEvent = SNtlEventTLGuideMsg_ShowHide( msg.pData )
        pQuestTable = API_GetTableContainer().GetQuestTextDataTable()


        if False == pEvent.bShow:
            pWorldConcept = CNtlWorldConceptTutorial( GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_TUTORIAL) )
            if pWorldConcept and pWorldConcept.IsStepSkipping():
                m_ShowHideMessage.fRemainTime = 0.
                m_ShowHideMessage.fElapsedTime = 0.
                m_ShowHideMessage.bShow = False

                GetDialogManager().CloseDialog(DIALOG_TUTORIAL_MESSAGE)
                NTL_RETURNVOID()


        # 기존에 텍스트가 보여지고 있지 않았다면 배경 플래쉬를 로딩한다
        if pEvent.bShow:
            if not m_ShowHideMessage.bShow:
                m_pflashBackground.Load(dBACKGROUND_FLASH, True)
                m_pflashBackground.PlayMovie(True)

                rtFlashBackground = m_pflashBackground.GetFrameResolution()
                rtFlashBackground.right -= 25
                rtFlashBackground.bottom -= 20

                m_pMessage.SetPosition(rtFlashBackground)

                OnMove(GetWidth(), GetHeight())


        m_pMessage.Clear()

        pQUEST_TEXT_DATA_TBLDAT = sQUEST_TEXT_DATA_TBLDAT( pQuestTable.FindData(pEvent.uiTextTblIdx) )
        if not pQUEST_TEXT_DATA_TBLDAT:
            awcBuffer = [None] * 256  # was WCHAR[256]
            swprintf_s(awcBuffer, 256, L"Not exist quest text table data of index : %u", pEvent.uiTextTblIdx)
            m_pMessage.SetHtmlFromMemory(awcBuffer, wcslen(awcBuffer))
        else:
            m_pMessage.SetHtmlFromMemory(pQUEST_TEXT_DATA_TBLDAT.wstrText.c_str(), wcslen(pQUEST_TEXT_DATA_TBLDAT.wstrText.c_str()))


        m_ShowHideMessage.fRemainTime = pEvent.fFadeInOutTime
        m_ShowHideMessage.fElapsedTime = 0.
        m_ShowHideMessage.bShow = pEvent.bShow

        GetDialogManager().OpenDialog(DIALOG_TUTORIAL_MESSAGE)
    elif msg.Id == g_EventTLGuideMsg_ChangeColor:
        pEvent = SNtlEventTLGuideMsg_ChangeColor( msg.pData )

        m_ChangeColor.fRemainTime = pEvent.fFadeInOutTime
        m_ChangeColor.fElapsedTime = 0.
        m_ChangeColor.srcColor = m_ChangeColor.destColor
        m_ChangeColor.destColor = pEvent.rgbFontColor

    NTL_RETURNVOID()

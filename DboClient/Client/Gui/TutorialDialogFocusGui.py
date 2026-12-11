# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TutorialDialogFocusGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/TutorialDialogFocusGui.cpp` (236 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from TutorialDialogFocusGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)

# dbo
from DboGlobal import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DialogPriority import *  # noqa: F403 (it is fine)
from QuickSlotGui import *  # noqa: F403 (it is fine)

dTUTORIAL_FLASH_FOLDER = "\\tutorial\\"


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_uiFocusDialog(DIALOG_UNKNOWN)
,m_fReconcileTime(0.)


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CTutorialDialogFocus::Create" )

    if not CNtlPLGui.Create("", "", "gui\\TutorialDialogFocus.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_TUTORIAL_FOCUS)

    m_pflashFocus = (gui.CFlash*)GetComponent("flaFocus")

    GetNtlGuiManager().AddUpdateFunc( self )

    m_slotResize = m_pThis.SigResize().Connect( self, CTutorialDialogFocus.OnResize )

    LinkMsg(g_EventTLUIIndicator_ShowHide)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CTutorialDialogFocus::Destroy")

    GetNtlGuiManager().RemoveUpdateFunc( self )

    FinishFlash()

    UnLinkMsg(g_EventTLUIIndicator_ShowHide)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    if IsShow() == False:
        return

    m_pflashFocus.Update(fElapsed)

    m_fReconcileTime += fElapsed
    if m_fReconcileTime >= 0.5:
        m_fReconcileTime = 0.
        ReconcileCondition()

def ReconcileCondition(self) -> "VOID":
    # a step only finishes on its condition event, the player could already have done what the indicator
    # asks before the step listened (skill window closed early, the skill already in quick slot 1, and
    # dropping the same icon again sends nothing), so the current state is sent while the indicator is up
    match m_uiFocusDialog:
        case ETL_UI_INDICATOR_TYPE_SKILL_CLOSE_BTN:
            if not GetDialogManager().IsOpenDialog(DIALOG_SKILL):
                Logic_SendTutorialCondition(ETL_CONDITION_TYPE_SKILL_CLOSE)
        break
        case ETL_UI_INDICATOR_TYPE_QUICK_SLOT_1:
            pQuickSlotGui = CQuickSlotGui( GetDialogManager().GetDialog(DIALOG_QUICKSLOT) )
            if pQuickSlotGui and pQuickSlotGui.HasAvatarSkillInFirstSlot() and Logic_CanMouseInput_in_Tutorial(ETL_MOUSE_INPUT_TYPE_QUICK_SLOT_1_REG):
                Logic_SendTutorialCondition(ETL_CONDITION_TYPE_QUICK_SLOT_1_REG_SKILL)
        break
def LoadFlash(self, acFileName, pFlash) -> "RwBool":
    strFullName = dTUTORIAL_FLASH_FOLDER
    strFullName += acFileName

    if pFlash.Load(strFullName.c_str()) == False:
        DBO_FAIL("Not eixst file : " << acFileName << ". You can continue the game.")
        FinishFlash()
        return False

    pFlash.PlayMovie(True)

    return True

def LocateComponent(self) -> "VOID":
    DialogType = ConvertIdicateTypetoDialog( m_uiFocusDialog )
    pGui = GetDialogManager().GetDialog( DialogType )
    posDialogOffset: "CPos" = None

    if not pGui:
        return

    if DialogType == DIALOG_QUICKSLOT:
        pQuickSlotGui = CQuickSlotGui( pGui )
        posDialogOffset = pQuickSlotGui.GetInitialRowPosOffset()

    rtPosition = pGui.GetPosition()
    CRectangle rtFrameResolution, rtRect

    rtFrameResolution = m_pflashFocus.GetFrameResolution()
    rtRect.left = rtPosition.left + m_v2FocusOffset.x + posDialogOffset.x
    rtRect.top = rtPosition.top + m_v2FocusOffset.y + posDialogOffset.y
    rtRect.right = rtRect.left + rtFrameResolution.GetWidth()
    rtRect.bottom = rtRect.top + rtFrameResolution.GetHeight()
    m_pflashFocus.SetPosition(rtRect)

def FinishFlash(self) -> "VOID":
    m_pflashFocus.Unload()

def ConvertIdicateTypetoDialog(self, uiIndicateType) -> "RwUInt32":
    match uiIndicateType:
        case ETL_UI_INDICATOR_TYPE_LP_WND:
            return DIALOG_HP
        case ETL_UI_INDICATOR_TYPE_MINIMAP:
            return DIALOG_MINIMAP
        case ETL_UI_INDICATOR_TYPE_CHAT:
            return DIALOG_CHAT
        case ETL_UI_INDICATOR_TYPE_QUICK_SLOT:
            return DIALOG_QUICKSLOT
        case ETL_UI_INDICATOR_TYPE_QUICK_SLOT_1:
            return DIALOG_QUICKSLOT
        case ETL_UI_INDICATOR_TYPE_CAPSULE_SLOT:
            return DIALOG_BAGSLOT
        case ETL_UI_INDICATOR_TYPE_MAIN_MENU:
            return DIALOG_MAINMENUBUTTON
        case ETL_UI_INDICATOR_TYPE_MAIN_MENU_SKILL:
            return DIALOG_MAINMENUBUTTON
        case ETL_UI_INDICATOR_TYPE_MAIN_MENU_STATUS:
            return DIALOG_MAINMENUBUTTON
        case ETL_UI_INDICATOR_TYPE_STATUS_SCOUTER_SLOT:
            return DIALOG_STATUS
        case ETL_UI_INDICATOR_TYPE_CAPSULE_KIT_SCOUTER_ITEM:
            return DIALOG_CAPSULE_1
        case ETL_UI_INDICATOR_TYPE_SKILL_ICON:
            return DIALOG_SKILL
        case ETL_UI_INDICATOR_TYPE_SKILL_CLOSE_BTN:
            return DIALOG_SKILL

    return DIALOG_UNKNOWN

def Display(self, byType, pcFlashName, pFocusOffset) -> "VOID":
    m_uiFocusDialog = byType
    m_v2FocusOffset.x = pFocusOffset.x
    m_v2FocusOffset.y = pFocusOffset.y

    LoadFlash(pcFlashName, m_pflashFocus)

    LocateComponent()

def OnResize(self, iOldW, iOldH) -> "VOID":
    LocateComponent()

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        Show(True)
    else:
        Show(False)
        FinishFlash()

    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CTutorialDialogFocus::HandleEvents")

    if msg.Id == g_EventTLUIIndicator_ShowHide:
        pEvent = SNtlEventTLUIIndicator_ShowHide( msg.pData )

        if pEvent.bShow:
            Display(pEvent.uiTLIndicatorType, pEvent.pcFlashName, pEvent.vFocusOffPos)
            GetDialogManager().OpenDialog(DIALOG_TUTORIAL_DIALOG_FOCUS)
        else:
            GetDialogManager().CloseDialog(DIALOG_TUTORIAL_DIALOG_FOCUS)

    NTL_RETURNVOID()

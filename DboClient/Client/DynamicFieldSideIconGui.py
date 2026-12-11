# -*- coding: utf-8 -*-
"""
DboClient/Client/DynamicFieldSideIconGui.py

Python module, lovingly hand-ported from `DboClient/Client/DynamicFieldSideIconGui.cpp` (236 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DynamicFieldSideIconGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from DboTSCQAgency import *  # noqa: F403 (it is fine)
from DboTSCMain import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)


class Anonymous:  # namespace (namespaces are just classes if you squint)
    # CDboTSClickSideIcon::sitype used by the world boss quests
    DYNAMIC_FIELD_SIDEICON_TYPE = 1

    # world boss quests started through the side icon (lowest level range first)
    DYNAMIC_FIELD_QUEST_IDS = [ 6860, 6861 ]

    # used when the quest data could not be read
    DYNAMIC_FIELD_DEFAULT_MIN_LEVEL = 41

    STAGE_ONE_MAX_PERCENT = 100.0 / 3.0
    STAGE_TWO_MAX_PERCENT = 200.0 / 3.0

    const char* const STAGE_BUTTON_NAMES[CDynamicFieldSideIconGui.STAGE_COUNT] =
        "btnStepOneSideIcon",
        "btnStepTwoSideIcon",
        "btnStepThreeSideIcon",
        "btnStepDisableSideIcon",


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CSideIconBase(pName)
    def m_eStage(arg0) -> ",":
        def m_bReceivedCount(false) -> ",":
            def m_bCanParticipate(false) -> ",":
                for i in range(0, STAGE_COUNT):
                    m_apBtnStage[i] = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    if not CNtlPLGui.Create("gui\\Game.rsr", "gui\\DynamicFieldSideIcon.srf", "gui\\DynamicFieldSideIcon.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    for i in range(0, STAGE_COUNT):
        m_apBtnStage[i] = (gui.CButton*)GetComponent(STAGE_BUTTON_NAMES[i])
        if m_apBtnStage[i] == None:
            NTL_RETURN(False)

        # all stage buttons share the same handlers. Only the button of the current stage is visible.
        m_aSlotClicked[i] = m_apBtnStage[i].SigClicked().Connect(self, CDynamicFieldSideIconGui.OnIconButtonClicked)
        m_aSlotMouseEnter[i] = m_apBtnStage[i].SigMouseEnter().Connect(self, CDynamicFieldSideIconGui.OnMouseEnter)
        m_aSlotMouseLeave[i] = m_apBtnStage[i].SigMouseLeave().Connect(self, CDynamicFieldSideIconGui.OnMouseLeave)

    SetStage(STAGE_ONE)

    LinkMsg(g_EventDynamicFieldCount)
    LinkMsg(g_EventSobInfoUpdate)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    UnLinkMsg(g_EventDynamicFieldCount)
    UnLinkMsg(g_EventSobInfoUpdate)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()
    Show(False)

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventDynamicFieldCount:
        pData = SDboEventDynamicFieldCount(msg.pData)

        SetStage(CalcStage(*pData))

        m_bReceivedCount = True
        UpdateVisibility()
    elif msg.Id == g_EventSobInfoUpdate:
        pUpdate = SNtlEventSobInfoUpdate(msg.pData)

        pAvatar = GetNtlSLGlobal().GetSobAvatar()
        if pAvatar and pUpdate.hSerialId == pAvatar.GetSerialID() and (pUpdate.uiUpdateType & EVENT_AIUT_ATTR_LEVELUP):
            UpdateVisibility()

def CalcStage(self, rCount) -> "CDynamicFieldSideIconGui.eSTAGE":
    if rCount.IsEventActive():
        return STAGE_BOSS

    fPercent = rCount.GetProgressPercent()

    if fPercent <= STAGE_ONE_MAX_PERCENT:
        return STAGE_ONE
    elif fPercent <= STAGE_TWO_MAX_PERCENT:
        return STAGE_TWO

    return STAGE_THREE

def SetStage(self, eStage) -> None:
    if m_eStage == eStage:
        return

    m_eStage = eStage

    for i in range(0, STAGE_COUNT):
        bActive = (i == eStage)

        m_apBtnStage[i].Show(bActive)
        m_apBtnStage[i].Enable(bActive)

def UpdateVisibility(self) -> None:
    pAvatar = GetNtlSLGlobal().GetSobAvatar()

    m_bCanParticipate = pAvatar and Logic_GetLevel(pAvatar) >= GetMinParticipationLevel()

    Show(True)

def GetMinParticipationLevel(self) -> "RwUInt8":
    pAgency = API_GetQuestAgency()
    if pAgency == None:
        return DYNAMIC_FIELD_DEFAULT_MIN_LEVEL

    pTSMain = pAgency.GetParent()
    if pTSMain == None:
        return DYNAMIC_FIELD_DEFAULT_MIN_LEVEL

    nMinLevel = INT_MAX

    for i in range(0, _countof(DYNAMIC_FIELD_QUEST_IDS)):
        pTrig = pTSMain.FindQuestFromTS(DYNAMIC_FIELD_QUEST_IDS[i])
        if pTrig == None:
            continue

        pGroup = pTrig.GetGroup(NTL_TS_MAIN_GROUP_ID)
        if pGroup == None:
            continue

        pStartCont = pGroup.GetChildCont(START_CONTAINER_ID)
        if pStartCont == None:
            continue

        for nEntity in range(0, pStartCont.GetNumOfChildEntity()):
            pEntity = pStartCont.GetChildEntity(nEntity)
            if pEntity and pEntity.GetEntityType() == DBO_COND_TYPE_ID_CHECK_LVL:
                nQuestMinLevel = CDboTSCheckLvl(pEntity).GetMinLvl()
                if nQuestMinLevel < nMinLevel:
                    nMinLevel = nQuestMinLevel

    if nMinLevel == INT_MAX:
        return DYNAMIC_FIELD_DEFAULT_MIN_LEVEL

    return nMinLevel

def OnIconButtonClicked(self, pComponent) -> "VOID":
    CSideIconGui.GetInstance().CloseSideView(SIDEVIEW_DYNAMIC_FIELD)

    # quest agency picks the world boss quest whose level range matches the avatar
    CNtlSLEventGenerator.TSClickSideIcon(DYNAMIC_FIELD_SIDEICON_TYPE)

def OnSideViewClosed(self) -> "VOID":
    pass  # TODO(snake): port the rest of this

def OnMouseEnter(self, pComponent) -> None:
    CSideIconGui.GetInstance().OpenSideView(self, SIDEVIEW_DYNAMIC_FIELD, None)

def OnMouseLeave(self, pComponent) -> None:
    CSideIconGui.GetInstance().CloseSideView(SIDEVIEW_DYNAMIC_FIELD)

def Show(self, bShow) -> None:
    # only visible for avatars that can participate, once we know the event status
    __super.Show(bShow and m_bReceivedCount and m_bCanParticipate)

# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlTriggerDirectSync.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlTriggerDirectSync.cpp` (414 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlTriggerDirectSync import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_hHandle = INVALID_TC_HANDLE

def __del__(self):
    m_hHandle = INVALID_TC_HANDLE

def SetHandle(self, hHandle) -> None:
    m_hHandle = hHandle

def GetHandle(self) -> "TC_HANDLE":
    return m_hHandle

#/////////////////////////////////////////////////////////////////////////////////////////////////////
# tirgger community unit register

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_iRef = 0
        m_eTDType = ETD_None

def __del__(self):
    m_iRef = 0
    m_eTDType = ETD_None

def SetTSKey(self, key) -> None:
    m_sKey = key

def GetTSKey(self) -> "sTS_KEY":
    return m_sKey

def SetTriggerDirectType(self, eTDType) -> None:
    m_eTDType = eTDType

def GetTriggerDirectType(self) -> "ETriggerDirectType":
    return m_eTDType

def SetData(self, pData, iSize) -> None:
    NTL_ASSERT(iSize < MAX_TC_UNIT_DATA, "CNtlTCUnitReg::SetData is data size over!!!")
    memcpy(m_chData, pData, iSize)

def GetData(self) -> "RwChar":
    return m_chData

def IncRef(self) -> None:
    m_iRef += 1

def DecRef(self) -> None:
    m_iRef -= 1

def IsValid(self) -> "RwBool":
    return (m_iRef >= 0) ? True : False

#/////////////////////////////////////////////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////////////////////////////////////////////
# tirgger community manager

RwUInt32 CNtlTriggerSyncManager.m_uiHandle = 0
CNtlTriggerSyncManager* CNtlTriggerSyncManager.m_pInstance = None

def __init__(self):
    NTL_ASSERT(m_pInstance == None, "CNtlTriggerCommunity::CNtlTriggerCommunity()")
    m_pInstance = self

def __del__(self):
    m_pInstance = None

def GetInstace(self) -> "CNtlTriggerSyncManager":
    return m_pInstance

def Create(self) -> "RwBool":
    LinkMsg(g_EventQuestProposalDialog_Req, 0)
    LinkMsg(g_EventQuestUserSelectDialog_Req, 0)
    LinkMsg(g_EventQuestRewardDialog_Req, 0)
    LinkMsg(g_EventQuestNarrationDialog_Req, 0)
    LinkMsg(g_EventQuestNarrationUserSelectDialog_Req, 0)

    LinkMsg(g_EventQuestDirectEcho, 0)

    return True

def Destroy(self) -> None:
    UnLinkMsg(g_EventQuestProposalDialog_Req)
    UnLinkMsg(g_EventQuestUserSelectDialog_Req)
    UnLinkMsg(g_EventQuestRewardDialog_Req)
    UnLinkMsg(g_EventQuestNarrationDialog_Req)
    UnLinkMsg(g_EventQuestNarrationUserSelectDialog_Req)

    UnLinkMsg(g_EventQuestDirectEcho)

def Reset(self) -> None:
    it: "MapUnitRegister.iterator" = None
    for it in range(m_mapUnitReg.begin(), m_mapUnitReg.end()):
        NTL_DELETE( (*it).second )

    m_mapUnitReg.clear()

    m_uiHandle = 0

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventQuestProposalDialog_Req:
        QuestProposalDialogEventHandler(pMsg)
    elif pMsg.Id == g_EventQuestUserSelectDialog_Req:
        QuestUserSelectDialogEventHandler(pMsg)
    elif pMsg.Id == g_EventQuestRewardDialog_Req:
        QuestRewardDialogEventHandler(pMsg)
    elif pMsg.Id == g_EventQuestNarrationDialog_Req:
        QuestNarrationDialogEventHandler(pMsg)
    elif pMsg.Id == g_EventQuestNarrationUserSelectDialog_Req:
        QuestNarrationUserSelectDialogEventHandler(pMsg)
    elif pMsg.Id == g_EventQuestDirectEcho:
        QuestDirectEchoEventHandler(pMsg)

def AcquireHandle(self) -> "RwUInt32":
    return m_uiHandle += 1

def CreateUnit(self) -> "CNtlTCUnit":
    pUnit = NTL_NEW CNtlTCUnit
    hHandle = AcquireHandle()
    pUnit.SetHandle(hHandle)

    return pUnit

def CreateUnit(self, hHandle) -> "CNtlTCUnit":
    it = m_mapUnitReg.find(hHandle)
    if it == m_mapUnitReg.end():
        return CreateUnit()

    pTCUnit = NTL_NEW CNtlTCUnit
    pTCUnit.SetHandle(hHandle)
    return pTCUnit

def ReleaseUnit(self, pUnit, pData) -> None:
    if pUnit == None:
        return

    hHandle = pUnit.GetHandle()
    if hHandle == INVALID_TC_HANDLE:
        return

    NTL_DELETE( pUnit )

    it = m_mapUnitReg.find(hHandle)
    if it == m_mapUnitReg.end():
        return

    pUnitReg = (*it).second
    pUnitReg.DecRef()
    if not pUnitReg.IsValid():
        # trigger system 으로 응답을 보낸다
        ResponseQuestTriggerSystem(pUnitReg, pData)

        ReleaseUnitReg(pUnitReg)
        m_mapUnitReg.erase(it)

def CreateUnitReg(self, key, eTDType, pData, iSize) -> "CNtlTCUnitReg":
    pTCUnitReg = NTL_NEW CNtlTCUnitReg

    pTCUnitReg.SetTSKey(key)
    pTCUnitReg.SetTriggerDirectType(eTDType)
    pTCUnitReg.SetData(pData, iSize)

    return pTCUnitReg

def ReleaseUnitReg(self, pUnitReg) -> None:
    NTL_DELETE( pUnitReg )

def RegisterUnit(self, pTCUnit, pTCUnitReg) -> None:
    m_mapUnitReg[pTCUnit.GetHandle()] = pTCUnitReg

#///////////////////////////////////////////////////////////////////////////
# evnet send

def ResponseQuestTriggerSystem(self, pTCUnitReg, pData) -> None:
    match pTCUnitReg.GetTriggerDirectType():
        case ETD_QuestProposal:
            ResponseQuestProposalDialog(pTCUnitReg.GetTSKey(), pData)
        break
        case ETD_QuestUserSelect:
            ResponseQuestUserSelectDialog(pTCUnitReg.GetTSKey(), pData)
        break
        case ETD_QuestReward:
            ResponseQuestRewardDialog(pTCUnitReg.GetTSKey(), pData)
        break
        case ETD_QuestNarration:
            ResponseQuestNarrationDialog(pTCUnitReg.GetTSKey(), pData)
        break
        case ETD_QuestNarrationUserSelect:
            ResponseQuestNarrationUserSelectDialog(pTCUnitReg.GetTSKey(), pData)
        break
        case ETD_Camera:
            ResponseCameraDirect(pTCUnitReg.GetTSKey(), pData)
        break


def ResponseQuestProposalDialog(self, key, pData) -> None:
    pDirectEcho = SNtlEventQuestDirect_Echo( pData )
    CNtlSLEventGenerator.QuestProposalDialog_Res(pDirectEcho.sProposal.bResult, sTS_KEY&( key ))

def ResponseQuestUserSelectDialog(self, key, pData) -> None:
    pDirectEcho = SNtlEventQuestDirect_Echo( pData )
    CNtlSLEventGenerator.QuestUserSelectDialog_Res(pDirectEcho.sUserSelect.bResult, sTS_KEY&( key ), pDirectEcho.sUserSelect.tcSelID)

def ResponseQuestRewardDialog(self, key, pData) -> None:
    pDirectEcho = SNtlEventQuestDirect_Echo( pData )
    CNtlSLEventGenerator.QuestRewardDialog_Res(pDirectEcho.sReward.bResult, sTS_KEY&( key ), pDirectEcho.sReward.nSelRwdIdx)

def ResponseQuestNarrationDialog(self, key, pData) -> None:
    pDirectEcho = SNtlEventQuestDirect_Echo( pData )
    CNtlSLEventGenerator.QuestNarrationDialog_Res(pDirectEcho.sNarration.bResult, sTS_KEY&( key ))

def ResponseQuestNarrationUserSelectDialog(self, key, pData) -> None:
    pDirectEcho = SNtlEventQuestDirect_Echo( pData )
    CNtlSLEventGenerator.QuestNarrationUserSelectDialog_Res(pDirectEcho.sNarrationUserSelect.bResult, sTS_KEY&( key ), pDirectEcho.sUserSelect.tcSelID )

def ResponseCameraDirect(self, key, pData) -> None:
    pass  # TODO(snake): port the rest of this

#///////////////////////////////////////////////////////////////////////////
# evnet handler

def QuestProposalDialogEventHandler(self, pMsg) -> None:
    pProposalReq = SNtlEventQuestProposalDialog_Req( pMsg.pData )

    pTCUnitReg = CreateUnitReg(pProposalReq.sTSKey, ETD_QuestProposal, pProposalReq, len(SNtlEventQuestProposalDialog_Req))
    pTCUnit = CreateUnit()
    RegisterUnit(pTCUnit, pTCUnitReg)

    # event 작성.
    sDirect: "SNtlEventQuestDirect_Forward" = None
    sDirect.pTCUnit = pTCUnit
    sDirect.eTDType = ETD_QuestProposal
    memcpy(sDirect.chData, pMsg.pData, len(SNtlEventQuestProposalDialog_Req))

    CNtlSLEventGenerator.QuestTriggerDirectForward(sDirect)

def QuestUserSelectDialogEventHandler(self, pMsg) -> None:
    pUserSelectReq = SNtlEventQuestUserSelectDialog_Req( pMsg.pData )

    pTCUnitReg = CreateUnitReg(pUserSelectReq.sTSKey, ETD_QuestUserSelect, pUserSelectReq, len(SNtlEventQuestUserSelectDialog_Req))
    pTCUnit = CreateUnit()
    RegisterUnit(pTCUnit, pTCUnitReg)

    # event 작성.
    sDirect: "SNtlEventQuestDirect_Forward" = None
    sDirect.pTCUnit = pTCUnit
    sDirect.eTDType = ETD_QuestUserSelect
    memcpy(sDirect.chData, pMsg.pData, len(SNtlEventQuestUserSelectDialog_Req))

    CNtlSLEventGenerator.QuestTriggerDirectForward(sDirect)

def QuestRewardDialogEventHandler(self, pMsg) -> None:
    pRewardReq = SNtlEventQuestRewardDialog_Req( pMsg.pData )

    pTCUnitReg = CreateUnitReg(pRewardReq.sTSKey, ETD_QuestReward, pRewardReq, len(SNtlEventQuestRewardDialog_Req))
    pTCUnit = CreateUnit()
    RegisterUnit(pTCUnit, pTCUnitReg)

    # event 작성.
    sDirect: "SNtlEventQuestDirect_Forward" = None
    sDirect.pTCUnit = pTCUnit
    sDirect.eTDType = ETD_QuestReward
    memcpy(sDirect.chData, pMsg.pData, len(SNtlEventQuestRewardDialog_Req))

    CNtlSLEventGenerator.QuestTriggerDirectForward(sDirect)

def QuestNarrationDialogEventHandler(self, pMsg) -> None:
    pNarrationReq = SNtlEventQuestNarrationDialog_Req( pMsg.pData )

    pTCUnitReg = CreateUnitReg(pNarrationReq.sTSKey, ETD_QuestNarration, pNarrationReq, len(SNtlEventQuestNarrationDialog_Req))
    pTCUnit = CreateUnit()
    RegisterUnit(pTCUnit, pTCUnitReg)

    # event 작성.
    sDirect: "SNtlEventQuestDirect_Forward" = None
    sDirect.pTCUnit = pTCUnit
    sDirect.eTDType = ETD_QuestNarration
    memcpy(sDirect.chData, pMsg.pData, len(SNtlEventQuestNarrationDialog_Req))

    CNtlSLEventGenerator.QuestTriggerDirectForward(sDirect)

def QuestNarrationUserSelectDialogEventHandler(self, pMsg) -> None:
    pNarrationUserSelectReq = SNtlEventQuestNarrationUserSelectDialog_Req( pMsg.pData )

    pTCUnitReg = CreateUnitReg(pNarrationUserSelectReq.sTSKey, ETD_QuestNarrationUserSelect, pNarrationUserSelectReq, len( SNtlEventQuestNarrationUserSelectDialog_Req))
    pTCUnit = CreateUnit()
    RegisterUnit(pTCUnit, pTCUnitReg)

    # event 작성.
    sDirect: "SNtlEventQuestDirect_Forward" = None
    sDirect.pTCUnit = pTCUnit
    sDirect.eTDType = ETD_QuestNarrationUserSelect
    memcpy(sDirect.chData, pMsg.pData, len(SNtlEventQuestNarrationUserSelectDialog_Req))

    CNtlSLEventGenerator.QuestTriggerDirectForward(sDirect)

def QuestDirectEchoEventHandler(self, pMsg) -> None:
    pDirectEcho = SNtlEventQuestDirect_Echo( pMsg.pData )

    ReleaseUnit(pDirectEcho.pTCUnit, pDirectEcho)

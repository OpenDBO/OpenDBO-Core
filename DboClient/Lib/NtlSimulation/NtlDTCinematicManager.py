# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlDTCinematicManager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlDTCinematicManager.cpp` (1702 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlDTCinematicManager import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSysEvent import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# presentatin
from NtlPLEntity import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)

# simulation
from NtlSobFactory import *  # noqa: F403 (it is fine)
from NtlDTCinematicNode import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSob import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)
from NtlWorldConcept import *  # noqa: F403 (it is fine)
from NtlSobTriggerObject import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from InputActionMap import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobCharProxyDecoration import *  # noqa: F403 (it is fine)


CNtlDTCinematicManager* CNtlDTCinematicManager.m_pInstance = None

def __init__(self):
    NTL_ASSERT(m_pInstance == None, "CNtlDTCinematicManager::CNtlDTCinematicManager")

    m_pLayerChain = None
    m_pGroupChain = None
    m_pInstance = self

    m_fRestoreFov = 60.0
    m_bCameraAsync = False
    m_bCameraColliCheck = True
    m_bRestoreSkipSimpleMaterial = CNtlPLCharacter.GetSkipSimpleMaterial()
    m_bCinematicPossible = True
    m_bRunning = False
    m_bIsLoadScheduling = False
    m_bServerAck = False

    m_bCanSkip = False

def __del__(self):
    m_pInstance = None

def GetInstance(self) -> "CNtlDTCinematicManager":
    return m_pInstance

def Create(self) -> "RwBool":
    LinkMsg(g_EventESCinNarrationMode)
    LinkMsg(g_EventUpdateTick, 0, SLUPDATE_PRIORITY_CINEMATIC)
    LinkMsg(g_EventCinematicEcho, 0)

    return True

def Destroy(self) -> None:
    UnLinkMsg(g_EventESCinNarrationMode)
    UnLinkMsg(g_EventUpdateTick)
    UnLinkMsg(g_EventCinematicEcho)

def Update(self, fElapsed) -> None:
    if not m_bRunning:
        return

    pChain: "CNtlDTCinematicNodeChain" = None

    if not m_listUpdateChain.empty():
        it = m_listUpdateChain.begin()
        pChain = (*it)

        pChain.Update(fElapsed)

        if pChain.IsFinish():
            pChain.Exit()

            it = m_listUpdateChain.erase(it)
            if not m_listUpdateChain.empty():
                pChain = (*it)

                pChain.Enter()


    if m_listUpdateChain.empty():
        m_bRunning = False

        # instance 삭제.
        instit: "MapNodeChain.iterator" = None
        for instit in range(m_mapInstanceChain.begin(), m_mapInstanceChain.end()):
            pChain = (*instit).second

            NTL_DELETE( pChain )

        m_mapInstanceChain.clear()

    if not m_bRunning:
        Clear()

        CNtlSobCharDecorationProxy.m_bShadowCreate = True
        GetNtlGameCameraManager().SetDTNodeAttach(False)
        GetNtlGameCameraManager().SetDTAttributeRestore(True)
        GetNtlGameCameraManager().SetRoll(0.0)
        GetNtlGameCameraManager().SetFov(m_fRestoreFov)
        GetNtlGameCameraManager().EnableCollisionObj(True)
        GetNtlGameCameraManager().SetCollisionCheck(True)  # m_bCameraColliCheck
        GetNtlWorldConcept().EnableAction(True)
        GetNtlGameCameraManager().FinishUnLock()

        GetNtlSLGlobal().SetWorldUpdateAvatarPosition(True)

        CNtlCameraShakeController.ResetShakeFactor()

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventUpdateTick:
        fElapsed = *float(pMsg.pData)
        Update(fElapsed)
    elif pMsg.Id == g_EventCinematicEcho:
        CinematicEchoEventHandler(pMsg)
    elif pMsg.Id == g_EventESCinNarrationMode:
        if IsRunning() and m_bCanSkip:
            API_GetSLPacketGenerator().SendCharDirectPlayCancel()

def CinematicEchoEventHandler(self, pMsg) -> None:
    pEcho = SNtlEventCinematicEcho(pMsg.pData)
    if pEcho.hCinematic == INVALID_CINEMATIC_ID:
        return

    pEchoNode = pEcho.hCinematic

    it: "MapNodeChain.iterator" = None
    for it in range(m_mapInstanceChain.begin(), m_mapInstanceChain.end()):
        if (*it).second.GetNode() == pEchoNode:
            pEchoNode.InteractiveDirectFinish()

def Clear(self) -> None:
    m_bCanSkip = False

    if IsRunning():
        CNtlPLEventGenerator.CinematicBreak()

        if m_bServerAck:
            API_GetSLPacketGenerator().SendCharDirectPlayAck()
            m_bServerAck = False

    it: "MapNodeChain.iterator" = None
    for it in range(m_mapInstanceChain.begin(), m_mapInstanceChain.end()):
        NTL_DELETE( (*it).second )

    itsob: "ListLiveSob.iterator" = None
    for itsob in range(m_listLiveSob.begin(), m_listLiveSob.end()):
        CNtlSLEventGenerator.SobDelete((*itsob))

    itpl: "ListLivePLEntity.iterator" = None
    for itpl in range(m_listLivePLEntity.begin(), m_listLivePLEntity.end()):
        if (*itpl).bSobAttach:
            pSobObj = GetNtlSobManager().GetSobObject((*itpl).hSerialId)
            if pSobObj:
                pSobObj.GetSobProxy().DeletePLChildEffect((*itpl).pPLEntity)
        else:
            GetSceneManager().DeleteEntity((*itpl).pPLEntity)

    triit: "ListLiveTriggerObject.iterator" = None
    for triit in range(m_listLiveTriggerObject.begin(), m_listLiveTriggerObject.end()):
        hSerialId = GetNtlSobManager().GetObjectTriggerSerialFromId((*triit).uiTblId)
        CNtlSLEventGenerator.TObjectUpdateState(hSerialId, (*triit).uiTblId, (*triit).byMainState, (*triit).bySubState, 0)

    guiit: "ListLiveGui.iterator" = None
    for guiit in range(m_listLiveGui.begin(), m_listLiveGui.end()):
        CNtlSLEventGenerator.CinematicGuiCommand((*guiit).c_str(), False)

    m_listLiveTriggerObject.clear()
    m_listLiveGui.clear()

    m_mapInstanceChain.clear()
    m_listUpdateChain.clear()

    m_listLiveSob.clear()
    m_listLivePLEntity.clear()

    m_pLayerChain = None
    m_pGroupChain = None

    GetNtlSLGlobal().SetWorldUpdateAvatarPosition(True)

    CNtlSLEventGenerator.CameraControlDelete(CAMERA_CONTROL_DT)

    CNtlCameraShakeController.ResetShakeFactor()

    GetNtlWorldConcept().RemoveWorldPlayConcept(WORLD_PLAY_DIRECT)

    GetNtlResourceManager().SetLoadScheduling(m_bIsLoadScheduling)

    GetNtlSobManager().VisibleAllObject(CNtlSobManager.E_SOB_GROUP_VISIBLE_FILTER_CINEMATIC, SLCLASS_AVATAR, True)
    GetNtlSobManager().VisibleAllObject(CNtlSobManager.E_SOB_GROUP_VISIBLE_FILTER_CINEMATIC, SLCLASS_PLAYER, True)
    GetNtlSobManager().VisibleAllObject(CNtlSobManager.E_SOB_GROUP_VISIBLE_FILTER_CINEMATIC, SLCLASS_VEHICLE, True)

    CNtlPLEventGenerator.CinematicBalloonHide()

    CNtlPLCharacter.SetSkipAnimUpdate(True)
    CNtlPLCharacter.SetSkipSimpleMaterial(m_bRestoreSkipSimpleMaterial)

def SetFov(self, fFov) -> None:
    m_fRestoreFov = fFov


def RegisterSob(self, hSerialId) -> None:
    m_listLiveSob.push_back(hSerialId)

def UnRegisterSob(self, hSerialId) -> None:
    it: "ListLiveSob.iterator" = None
    for it in range(m_listLiveSob.begin(), m_listLiveSob.end()):
        if (*it) == hSerialId:
            m_listLiveSob.erase(it)
            return

def RegisterPLEntity(self, hInstance, bSobAttach, hSerialId, pPLEntity) -> None:
    if pPLEntity == None:
        return

    if not pPLEntity.IsAutoDelete():
        sPLEffect: "SLivePLEffect" = None

        sPLEffect.hInstance = hInstance
        sPLEffect.bSobAttach = bSobAttach
        sPLEffect.hSerialId = hSerialId
        sPLEffect.pPLEntity = pPLEntity

        m_listLivePLEntity.push_back(sPLEffect)

def RegisterGuiCmd(self, pGuiKey) -> None:
    m_listLiveGui.push_back(pGuiKey)

def UnRegisterGuiCmd(self, pGuiKey) -> None:
    guiit: "ListLiveGui.iterator" = None
    for guiit in range(m_listLiveGui.begin(), m_listLiveGui.end()):
        if (*guiit) == pGuiKey:
            m_listLiveGui.erase(guiit)
            return


def CreateChainNode(self) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain
    m_mapInstanceChain[pChain] = pChain

    return pChain

def MakeChainViewShowHide(self, bShow, fDelayTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pViewNode = NTL_NEW CNtlDTCinematicViewNode

    pViewNode.SetData(bShow, fDelayTime)

    pChain.SetNode(pViewNode)

    return pChain

def MakeChainBalloon(self, hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fLifeTime, fDelayTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pBalloon = NTL_NEW CNtlDTCinematicBalloon

    pBalloon.SetData(hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fLifeTime, fDelayTime)

    pChain.SetNode(pBalloon)

    return pChain

def MakeChainBalloonBegin(self, hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fDelayTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pBalloon = NTL_NEW CNtlDTCinematicBalloon

    pBalloon.SetDataBegin(hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fDelayTime)

    pChain.SetNode(pBalloon)

    return pChain

def MakeChainBalloonProgress(self, hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fDelayTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pBalloon = NTL_NEW CNtlDTCinematicBalloon

    pBalloon.SetDataProgress(hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fDelayTime)

    pChain.SetNode(pBalloon)

    return pChain

def MakeChainBalloonEnd(self, hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fLifeTime, fDelayTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pBalloon = NTL_NEW CNtlDTCinematicBalloon

    pBalloon.SetDataEnd(hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fLifeTime, fDelayTime)

    pChain.SetNode(pBalloon)

    return pChain

def MakeChainBalloonSingle(self, hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fLifeTime, fDelayTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pBalloon = NTL_NEW CNtlDTCinematicBalloon

    pBalloon.SetDataSingle(hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fLifeTime, fDelayTime)

    pChain.SetNode(pBalloon)

    return pChain


def MakeChainFlash(self, pFileName, bLoop, fLifeTime, fDelayTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pFlash = NTL_NEW CNtlDTCinematicFlash

    pFlash.SetData(pFileName, bLoop, fLifeTime, fDelayTime)

    pChain.SetNode(pFlash)

    return pChain

def MakeChainMobCreate(self, hSerialId, uiTblId, vLoc, fAngleY, bShow, fDelayTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pSobNode = NTL_NEW CNtlDTCinematicSobNode
    pSobNode.SetDataMobCreate(hSerialId, uiTblId, vLoc, fAngleY, bShow, fDelayTime)

    pChain.SetNode(pSobNode)

    return pChain

def MakeChainNpcCreate(self, hSerialId, uiTblId, vLoc, fAngleY, bShow, fDelayTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pSobNode = NTL_NEW CNtlDTCinematicSobNode
    pSobNode.SetDataNpcCreate(hSerialId, uiTblId, vLoc, fAngleY, bShow, fDelayTime)

    pChain.SetNode(pSobNode)

    return pChain

def MakeChainSobDelete(self, hSerialId, fDelayTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pSobNode = NTL_NEW CNtlDTCinematicSobNode
    pSobNode.SetDataSobDelete(hSerialId, fDelayTime)

    pChain.SetNode(pSobNode)

    return pChain

def MakeChainSobMove(self, hSerialId, vDest, fDelayTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pSobNode = NTL_NEW CNtlDTCinematicSobNode
    pSobNode.SetDataSobMove(hSerialId, vDest, fDelayTime)

    pChain.SetNode(pSobNode)

    return pChain

def MakeChainSobSplineMove(self, hSerialId, vPos, bGoundMove, bRunMove, pKey, fDelayTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pSobNode = NTL_NEW CNtlDTCinematicSobNode
    pSobNode.SetDataSobSplineMove(hSerialId, vPos, bGoundMove, bRunMove, pKey, fDelayTime)

    pChain.SetNode(pSobNode)

    return pChain

def MakeChainSobTriggerObjectState(self, uiTblId, byMainState, bySubState, fDelayTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pSobNode = NTL_NEW CNtlDTCinematicSobNode
    pSobNode.SetDataSobTriggerObjectState(uiTblId, byMainState, bySubState, fDelayTime)

    pChain.SetNode(pSobNode)

    return pChain

def MakeChainSobDirectPlay(self, hSerialId, uiTblId, bTimeLoop, fLoopTime, fDelayTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pSobNode = NTL_NEW CNtlDTCinematicSobNode
    pSobNode.SetDataSobDirectPlay(hSerialId, uiTblId, bTimeLoop, fLoopTime, fDelayTime)

    pChain.SetNode(pSobNode)

    return pChain

def MakeChainSobAnimPlay(self, hSerialId, uiAnimId, bTimeLoop, fLoopTime, fDelayTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pSobNode = NTL_NEW CNtlDTCinematicSobNode
    pSobNode.SetDataSobAnimPlay(hSerialId, uiAnimId, bTimeLoop, fLoopTime, fDelayTime)

    pChain.SetNode(pSobNode)

    return pChain

def MakeChainSobAnimPlayPositionSetting(self, hSerialId, uiAnimId, bTimeLoop, fLoopTime, vPos, fDelayTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pSobNode = NTL_NEW CNtlDTCinematicSobNode
    pSobNode.SetDataSobAnimPlayPositionSetting(hSerialId, uiAnimId, bTimeLoop, fLoopTime, vPos, fDelayTime)

    pChain.SetNode(pSobNode)

    return pChain

def MakeChainSobPositionSetting(self, hSerialId, vPos, fDelayTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pSobNode = NTL_NEW CNtlDTCinematicSobNode
    pSobNode.SetDataSobPositionSetting(hSerialId, vPos, fDelayTime)

    pChain.SetNode(pSobNode)

    return pChain

def MakeChainSobDirectSetting(self, hSerialId, vDir, fDelayTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pSobNode = NTL_NEW CNtlDTCinematicSobNode
    pSobNode.SetDataSobDirectSetting(hSerialId, vDir, fDelayTime)

    pChain.SetNode(pSobNode)

    return pChain

def MakeChainPause(self, fLifeTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pPauseNode = NTL_NEW CNtlDTCinematicPauseNode
    pPauseNode.SetData(fLifeTime)

    pChain.SetNode(pPauseNode)

    return pChain

def MakeChainSobScale(self, hSerialId, fScale, fScaleTime, fDelayTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pSobNode = NTL_NEW CNtlDTCinematicSobNode
    pSobNode.SetDataSobScale(hSerialId, fScale, fScaleTime, fDelayTime)

    pChain.SetNode(pSobNode)

    return pChain

def MakeVisualEffectCreate(self, hInstance, pKey, hSerialId, pBoneName, vPos, fDelayTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pPLEffectNode = NTL_NEW CNtlDTCinematicPLEffectNode

    if hSerialId == INVALID_SERIAL_ID:
        pPLEffectNode.SetData(hInstance, pKey, vPos, fDelayTime)
    else:
        if pBoneName == None:
            pPLEffectNode.SetData(hInstance, pKey, hSerialId, vPos, fDelayTime)
        else:
            pPLEffectNode.SetData(hInstance, pKey, hSerialId, pBoneName, fDelayTime)

    pChain.SetNode(pPLEffectNode)

    return pChain

def MakeChainCameraShake(self, fWeightValue, fHeightValue, fDelayTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pShakeNode = NTL_NEW CNtlDTCinematicCameraShakeNode
    pShakeNode.SetData(fWeightValue, fHeightValue, fDelayTime)

    pChain.SetNode(pShakeNode)

    return pChain

def MakeChainCameraShakeFactor(self, fWeightValue, fHeightValue) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pShakeNode = NTL_NEW CNtlDTCinematicCameraShakeNode
    pShakeNode.SetDataShakeFactor(fWeightValue, fHeightValue)

    pChain.SetNode(pShakeNode)

    return pChain

def MakeChainCameraShakeFactorReset(self) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pShakeNode = NTL_NEW CNtlDTCinematicCameraShakeNode
    pShakeNode.SetDataShakeFactorReset()

    pChain.SetNode(pShakeNode)

    return pChain


def MakeChainFadeInOut(self, bFadeIn, fLifeTime, byRed, byGreen, byBlue, fDelayTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pFadeInOutNode = NTL_NEW CNtlDTCinematicFadeInOutNode
    pFadeInOutNode.SetData(CINEMATIC_FADEINOUT_SCREEN_PANEL, bFadeIn, fLifeTime, byRed, byGreen, byBlue, fDelayTime)

    pChain.SetNode(pFadeInOutNode)

    return pChain

def MakeChainFadeInOutTVH(self, bFadeIn, fLifeTime, byRed, byGreen, byBlue, fDelayTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pFadeInOutNode = NTL_NEW CNtlDTCinematicFadeInOutNode
    pFadeInOutNode.SetData(CINEMATIC_FADEINOUT_SHUTDOWN_TV, bFadeIn, fLifeTime, byRed, byGreen, byBlue, fDelayTime)

    pChain.SetNode(pFadeInOutNode)

    return pChain

def MakeChainSound2D(self, pFileName, fDelayTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pSound = NTL_NEW CNtlDTCinematicSoundNode
    pSound.SetData(CHANNEL_GROUP_JINGLE_MUSIC_WITHOUT_FADE, pFileName, None, fDelayTime)

    pChain.SetNode(pSound)

    return pChain

def MakeChainSound3D(self, pFileName, vPos, fDelayTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pSound = NTL_NEW CNtlDTCinematicSoundNode
    pSound.SetData(CHANNEL_GROUP_EFFECT_SOUND, pFileName, vPos, fDelayTime)

    pChain.SetNode(pSound)

    return pChain

def MakeChainSoundBGM(self, pFileName, bLoop) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pSound = NTL_NEW CNtlDTCinematicSoundNode
    pSound.SetData(CHANNEL_GROUP_BGM, pFileName, None, 0., bLoop)

    pChain.SetNode(pSound)

    return pChain

def MakeChainSoundBGMStop(self) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pSound = NTL_NEW CNtlDTCinematicBGMStop

    pChain.SetNode(pSound)

    return pChain

def MakeChainCharacterShadowOnOff(self, bOnOff) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pCharacterOpt = NTL_NEW CNtlDTCinematicCharacterOptNode
    pCharacterOpt.SetDataShoadow(bOnOff)

    pChain.SetNode(pCharacterOpt)

    return pChain

def MakeChainCharacterShowOnOff(self, hSerialId, bOnOff) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pCharacterOpt = NTL_NEW CNtlDTCinematicCharacterOptNode
    pCharacterOpt.SetDataShow(hSerialId, bOnOff)

    pChain.SetNode(pCharacterOpt)

    return pChain

def MakeChainMoonShowOnOff(self, bOnOff) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pScene = NTL_NEW CNtlDTCinematicSceneNode
    pScene.SetDataMoon(bOnOff)

    pChain.SetNode(pScene)

    return pChain


def MakeChainRainBloomLight(self, fFadeInTime, fFadeOutTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pScene = NTL_NEW CNtlDTCinematicSceneNode
    pScene.SetRainBloomLight(fFadeInTime, fFadeOutTime)

    pChain.SetNode(pScene)

    return pChain

def MakeChainRainSkyLight(self, fFadeInTime, fFadeOutTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pScene = NTL_NEW CNtlDTCinematicSceneNode
    pScene.SetRainSkyLight(fFadeInTime, fFadeOutTime)

    pChain.SetNode(pScene)

    return pChain

def MakeChainGuiCommand(self, pGuiCmd, bShow, fDelayTime) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pScene = NTL_NEW CNtlDTCinematicGuiCmdNode
    pScene.SetData(pGuiCmd, bShow, fDelayTime)

    pChain.SetNode(pScene)

    return pChain


def MakeChainServerAck(self) -> "CNtlDTCinematicNodeChain":
    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pServerAckNode = NTL_NEW CNtlDTCinematicServerAckNode
    pServerAckNode.SetData()

    pChain.SetNode(pServerAckNode)

    return pChain

def InsertChain(self, pChain) -> None:
    if m_pGroupChain == None:
        NTL_DELETE( pChain )
        return

    m_pGroupChain.AddChildChain(pChain)

    # insert instance map
    m_mapInstanceChain[pChain] = pChain

def CinematicPlayCheck(self, fStandardPosX, fStandardPosZ) -> None:
    m_bCinematicPossible = True

    vPos = GetNtlSLGlobal().GetSobAvatar().GetPosition()
    vStandardPos: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vStandardPos, fStandardPosX, vPos.y, fStandardPosZ)

    vSub: "RwV3d" = None
    RwV3dSubMacro(vSub, vStandardPos, vPos)
    fLen = RwV3dLength(vSub)

    if fLen > 400.0:
        m_bCinematicPossible = False


def CommandBegin(self, fStandardPosX, fStandardPosZ) -> None:
    Clear()

    CinematicPlayCheck(fStandardPosX, fStandardPosZ)

    if not IsCinematicPlayPossible():
        API_GetSLPacketGenerator().SendCharDirectPlayAck()
        return

    m_bIsLoadScheduling = GetNtlResourceManager().IsLoadScheduling()
    GetNtlResourceManager().SetLoadScheduling(False)

    if not GetNtlWorldConcept().IsVisiblePCInCinematic():
        GetNtlSobManager().VisibleAllObject(CNtlSobManager.E_SOB_GROUP_VISIBLE_FILTER_CINEMATIC, SLCLASS_AVATAR, False)
        GetNtlSobManager().VisibleAllObject(CNtlSobManager.E_SOB_GROUP_VISIBLE_FILTER_CINEMATIC, SLCLASS_PLAYER, False)
        GetNtlSobManager().VisibleAllObject(CNtlSobManager.E_SOB_GROUP_VISIBLE_FILTER_CINEMATIC, SLCLASS_VEHICLE, False)

    CNtlSobCharDecorationProxy.m_bShadowCreate = True

    GetNtlGameCameraManager().SetDTNodeAttach(False)
    GetNtlGameCameraManager().SetDTAttributeRestore(True)
    GetNtlGameCameraManager().SetRoll(0.0)
    GetNtlGameCameraManager().SetFov(m_fRestoreFov)
    GetNtlGameCameraManager().EnableCollisionObj(False)

    m_fRestoreFov = GetNtlGameCameraManager().GetFov()
    GetNtlGameCameraManager().SetDTAttributeRestore(False)

    m_bCameraColliCheck = GetNtlGameCameraManager().IsCollisionCheck()

    GetNtlGameCameraManager().SetCollisionCheck(False)
    GetNtlGameCameraManager().FinishLock()

    GetNtlWorldConcept().EnableAction(False)

    GetNtlSLGlobal().SetWorldUpdateAvatarPosition(False)

    GetNtlWorldConcept().AddWorldPlayConcept(WORLD_PLAY_DIRECT)

    CNtlPLCharacter.SetSkipAnimUpdate(False)

    m_bRestoreSkipSimpleMaterial = CNtlPLCharacter.GetSkipSimpleMaterial()
    CNtlPLCharacter.SetSkipSimpleMaterial(True)

def CommandEnd(self) -> None:
    if not IsCinematicPlayPossible():
        return

    if not m_listUpdateChain.empty():
        it = m_listUpdateChain.begin()
        (*it).Enter()

    m_bRunning = True

def CommandBeginLayer(self) -> None:
    if not IsCinematicPlayPossible():
        return

    pChainNode = CreateChainNode()

    m_listUpdateChain.push_back(pChainNode)
    m_pLayerChain = pChainNode

    m_mapInstanceChain[pChainNode] = pChainNode

def CommandEndLayer(self) -> None:
    if not IsCinematicPlayPossible():
        return

    m_pLayerChain = None

def CommnadBeginGroup(self) -> None:
    if not IsCinematicPlayPossible():
        return

    if m_pLayerChain:
        pChainNode = CreateChainNode()
        m_pGroupChain = pChainNode

        m_pLayerChain.AddSiblingChain(pChainNode)

        m_mapInstanceChain[pChainNode] = pChainNode

def CommnadEndGroup(self) -> None:
    if not IsCinematicPlayPossible():
        return

    m_pGroupChain = None

def CommandSiblingBegin(self) -> None:
    if not IsCinematicPlayPossible():
        return

    if m_pLayerChain:
        pChainNode = CreateChainNode()
        m_pLayerChain.AddSiblingChain(pChainNode)
        m_mapInstanceChain[pChainNode] = pChainNode

def CommandSiblingEnd(self) -> None:
    if not IsCinematicPlayPossible():
        return

def CommandCameraAsyncBegin(self) -> None:
    if not IsCinematicPlayPossible():
        return

    m_bCameraAsync = True

def CommandCameraAsyncEnd(self) -> None:
    if not IsCinematicPlayPossible():
        return

    m_bCameraAsync = False

def CommandCameraLockBegin(self) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pCameraNode = NTL_NEW CNtlDTCinematicCameraNode
    pCameraNode.SetDataLockUnLock(True, 0.0)

    pChain.SetNode(pCameraNode)

    InsertChain(pChain)

def CommandCameraLockEnd(self) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pCameraNode = NTL_NEW CNtlDTCinematicCameraNode
    pCameraNode.SetDataLockUnLock(False, 0.0)

    pChain.SetNode(pCameraNode)

    InsertChain(pChain)

def CommandViewShowHide(self, bShow, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = MakeChainViewShowHide(bShow, fDelayTime)
    InsertChain(pChain)

def CommandBalloon(self, hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fLifeTime, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = MakeChainBalloon(hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fLifeTime, fDelayTime)
    InsertChain(pChain)

def CommandBalloonBegin(self, hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = MakeChainBalloonBegin(hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fDelayTime)
    InsertChain(pChain)

def CommandBalloonProgress(self, hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = MakeChainBalloonProgress(hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fDelayTime)
    InsertChain(pChain)

def CommandBalloonEnd(self, hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fLifeTime, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = MakeChainBalloonEnd(hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fLifeTime, fDelayTime)
    InsertChain(pChain)

def CommandBalloonSingle(self, hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fLifeTime, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = MakeChainBalloonSingle(hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fLifeTime, fDelayTime)
    InsertChain(pChain)

def CommandFlash(self, pFileName, bLoop, fLifeTime, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = MakeChainFlash(pFileName, bLoop, fLifeTime, fDelayTime)
    InsertChain(pChain)


def CommandMobCreate(self, uiTblId, vLoc, fAngleY, bShow, fDelayTime) -> "SERIAL_HANDLE":
    if not IsCinematicPlayPossible():
        return INVALID_SERIAL_ID

    hSerialId = CNtlSobFactory.AcquireSerailId()

    pChain = MakeChainMobCreate(hSerialId, uiTblId, vLoc, fAngleY, bShow, fDelayTime)
    InsertChain(pChain)

    return hSerialId

def CommandNpcCreate(self, uiTblId, vLoc, fAngleY, bShow, fDelayTime) -> "SERIAL_HANDLE":
    if not IsCinematicPlayPossible():
        return INVALID_SERIAL_ID

    hSerialId = CNtlSobFactory.AcquireSerailId()

    pChain = MakeChainNpcCreate(hSerialId, uiTblId, vLoc, fAngleY, bShow, fDelayTime)
    InsertChain(pChain)

    return hSerialId

def CommandSobDelete(self, hSerialId, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = MakeChainSobDelete(hSerialId, fDelayTime)
    InsertChain(pChain)


def CommandSobMove(self, hSerialId, vDest, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = MakeChainSobMove(hSerialId, vDest, fDelayTime)
    InsertChain(pChain)

def CommandSobSplineMove(self, hSerialId, vPos, pKey, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = MakeChainSobSplineMove(hSerialId, vPos, True, True, pKey, fDelayTime)
    InsertChain(pChain)

def CommandSobSplineWalkMove(self, hSerialId, vPos, pKey, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = MakeChainSobSplineMove(hSerialId, vPos, True, False, pKey, fDelayTime)
    InsertChain(pChain)



def CommandSobSplineFlyMove(self, hSerialId, vPos, pKey, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = MakeChainSobSplineMove(hSerialId, vPos, False, True, pKey, fDelayTime)
    InsertChain(pChain)


def CommandSobTriggerObjectState(self, uiTblId, byMainState, bySubState, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = MakeChainSobTriggerObjectState(uiTblId, byMainState, bySubState, fDelayTime)
    InsertChain(pChain)

    it: "ListLiveTriggerObject.iterator" = None
    for it in range(m_listLiveTriggerObject.begin(), m_listLiveTriggerObject.end()):
        if (*it).uiTblId == uiTblId:
            return

    hSerialId = GetNtlSobManager().GetObjectTriggerSerialFromId(uiTblId)
    pSobTriObj = CNtlSobTriggerObject( GetNtlSobManager().GetSobObject(hSerialId) )
    if pSobTriObj:

        sTriObjState = pSobTriObj.GetCurrentTriggerObject()

        sTriObj: "SLiveTriggerObject" = None
        sTriObj.uiTblId = uiTblId
        sTriObj.byMainState = sTriObjState.byMainState
        sTriObj.bySubState = sTriObjState.bySubState

        m_listLiveTriggerObject.push_back(sTriObj)


def CommandSobDirectPlay(self, hSerialId, uiTblId, bTimeLoop, fLoopTime, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = MakeChainSobDirectPlay(hSerialId, uiTblId, bTimeLoop, fLoopTime, fDelayTime)
    InsertChain(pChain)


def CommandSobAnimPlay(self, hSerialId, uiAnimId, bTimeLoop, fLoopTime, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = MakeChainSobAnimPlay(hSerialId, uiAnimId, bTimeLoop, fLoopTime, fDelayTime)
    InsertChain(pChain)

def CommandSobAnimPlayPositionSetting(self, hSerialId, uiAnimId, bTimeLoop, fLoopTime, vPos, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = MakeChainSobAnimPlayPositionSetting(hSerialId, uiAnimId, bTimeLoop, fLoopTime, vPos, fDelayTime)
    InsertChain(pChain)

def CommandSobPositionSetting(self, hSerialId, vPos, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = MakeChainSobPositionSetting(hSerialId, vPos, fDelayTime)
    InsertChain(pChain)

def CommandSobDirectSetting(self, hSerialId, vDir, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = MakeChainSobDirectSetting(hSerialId, vDir, fDelayTime)
    InsertChain(pChain)

def CommandSobRotateY(self, hSerialId, fAngleY, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    mat: "RwMatrix" = None
    RwMatrixSetIdentity(mat)
    RwMatrixRotate (mat, CNtlPLGlobal.m_vYAxisV3, fAngleY, rwCOMBINEPOSTCONCAT)  # Yaw
    RwMatrixUpdate(mat)

    pChain = MakeChainSobDirectSetting(hSerialId, mat.at, fDelayTime)
    InsertChain(pChain)

def CommandSobScale(self, hSerialId, fScale, fScaleTime, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = MakeChainSobScale(hSerialId, fScale, fScaleTime, fDelayTime)
    InsertChain(pChain)

def CommandPause(self, fLifeTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = MakeChainPause(fLifeTime)
    InsertChain(pChain)

def CommandVisualEffectCreate(self, pKey, hSerialId, pBoneName, fDelayTime) -> "SERIAL_HANDLE":
    if not IsCinematicPlayPossible():
        return INVALID_SERIAL_ID

    hInstance = CNtlSobFactory.AcquireSerailId()

    pChain: "CNtlDTCinematicNodeChain" = None

    pChain = MakeVisualEffectCreate(hInstance, pKey, hSerialId, pBoneName, CNtlPLGlobal.m_vZeroV3, fDelayTime)

    InsertChain(pChain)

    return hInstance

def CommandVisualEffectCreate(self, pKey, hSerialId, vOffset, fDelayTime) -> "SERIAL_HANDLE":
    if not IsCinematicPlayPossible():
        return INVALID_SERIAL_ID

    hInstance = CNtlSobFactory.AcquireSerailId()

    pChain: "CNtlDTCinematicNodeChain" = None

    pChain = MakeVisualEffectCreate(hInstance, pKey, hSerialId, None, vOffset, fDelayTime)

    InsertChain(pChain)

    return hInstance

def CommandVisualEffectCreate(self, pKey, vWorld, fDelayTime) -> "SERIAL_HANDLE":
    if not IsCinematicPlayPossible():
        return INVALID_SERIAL_ID

    hInstance = CNtlSobFactory.AcquireSerailId()

    pChain: "CNtlDTCinematicNodeChain" = None

    pChain = MakeVisualEffectCreate(hInstance, pKey, INVALID_SERIAL_ID, None, vWorld, fDelayTime)

    InsertChain(pChain)

    return hInstance

def CommandVisualEffectDelete(self, hInstance) -> None:
    if not IsCinematicPlayPossible():
        return

    it: "ListLivePLEntity.iterator" = None
    for it in range(m_listLivePLEntity.begin(), m_listLivePLEntity.end()):
        if (*it).hInstance == hInstance:
            if (*it).bSobAttach:
                pSobObj = GetNtlSobManager().GetSobObject((*it).hSerialId)
                if pSobObj:
                    pSobObj.GetSobProxy().DeletePLChildEffect((*it).pPLEntity)
            else:
                GetSceneManager().DeleteEntity((*it).pPLEntity)

            m_listLivePLEntity.erase(it)

            return

def CommandCameraSoftActorDist(self, hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime, vLookAt, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pCameraNode = NTL_NEW CNtlDTCinematicCameraNode
    pCameraNode.SetDataSoftActorDist(hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime, vLookAt, fDelayTime, m_bCameraAsync)

    pChain.SetNode(pCameraNode)

    InsertChain(pChain)

def CommandCameraSoftActorDynamicLookAtDist(self, hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pCameraNode = NTL_NEW CNtlDTCinematicCameraNode
    pCameraNode.SetDataSoftActorDynamicLookAtDist(hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime, fDelayTime, m_bCameraAsync)

    pChain.SetNode(pCameraNode)

    InsertChain(pChain)

def CommandCameraSoftCurrentRotateX(self, fLastAngle, fInterTime, fLifeTime, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pCameraNode = NTL_NEW CNtlDTCinematicCameraNode
    pCameraNode.SetDataSoftCurrentRotateX(fLastAngle, fInterTime, fLifeTime, fDelayTime, m_bCameraAsync)

    pChain.SetNode(pCameraNode)

    InsertChain(pChain)

def CommandCameraSoftCurrentRotateY(self, fLastAngle, fInterTime, fLifeTime, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pCameraNode = NTL_NEW CNtlDTCinematicCameraNode
    pCameraNode.SetDataSoftCurrentRotateY(fLastAngle, fInterTime, fLifeTime, fDelayTime, m_bCameraAsync)

    pChain.SetNode(pCameraNode)

    InsertChain(pChain)

def CommandCameraSoftCurrentRotateZ(self, fLastAngle, fInterTime, fLifeTime, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pCameraNode = NTL_NEW CNtlDTCinematicCameraNode
    pCameraNode.SetDataSoftCurrentRotateZ(fLastAngle, fInterTime, fLifeTime, fDelayTime, m_bCameraAsync)

    pChain.SetNode(pCameraNode)

    InsertChain(pChain)

def CommandCameraSoftCurrentFov(self, fLastFov, fInterTime, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pCameraNode = NTL_NEW CNtlDTCinematicCameraNode
    pCameraNode.SetDataSoftCurrentFov(fLastFov, fInterTime, fDelayTime, m_bCameraAsync)

    pChain.SetNode(pCameraNode)

    InsertChain(pChain)

def CommandCameraSoftPause(self, fLifeTime, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pCameraNode = NTL_NEW CNtlDTCinematicCameraNode

    pCameraNode.SetDataSoftPause(fLifeTime, False, fDelayTime, m_bCameraAsync)

    pChain.SetNode(pCameraNode)

    InsertChain(pChain)

def CommandCameraSplineSelf(self, vPos, fAngleX, fAngleY, fAngleZ, pPropKey, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pCameraNode = NTL_NEW CNtlDTCinematicCameraNode
    pCameraNode.SetDataSPlineSelf(vPos, fAngleX, fAngleY, fAngleZ, pPropKey, fDelayTime, m_bCameraAsync)

    pChain.SetNode(pCameraNode)

    InsertChain(pChain)

def CommandCameraSplineSelfActor(self, hSerialId, fHeightRate, fAngleX, fAngleY, fAngleZ, pPropKey, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pCameraNode = NTL_NEW CNtlDTCinematicCameraNode
    pCameraNode.SetDataSPlineSelfActor(hSerialId, fHeightRate, fAngleX, fAngleY, fAngleZ, pPropKey, fDelayTime, m_bCameraAsync)

    pChain.SetNode(pCameraNode)

    InsertChain(pChain)

def CommandCameraSplineCurrentDynamicLookAt(self, hSerialId, fHeightOffset, pPropKey, fLifeTime, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain = NTL_NEW CNtlDTCinematicNodeChain

    pCameraNode = NTL_NEW CNtlDTCinematicCameraNode
    pCameraNode.SetDataSplineCurrentDynamicLookAt(hSerialId, fHeightOffset, pPropKey, fLifeTime, fDelayTime, m_bCameraAsync)

    pChain.SetNode(pCameraNode)

    InsertChain(pChain)

def CommandCameraShake(self, fWeightValue, fHeightValue, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain: "CNtlDTCinematicNodeChain" = None
    pChain = MakeChainCameraShake(fWeightValue, fHeightValue, fDelayTime)

    InsertChain(pChain)

def CommandCameraShakeFactor(self, fWeightValue, fHeightValue) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain: "CNtlDTCinematicNodeChain" = None
    pChain = MakeChainCameraShakeFactor(fWeightValue, fHeightValue)

    InsertChain(pChain)

def CommandCameraShakeFactorReset(self) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain: "CNtlDTCinematicNodeChain" = None
    pChain = MakeChainCameraShakeFactorReset()

    InsertChain(pChain)


def CommandFadeIn(self, fLifeTime, byRed, byGreen, byBlue, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain: "CNtlDTCinematicNodeChain" = None
    pChain = MakeChainFadeInOut(True, fLifeTime, byRed, byGreen, byBlue, fDelayTime)

    InsertChain(pChain)

def CommandFadeOut(self, fLifeTime, byRed, byGreen, byBlue, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain: "CNtlDTCinematicNodeChain" = None
    pChain = MakeChainFadeInOut(False, fLifeTime, byRed, byGreen, byBlue, fDelayTime)

    InsertChain(pChain)

def CommandFadeInTVH(self, fLifeTime, byRed, byGreen, byBlue, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain: "CNtlDTCinematicNodeChain" = None
    pChain = MakeChainFadeInOutTVH(True, fLifeTime, byRed, byGreen, byBlue, fDelayTime)

    InsertChain(pChain)

def CommandFadeOutTVH(self, fLifeTime, byRed, byGreen, byBlue, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain: "CNtlDTCinematicNodeChain" = None
    pChain = MakeChainFadeInOutTVH(False, fLifeTime, byRed, byGreen, byBlue, fDelayTime)

    InsertChain(pChain)

def CommnadSound2D(self, pFileName, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain: "CNtlDTCinematicNodeChain" = None
    pChain = MakeChainSound2D(pFileName, fDelayTime)

    InsertChain(pChain)

def CommandSound3D(self, pFileName, vPos, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain: "CNtlDTCinematicNodeChain" = None
    pChain = MakeChainSound3D(pFileName, vPos, fDelayTime)

    InsertChain(pChain)

def CommnadSoundBGM(self, pFileName, bLoop) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain: "CNtlDTCinematicNodeChain" = None
    pChain = MakeChainSoundBGM(pFileName, bLoop)

    InsertChain(pChain)

def CommnadSoundBGMStop(self) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain: "CNtlDTCinematicNodeChain" = None
    pChain = MakeChainSoundBGMStop()

    InsertChain(pChain)

def CommandCharacterShadowOnOff(self, bOnOff) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain: "CNtlDTCinematicNodeChain" = None
    pChain = MakeChainCharacterShadowOnOff(bOnOff)

    InsertChain(pChain)

def CommandCharacterShowOnOff(self, hSerialId, bOnOff) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain: "CNtlDTCinematicNodeChain" = None
    pChain = MakeChainCharacterShowOnOff(hSerialId, bOnOff)

    InsertChain(pChain)

def CommandMoonOnOff(self, bOnOff) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain: "CNtlDTCinematicNodeChain" = None
    pChain = MakeChainMoonShowOnOff(bOnOff)

    InsertChain(pChain)

def CommandRainBloomLight(self, fFadeInTime, fFadeOutTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain: "CNtlDTCinematicNodeChain" = None
    pChain = MakeChainRainBloomLight(fFadeInTime, fFadeOutTime)

    InsertChain(pChain)

def CommandRainSkyLight(self, fFadeInTime, fFadeOutTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain: "CNtlDTCinematicNodeChain" = None
    pChain = MakeChainRainSkyLight(fFadeInTime, fFadeOutTime)

    InsertChain(pChain)

def CommandGuiCmd(self, pGuiCmd, bShow, fDelayTime) -> None:
    if not IsCinematicPlayPossible():
        return

    pChain: "CNtlDTCinematicNodeChain" = None
    pChain = MakeChainGuiCommand(pGuiCmd, bShow, fDelayTime)

    InsertChain(pChain)

def CommandServerAck(self) -> None:
    if not IsCinematicPlayPossible():
        return

    m_bServerAck = True

    pChain: "CNtlDTCinematicNodeChain" = None
    pChain = MakeChainServerAck()

    InsertChain(pChain)

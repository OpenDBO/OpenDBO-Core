# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptPVP.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptPVP.cpp` (198 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlWorldConceptPVP import *  # noqa: F403 (it is fine)
from NtlWorldConcept import *  # noqa: F403 (it is fine)

# sound
from NtlSoundEventGenerator import *  # noqa: F403 (it is fine)
from GUISoundDefine import *  # noqa: F403 (it is fine)

# presentation
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLVisualDeclear import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobPlayer import *  # noqa: F403 (it is fine)


def __init__(self):
    ZeroMemory(m_FreeBattleInfo, len(FreeBattleInfo))
    m_FreeBattleInfo.hFreePvPTarget = INVALID_SERIAL_ID

def __del__(self):
    DestroyFreePvPMark()

def Update(self, fElapsedTime) -> None:
    match m_iWorldState:
        case WORLD_STATE_ENTER:
            if m_FreeBattleInfo.pCharacter == None:
                CreateFreePvPMark()

        if m_FreeBattleInfo.pCharacter:
            # PVP 마크(심판 캐릭터)의 등장 부분. 알파값과 Ink를 조절한다.
            byAlpha = ((RwReal)255*m_fStateTime/2.0)
            m_FreeBattleInfo.pCharacter.SetAlpha(byAlpha)

            fThickness = (DEFAULT_INK_THICKNESS*m_fStateTime/2.0)
            m_FreeBattleInfo.pCharacter.SetInkThickness(fThickness)

        m_fStateTime += fElapsedTime

        if m_fStateTime >= 2.0:
            if m_FreeBattleInfo.pCharacter:
                m_FreeBattleInfo.pCharacter.SetAlpha(255)
                m_FreeBattleInfo.pCharacter.SetInkThickness(DEFAULT_INK_THICKNESS)

            ChangeState(WORLD_STATE_IDLE)

        break
        case WORLD_STATE_IDLE:
            break
        case WORLD_STATE_EXIT:
            if m_FreeBattleInfo.pCharacter:
                # PVP 마크(심판 캐릭터)의 소멸 부분
                byAlpha = 255 - ((RwReal)255*m_fStateTime/2.0)
                m_FreeBattleInfo.pCharacter.SetAlpha(byAlpha)

                fThickness = DEFAULT_INK_THICKNESS - (DEFAULT_INK_THICKNESS*m_fStateTime/2.0)
                m_FreeBattleInfo.pCharacter.SetInkThickness(fThickness)
        else:
            ChangeState(WORLD_STATE_NONE)

        m_fStateTime += fElapsedTime
        if m_fStateTime >= 2.0:
            DestroyFreePvPMark()
            ChangeState(WORLD_STATE_NONE)
        break

def CreateFreePvPMark(self) -> None:
    if m_FreeBattleInfo.pCharacter == None:
        sParam: "SPLCharacterCreateParam" = None
        sParam.pPos = m_FreeBattleInfo.vFreePvPPos
        sParam.uiSerialId = INVALID_SERIAL_ID
        sParam.bPcFlag = False
        sParam.uiClass = 0
        sParam.uiRace = 0
        sParam.uiGender = 0
        sParam.uiFaceType = 0
        sParam.uiHeadType = 0
        sParam.uiHeadColorType = 0
        sParam.uiSkinColorType = 0
        sParam.bNotShadingFlag = False

        m_FreeBattleInfo.pCharacter = CNtlPLCharacter(GetSceneManager().CreateEntity(PLENTITY_CHARACTER, NTL_VID_FREEPVP_MARK, sParam))
        NTL_ASSERT(m_FreeBattleInfo.pCharacter, "CNtlWorldConcept::CreateFreePvPMark is NULL  : " << NTL_VID_FREEPVP_MARK)

        # If the marker character fails to load, this block runs again every frame: create the boundary only once.
        if not m_FreeBattleInfo.pBoundEffect:
            m_FreeBattleInfo.pBoundEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_FREEPVP_BOUND_EFFECT)
        if m_FreeBattleInfo.pBoundEffect:
            m_FreeBattleInfo.pBoundEffect.SetPosition(m_FreeBattleInfo.vFreePvPPos)

    if m_FreeBattleInfo.pCharacter:
        sHStuff: "SWorldHeightStuff" = None
        Logic_GetWorldHeight(m_FreeBattleInfo.vFreePvPPos, sHStuff)
        m_FreeBattleInfo.vFreePvPPos.y = sHStuff.fFinialHeight

        m_FreeBattleInfo.pCharacter.SetPosition(m_FreeBattleInfo.vFreePvPPos)

        if m_FreeBattleInfo.pBoundEffect:
            m_FreeBattleInfo.pBoundEffect.SetPosition(m_FreeBattleInfo.vFreePvPPos)

def DestroyFreePvPMark(self) -> None:
    if m_FreeBattleInfo.pCharacter:
        GetSceneManager().DeleteEntity(m_FreeBattleInfo.pCharacter)
        m_FreeBattleInfo.pCharacter = None

    # The boundary can exist even when the marker character failed to load.
    if m_FreeBattleInfo.pBoundEffect:
        GetSceneManager().DeleteEntity(m_FreeBattleInfo.pBoundEffect)
        m_FreeBattleInfo.pBoundEffect = None

def SetPvpName(self, hTarget) -> None:
    if hTarget == INVALID_SERIAL_ID:
        return

    pSob = GetNtlSobManager().GetSobObject(hTarget)
    if not pSob:
        return  # the duel target can leave visibility before the end notification arrives

    NTL_ASSERT(pSob.GetClassID() == SLCLASS_PLAYER, "It is not sob player")

    # to do

def ChangeState(self, iState) -> None:
    CNtlWorldConceptController.ChangeState(iState)

    match iState:
        case WORLD_STATE_ENTER:
            CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_START_PVP_BGM)
            #
            # sNtlSoundPlayParameta tSoundParam;
            # tSoundParam.iChannelGroup	= CHANNEL_GROUP_JINGLE_MUSIC_WITHOUT_FADE;
            # tSoundParam.pcFileName		= GSD_JINGLE_PVP_START;
            # GetSoundManager()->Play(&tSoundParam);
            break
        case WORLD_STATE_EXIT:
            hFreePvPTarget = m_FreeBattleInfo.hFreePvPTarget
            m_FreeBattleInfo.hFreePvPTarget = INVALID_SERIAL_ID

            SetPvpName(hFreePvPTarget)

            CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_END_PVP_BGM)

            tSoundParam: "sNtlSoundPlayParameta" = None
            tSoundParam.iChannelGroup = CHANNEL_GROUP_JINGLE_MUSIC_WITHOUT_FADE
            tSoundParam.pcFileName = GSD_JINGLE_PVP_END
            GetSoundManager().Play(tSoundParam)
            break

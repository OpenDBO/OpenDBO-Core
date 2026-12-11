# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DBODirectorIndicate.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/DBODirectorIndicate.cpp` (196 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from DBODirectorIndicate import *  # noqa: F403 (it is fine)

from WorldSoundDefine import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlInstanceEffect import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLVisualDeclear import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)

DESTORY_DIST = 5.0 ///< 이펙트 소멸 거리
DIRECTOR_FADE_TIME = 1.0

def __init__(self, pPLCharacter):
    m_pCharacter = pPLCharacter
    m_pDirectorEffect = None
    m_pTargetEffect = None
    m_bUpdate = False

    ZeroMemory(m_vTargetPos, len(m_vTargetPos))

def __del__(self):
    Destory()

def Create(self) -> "RwBool":
    if not m_pCharacter:
        return False

    return True

def Destory(self) -> "VOID":
    if m_pDirectorEffect:
        m_pDirectorEffect.Destroy()
        m_pDirectorEffect = None

    if m_pTargetEffect:
        m_pTargetEffect.Destroy()
        m_pTargetEffect = None

    m_bUpdate = False

def Update(self, fElapsedTime) -> "RwBool":
    if not m_pCharacter or not m_pDirectorEffect or not m_bUpdate:
        return False

    UpdateDirection()
    CalcDistance()

    return True

def HandleEvents(self, pMsg) -> "VOID":
    if pMsg.Id == g_EventDirectionNfy:
        pData = pMsg.pData

        if pData.bCreate:
            if m_pTargetEffect:
                CNtlSLEventGenerator.SLDirection_Nfy(False, m_vTargetPos)

            CreateDirector()
            CreateTargetEffect()
            m_vTargetPos = pData.vLoc
            m_vTargetPos.y = 0.0
            SetTargetEffectPos(m_vTargetPos)
            m_bUpdate = True
        else:  # 이펙트 삭제 이벤트
            Destory()
    elif pMsg.Id == g_EventTMQCleintState:
        pEvent = SNtlEventTMQServerState( pMsg.pData )

        if pEvent.uiState == WORLD_STATE_TMQ_CLOSE or pEvent.uiState == WORLD_STATE_TMQ_FAIL:
            Destory()
    elif pMsg.Id == g_EventWorldChange:
        pWorldChange = SNtlEventWorldChange(pMsg.pData)

        if pWorldChange.bWorldChange:
            Destory()

# 방향 지시 이펙트를 생성한다.
def CreateDirector(self) -> "RwBool":
    if not m_pCharacter:
        return False

    if not m_pDirectorEffect:
        m_pDirectorEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_DIRECTOR_EFFECT)

    return True

def CreateTargetEffect(self) -> "RwBool":
    if not m_pTargetEffect:
        m_pTargetEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_DIRECTOR_MARK)

    return True

# 타겟과의 거리가 지정거리보다 가까워지면 이펙트를 삭제한다.
def CalcDistance(self) -> "RwBool":
    if not m_pCharacter:
        return False

    # NOTE : 타겟의 위치에는 Y값이 없다. (이벤트에서 안날려준다)
    vCharPos = m_pCharacter.GetPosition()
    vCharPos.y = 0.0
    vDistance = m_vTargetPos - vCharPos
    fDist = CNtlMath.MathRwV3dSquaredLength(vDistance)
    if fDist < DESTORY_DIST * DESTORY_DIST:
        # 미니맵 표시를 없애기 위해서 삭제 이벤트를 날려준다
        CNtlSLEventGenerator.SLDirection_Nfy(False, m_vTargetPos)

        tSoundParam: "sNtlSoundPlayParameta" = None
        tSoundParam.iChannelGroup = CHANNEL_GROUP_JINGLE_MUSIC
        tSoundParam.pcFileName = WORLD_SOUND_CHECKPOINT
        tSoundParam.fXPos = m_vTargetPos.x
        tSoundParam.fYPos = m_vTargetPos.y
        tSoundParam.fZPos = m_vTargetPos.z

        GetSoundManager().Play(tSoundParam)

    return True

def UpdateDirection(self) -> "VOID":
    if not m_pCharacter:
        return

    vTargetDir = m_vTargetPos - m_pCharacter.GetPosition()
    RwV3dNormalize(vTargetDir, vTargetDir)
    vRight: "RwV3d" = None
    RwV3dCrossProduct(vRight, vTargetDir, YAxis)

    matDir: "RwMatrix" = None
    RwMatrixSetIdentity(matDir)
    *RwMatrixGetRight(matDir) = vRight
    *RwMatrixGetUp(matDir) = YAxis
    *RwMatrixGetAt(matDir) = vTargetDir
    *RwMatrixGetPos(matDir) = m_pCharacter.GetPosition()
    RwMatrixUpdate(matDir)

    m_pDirectorEffect.SetMatrix(matDir)

def SetTargetEffectPos(self, vPos) -> "VOID":
    if not m_pTargetEffect:
        return

    # 서버로부터 내려오는 좌표는 Y좌표가 없다. 클라이언트에서 직접 계산한다.
    fHeight = 0.0
    vNormal = ZeroAxis
    GetSceneManager().GetWorldHeight(vPos, fHeight, vNormal)
    vPos.y = fHeight

    m_pTargetEffect.SetPosition(vPos)

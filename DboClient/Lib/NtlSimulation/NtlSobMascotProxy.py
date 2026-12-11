# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobMascotProxy.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobMascotProxy.cpp` (299 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobMascotProxy import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# presentation
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlCharacterData import *  # noqa: F403 (it is fine)
from NtlPLPropertyContainer import *  # noqa: F403 (it is fine)
from NtlPLCharacterProperty import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)
from NtlTypeAnimData import *  # noqa: F403 (it is fine)

# simulation
from NtlSob import *  # noqa: F403 (it is fine)


def __init__(self):
    m_pCharacter = None
    m_bResLoaded = False
    m_bVisible = True

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, uiCompType) -> "RwBool":
    return CNtlSobProxy.Create(uiCompType)

def Destroy(self) -> None:
    DeletePLEntity()

    CNtlSobProxy.Destroy()

def Update(self, fElapsed) -> None:
    # keep the model hidden until its clump is loaded so it never pops in at the origin
    if m_pCharacter and not m_bResLoaded and m_pCharacter.GetCharScheduleResInfo().bLoadComplete:
        m_bResLoaded = True
        m_pCharacter.SetVisible(m_bVisible)

    CNtlSobProxy.Update(fElapsed)

def CreatePLEntity(self, pModelKey) -> "RwBool":
    DeletePLEntity()

    if pModelKey == None or pModelKey[0] == '\0':
        return False

    # creating a character without its property crashes the scene manager
    if CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_CHARACTER, pModelKey) == None:
        DBO_WARNING_MESSAGE("Mascot model has no character property: " << pModelKey)
        return False

    vPos = m_pSobObj.GetPosition()

    sParam: "SPLCharacterCreateParam" = None
    sParam.pPos = vPos
    sParam.uiSerialId = m_pSobObj.GetSerialID()
    sParam.bPcFlag = False
    sParam.uiClass = 0
    sParam.uiRace = 0
    sParam.uiGender = 0
    sParam.uiFaceType = 0
    sParam.uiHeadType = 0
    sParam.uiHeadColorType = 0
    sParam.uiSkinColorType = 0
    sParam.bNotShadingFlag = False
    sParam.bIsAdult = False

    m_pCharacter = CNtlPLCharacter(GetSceneManager().CreateEntity(PLENTITY_CHARACTER, pModelKey, sParam))
    if m_pCharacter == None:
        DBO_WARNING_MESSAGE("Failed to create mascot model: " << pModelKey)
        return False

    m_strModel = pModelKey
    m_pCharacter.SetSerialID(m_pSobObj.GetSerialID())
    m_pCharacter.SetPicking(False)

    # stored until the clump loads and applied before the first animation, so the appear
    # animation spawns its effects (a hidden character skips them)
    m_pCharacter.SetVisible(m_bVisible)
    m_bResLoaded = False

    return True

def DeletePLEntity(self) -> None:
    if m_pCharacter:
        GetSceneManager().DeleteEntity(m_pCharacter)
        m_pCharacter = None

    m_bResLoaded = False

def AddWorld(self) -> None:
    if m_pCharacter:
        m_pCharacter.AddWorld()

def RemoveWorld(self) -> None:
    if m_pCharacter:
        m_pCharacter.RemoveWorld()

def SetPosition(self, pPos) -> None:
    if m_pCharacter:
        m_pCharacter.SetPosition(pPos)

def SetDirection(self, pDir) -> None:
    # CNtlPLCharacter::SetDirection adds to the current angle, so set the angle directly
    if m_pCharacter:
        m_pCharacter.SetAngleY(CNtlMath.LineToAngleY(pDir))

def SetAngleY(self, fAngle) -> None:
    if m_pCharacter:
        m_pCharacter.SetAngleY(fAngle)

def SetDeltaAngleY(self, fAngle) -> None:
    if m_pCharacter:
        m_pCharacter.SetAngleY(m_pCharacter.GetAngleY() + fAngle)

def SetScale(self, fScale) -> None:
    if m_pCharacter:
        m_pCharacter.SetScale(fScale)

def SetAlpha(self, byAlpha) -> None:
    if m_pCharacter:
        m_pCharacter.SetAlpha(byAlpha)

def SetBaseAnimation(self, uiAnimKey, bLoop, fStartTime) -> None:
    if m_pCharacter:
        m_pCharacter.SetBaseAnimation(uiAnimKey, fStartTime, bLoop)

def IsExistBaseAnimation(self, uiAnimKey) -> "RwBool":
    if m_pCharacter:
        return m_pCharacter.IsExistAnim(uiAnimKey)

    return False

def GetBaseAnimationKey(self) -> "RwUInt32":
    if m_pCharacter:
        return m_pCharacter.GetCurBaseAnimKey()

    return INVALID_GRAPHIC_ANIMATION_ID

def IsBaseAnimationEnd(self) -> "RwBool":
    if m_pCharacter:
        return m_pCharacter.GetBaseCurrentAnimEnd()

    return True

def SetAnimSpeed(self, fAniSpeed) -> None:
    if m_pCharacter:
        m_pCharacter.SetAnimSpeed(fAniSpeed)

def GetAnimSpeed(self) -> "RwReal":
    if m_pCharacter:
        return m_pCharacter.GetAnimSpeed()

    return 1.0

def GetAnimPlayTime(self, uiAnimKey) -> "RwReal":
    pProperty = CNtlPLCharacterProperty(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_CHARACTER, m_strModel.c_str()))
    if pProperty == None:
        return 0.0

    pAnimData = pProperty.GetAnimTable().Get(uiAnimKey)
    return pAnimData ? pAnimData.fPlayTime : 0.0

def CreatePLChildEffect(self, pKey, vOffset, bIgnoreVisible=False */, bApplyRotate=False */) -> "CNtlPLEntity":
    pPLEntity = CNtlSobProxy.CreatePLChildEffect(pKey, bIgnoreVisible)
    if pPLEntity == None or m_pCharacter == None:
        return pPLEntity

    Helper_AttachWorldPos(m_pCharacter, pPLEntity, vOffset, bApplyRotate)

    return pPLEntity

def GetPLMainEntity(self) -> "CNtlPLEntity":
    return m_pCharacter

def GetBonePosition(self, pBoneName) -> "RwV3d":
    if m_pCharacter:
        pMat = m_pCharacter.GetBoneMatrix(pBoneName)
        if pMat:
            return pMat.pos

    return m_pSobObj.GetPosition()

def GetPLEntityHeight(self) -> "RwReal":
    if m_pCharacter:
        return m_pCharacter.GetHeight()

    return 0.0

def GetPLEntityWidth(self) -> "RwReal":
    if m_pCharacter:
        return m_pCharacter.GetWidth()

    return 0.0

def GetPLEntityDepth(self) -> "RwReal":
    if m_pCharacter:
        return m_pCharacter.GetDepth()

    return 0.0

def GetPLEntityBaseScale(self) -> "RwReal":
    if m_pCharacter:
        return m_pCharacter.GetBaseScale()

    return 1.0

def GetScale(self) -> "RwReal":
    if m_pCharacter:
        return m_pCharacter.GetScale()

    return 1.0

def EnableVisible(self, bEnable) -> None:
    if m_bVisible == bEnable:
        return

    m_bVisible = bEnable

    if m_pCharacter:
        m_pCharacter.SetVisible(bEnable)

    CNtlSobProxy.EnableVisible(bEnable)

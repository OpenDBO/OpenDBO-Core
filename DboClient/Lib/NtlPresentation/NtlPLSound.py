# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLSound.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLSound.cpp` (477 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLSound import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlPLEntityFreeList import *  # noqa: F403 (it is fine)
from NtlSoundManager import *  # noqa: F403 (it is fine)
from NtlSoundEventGenerator import *  # noqa: F403 (it is fine)

# #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)

from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)

# #endif


def __init__(self):
    SetLayer(PLENTITY_LAYER_SOUND)
    SetClassType(PLENTITY_SOUND)
    SetFlags(NTL_PLEFLAG_NOT_PROPERTY_USED)

    # #ifdef dNTL_WORLD_TOOL_MODE

    m_pNtlPLObj = None

    # #endif

    m_Volume = 1.0
    m_RadiusMin = 10.0
    m_RadiusMax = 50.0
    m_hSound = INVALID_SOUND_HANDLE
    ZeroMemory(m_SoundFileName, len(m_SoundFileName))

def __del__(self):
    # #ifdef dNTL_WORLD_TOOL_MODE

    if m_pNtlPLObj:
        GetSceneManager().DeleteEntity(m_pNtlPLObj)

    # #endif

def new(size) -> "void* CNtlPLSound.operator":
    NTL_FUNCTION("CNtlPLSound::operator new")

    NTL_RETURN(CNtlPLEntityFreeList.Alloc(PLENTITY_SOUND))

def delete(pObj) -> "void CNtlPLSound.operator":
    CNtlPLEntityFreeList.Free(PLENTITY_SOUND, pObj)

def SetVision(self, _Flag) -> "VOID":
    # #ifdef dNTL_WORLD_TOOL_MODE

    if _Flag:
        if not m_pNtlPLObj:
            Param: "SPLEntityCreateParam" = None
            Param.pPos = m_Pos

            m_pNtlPLObj = CNtlPLObject(GetSceneManager().CreateEntity(PLENTITY_OBJECT, "TEXT_SOUND", Param))
            DBO_ASSERT(m_pNtlPLObj, "Entity create failed.")

            m_pNtlPLObj.SetFadeEnable(False)

            RpNtlClumpSetData(m_pNtlPLObj.GetClump(), self)
    else:
        if m_pNtlPLObj:
            GetSceneManager().DeleteEntity(m_pNtlPLObj)
            m_pNtlPLObj = None

    # #endif

def Create(self, pParam) -> "RwBool":
    NTL_FUNCTION("CNtlPLSound::Create")

    # #ifdef dNTL_WORLD_TOOL_MODE

    if dGET_CUR_PALETTE() == ePM_SE:
        m_pNtlPLObj = CNtlPLObject(GetSceneManager().CreateEntity(PLENTITY_OBJECT, "TEXT_SOUND", pParam))
        DBO_ASSERT(m_pNtlPLObj, "Entity create failed.")

        m_pNtlPLObj.SetFadeEnable(False)

        RpNtlClumpSetData(m_pNtlPLObj.GetClump(), self)

    # #endif

    CNtlMath.MathRwV3dAssign(m_Pos, pParam.pPos.x, pParam.pPos.y, pParam.pPos.z)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlPLSound::Destroy")

    # #ifdef dNTL_WORLD_TOOL_MODE

    if m_pNtlPLObj:
        GetSceneManager().DeleteEntity(m_pNtlPLObj)
        m_pNtlPLObj = None

    # #endif

    if m_hSound != INVALID_SOUND_HANDLE:
        GetSoundManager().Stop(m_hSound)
        m_hSound = INVALID_SOUND_HANDLE

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "RwBool":
    NTL_FUNCTION("CNtlPLSound::Update")

    NTL_RETURN(True)

def Render(self) -> "RwBool":
    NTL_FUNCTION("CNtlPLSound::Render")

    NTL_RETURN(True)

def PlaySound(self, pFileName) -> "RwInt32":
    strcpy_s(m_SoundFileName, len(m_SoundFileName), pFileName)

    BGMPath = "Environment\\"
    FileName = pFileName
    BGMPath += pFileName

    tSoundParam: "sNtlSoundPlayParameta" = None
    tSoundParam.iChannelGroup = CHANNEL_GROUP_OBJECT_MUSIC
    tSoundParam.pcFileName = BGMPath.c_str()
    tSoundParam.bLoop = True
    tSoundParam.fVolume = m_Volume
    tSoundParam.fXPos = m_Pos.x
    tSoundParam.fYPos = m_Pos.y
    tSoundParam.fZPos = m_Pos.z
    tSoundParam.fMinDistance = m_RadiusMin
    tSoundParam.fMaxDistance = m_RadiusMax

    iResult = GetSoundManager().Play(tSoundParam)
    m_hSound = tSoundParam.hHandle

    return iResult

def PlayEffectSound(self, pFileName, bLoop, nVolume, fDistance, fDecayDist, fPitch) -> "RwInt32":
    # NOTE : Sound files for effects are only present in the Sound \ Effect subfolder.
    strSoundPath = "Effect\\"
    strSoundPath += pFileName
    #DBO_WARNING_MESSAGE("Play Sound: " << strSoundPath.c_str());

    strcpy_s(m_SoundFileName, len(m_SoundFileName), strSoundPath.c_str())

    m_Volume = nVolume / 100.0

    tSoundParam: "sNtlSoundPlayParameta" = None
    tSoundParam.iChannelGroup = CHANNEL_GROUP_EFFECT_SOUND
    tSoundParam.pcFileName = strSoundPath.c_str()
    tSoundParam.bLoop = bLoop
    tSoundParam.fVolume = m_Volume
    tSoundParam.fPitch = fPitch
    tSoundParam.fMinDistance = fDistance
    tSoundParam.fMaxDistance = fDecayDist

    iResult = GetSoundManager().Play(tSoundParam)
    m_hSound = tSoundParam.hHandle

    return iResult

def ControlVolume(self, Value2Append) -> "VOID":
    m_Volume += Value2Append
    CLAMP(m_Volume, 0.0, 1.0)
    GetSoundManager().SetChannelVolume(m_hSound, m_Volume)

def ControlRadiusMin(self, Value2Append) -> "VOID":
    if m_hSound != INVALID_SOUND_HANDLE:
        GetSoundManager().Stop(m_hSound)
        m_hSound = INVALID_SOUND_HANDLE

    BGMPath = "Environment\\"
    FileName = m_SoundFileName
    BGMPath += FileName

    m_RadiusMin += Value2Append

    if m_RadiusMin > m_RadiusMax:
        m_RadiusMin = (m_RadiusMax - 0.1)

    CLAMP(m_RadiusMin, 1.0, dGET_WORLD_PARAM().WorldSectorSize)

    tSoundParam: "sNtlSoundPlayParameta" = None
    tSoundParam.iChannelGroup = CHANNEL_GROUP_OBJECT_MUSIC
    tSoundParam.pcFileName = BGMPath.c_str()
    tSoundParam.bLoop = True
    tSoundParam.fVolume = m_Volume
    tSoundParam.fXPos = m_Pos.x
    tSoundParam.fYPos = m_Pos.y
    tSoundParam.fZPos = m_Pos.z
    tSoundParam.fMinDistance = m_RadiusMin
    tSoundParam.fMaxDistance = m_RadiusMax

    GetSoundManager().Play(tSoundParam)
    m_hSound = tSoundParam.hHandle

def ControlRadiusMax(self, Value2Append) -> "VOID":
    m_RadiusMax += Value2Append

    if m_RadiusMax < m_RadiusMin:
        m_RadiusMax = (m_RadiusMin + 0.1)

    CLAMP(m_RadiusMax, 1.0, dGET_WORLD_PARAM().WorldSectorSize)
    GetSoundManager().SetMinMaxDistance(m_hSound, m_RadiusMin, m_RadiusMax)

def SetProperty(self, pProperty) -> "RwBool":
    NTL_FUNCTION("CNtlPLSound::SetProperty")

    #strcpy_s(m_SoundFileName, 32, const_cast<CNtlPLProperty*>(pProperty)->GetName());

    NTL_RETURN(True)

def GetPosition(self) -> "RwV3d":
    return m_Pos
    #
    # RwV3d vPos = { 0.f, 0.f, 0.f };
    #
    # #ifdef dNTL_WORLD_TOOL_MODE
    #
    # vPos = m_pNtlPLObj->GetPosition();
    #
    # #endif
    #
    # return vPos;

def SetPosition(self, pPos) -> None:

    # #ifdef dNTL_WORLD_TOOL_MODE
    if m_pNtlPLObj:
        m_pNtlPLObj.SetPosition(pPos)
    # #endif

    CNtlMath.MathRwV3dAssign(m_Pos, pPos.x, pPos.y, pPos.z)

    if m_hSound != INVALID_SOUND_HANDLE:
        GetSoundManager().SetSoundPosition(m_hSound, m_Pos.x, m_Pos.y, m_Pos.z)

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    SetLayer(PLENTITY_LAYER_SOUND)
    SetClassType(PLENTITY_SOUND_BGM)
    SetFlags(NTL_PLEFLAG_NOT_PROPERTY_USED)

    m_Radius = 50.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def new(size) -> "void* CNtlPLSoundBGM.operator":
    NTL_FUNCTION("CNtlPLSound::operator new")

    NTL_RETURN(CNtlPLEntityFreeList.Alloc(PLENTITY_SOUND_BGM))

def delete(pObj) -> "void CNtlPLSoundBGM.operator":
    CNtlPLEntityFreeList.Free(PLENTITY_SOUND_BGM, pObj)

def PlaySound(self, pFileName) -> "RwInt32":
    strcpy_s(m_SoundFileName, len(m_SoundFileName), pFileName)

    BGMPath = "BGM\\"
    BGMPath += m_SoundFileName

    CNtlSoundEventGenerator.SendRangeBGM_AddList(m_hSound, BGMPath.c_str(), m_Radius, m_Pos)

    if m_hSound == INVALID_SOUND_HANDLE:
        return SOUNDRESULT_NOT_CREATED_SOUND
    return SOUNDRESULT_OK

def ControlRadiusMin(self, Value2Append) -> "VOID":
    m_Radius += Value2Append

    CLAMP(m_Radius, 1.0, dGET_WORLD_PARAM().WorldSectorSize)

    m_RadiusMin = m_RadiusMax = m_Radius

    if m_hSound != INVALID_SOUND_HANDLE:
        BGMPath = "Environment\\"
        BGMPath += m_SoundFileName
        CNtlSoundEventGenerator.SendRangeBGM_ChangeParam(m_hSound, BGMPath.c_str(), m_Radius, m_Pos)

def ControlRadiusMax(self, Value2Append) -> "VOID":
    m_Radius += Value2Append

    CLAMP(m_Radius, 1.0, dGET_WORLD_PARAM().WorldSectorSize)

    m_RadiusMin = m_RadiusMax = m_Radius

    if m_hSound != INVALID_SOUND_HANDLE:
        BGMPath = "Environment\\"
        BGMPath += m_SoundFileName
        CNtlSoundEventGenerator.SendRangeBGM_ChangeParam(m_hSound, BGMPath.c_str(), m_Radius, m_Pos)

def ControlVolume(self, Value2Append) -> "VOID":
    pass  # TODO(snake): port the rest of this
    # 	m_Volume += Value2Append;
    # 	CLAMP(m_Volume, 0.0f, 1.0f);
    # 	GetSoundManager()->SetChannelVolume(m_hSound, m_Volume);

def SetVision(self, _Flag) -> "VOID":
    # #ifdef dNTL_WORLD_TOOL_MODE

    if _Flag:
        if not m_pNtlPLObj:
            Param: "SPLEntityCreateParam" = None
            Param.pPos = m_Pos

            m_pNtlPLObj = CNtlPLObject(GetSceneManager().CreateEntity(PLENTITY_OBJECT, "TEXT_SOUND", Param))
            DBO_ASSERT(m_pNtlPLObj, "Entity create failed.")

            m_pNtlPLObj.SetFadeEnable(False)

            RpNtlClumpSetData(m_pNtlPLObj.GetClump(), self)
    else:
        if m_pNtlPLObj:
            GetSceneManager().DeleteEntity(m_pNtlPLObj)
            m_pNtlPLObj = None

    # #endif

def SetPosition(self, pPos) -> None:

    # #ifdef dNTL_WORLD_TOOL_MODE
    if m_pNtlPLObj:
        m_pNtlPLObj.SetPosition(pPos)
    # #endif

    CNtlMath.MathRwV3dAssign(m_Pos, pPos.x, pPos.y, pPos.z)

    if m_hSound != INVALID_SOUND_HANDLE:
        BGMPath = "BGM\\"
        BGMPath += m_SoundFileName
        CNtlSoundEventGenerator.SendRangeBGM_ChangeParam(m_hSound, BGMPath.c_str(), m_Radius, m_Pos)

def Create(self, pParam) -> "RwBool":
    NTL_FUNCTION("CNtlPLSound::Create")

    # #ifdef dNTL_WORLD_TOOL_MODE

    if dGET_CUR_PALETTE() == ePM_SE:
        m_pNtlPLObj = CNtlPLObject(GetSceneManager().CreateEntity(PLENTITY_OBJECT, "TEXT_SOUND", pParam))
        DBO_ASSERT(m_pNtlPLObj, "Entity create failed.")

        m_pNtlPLObj.SetFadeEnable(False)

        RpNtlClumpSetData(m_pNtlPLObj.GetClump(), self)

    # #endif

    CNtlMath.MathRwV3dAssign(m_Pos, pParam.pPos.x, pParam.pPos.y, pParam.pPos.z)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlPLSoundBGM::Destroy")

    # #ifdef dNTL_WORLD_TOOL_MODE

    if m_pNtlPLObj:
        GetSceneManager().DeleteEntity(m_pNtlPLObj)
        m_pNtlPLObj = None

    # #endif

    if m_hSound != INVALID_SOUND_HANDLE:
        CNtlSoundEventGenerator.SendRangeBGM_DelList(m_hSound)
        m_hSound = INVALID_SOUND_HANDLE

    NTL_RETURNVOID()

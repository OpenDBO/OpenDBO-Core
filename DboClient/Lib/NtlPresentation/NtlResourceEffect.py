# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlResourceEffect.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlResourceEffect.cpp` (238 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlResourceEffect.cpp
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************
from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from ..ntlresourceeffect import *  # noqa: F403 (it is fine)

from NtlResourceParticleSystem import *  # noqa: F403 (it is fine)
from NtlResourceMeshSystem import *  # noqa: F403 (it is fine)
from NtlResourceBeamSystem import *  # noqa: F403 (it is fine)
from NtlResourceHurricaneSystem import *  # noqa: F403 (it is fine)
from NtlResourceLightningSystem import *  # noqa: F403 (it is fine)
from NtlResourceDecalSystem import *  # noqa: F403 (it is fine)
from NtlResourcePostEffectSystem import *  # noqa: F403 (it is fine)
from NtlResourceLineSystem import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)

from NtlAnimEventData import *  # noqa: F403 (it is fine)

RwUInt32 CNtlResourceEffect.m_nVersion
RwBool CNtlResourceEffect.m_bUpdateBoundingSphere = False

def __init__(self, strName):
    SetName(strName)
    ##ifdef RWDEBUG		// uncommented by daneos, otherwise the effects wont work
    m_bShow = True
    ##endif

    m_fScaleForTool = 1.0
    ZeroMemory(m_abyVersion18Value, len(m_abyVersion18Value))

def __del__(self):
    Destroy()


#------------------------------------------------------------------
#	FuncName	: Destroy
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Destroy(self) -> "RwBool":
    if not m_svResourceSystem.empty():
        it: "svdef_ResourceComponentSystem.iterator" = None
        for it in range(m_svResourceSystem.begin(), m_svResourceSystem.end()):
            NTL_DELETE(*it)
        m_svResourceSystem.clear()

    return True


#------------------------------------------------------------------
#	FuncName	: CreateResourceSystem
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def CreateResourceSystem(self, nType, strName) -> "CNtlResourceComponentSystem":
    pResourceSystem = None
    match nType:
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_PARTICLE:
                pass  # TODO(snake): port the rest of this
        pResourceSystem = NTL_NEW CNtlResourceParticleSystem(strName)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_MESH:
                pass  # TODO(snake): port the rest of this
        pResourceSystem = NTL_NEW CNtlResourceMeshSystem(strName)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_BEAM:
                pass  # TODO(snake): port the rest of this
        pResourceSystem = NTL_NEW CNtlResourceBeamSystem(strName)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_HURRICANE:
                pass  # TODO(snake): port the rest of this
        pResourceSystem = NTL_NEW CNtlResourceHurricaneSystem(strName)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_LIGHTNING:
                pass  # TODO(snake): port the rest of this
        pResourceSystem = NTL_NEW CNtlResourceLightningSystem(strName)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_DECAL:
                pass  # TODO(snake): port the rest of this
        pResourceSystem = NTL_NEW CNtlResourceDecalSystem(strName)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_POST_EFFECT:
                pass  # TODO(snake): port the rest of this
        pResourceSystem = NTL_NEW CNtlResourcePostEffectSystem(strName)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_LINE:
                pass  # TODO(snake): port the rest of this
        pResourceSystem = NTL_NEW CNtlResourceLineSystem(strName)
        break
    NTL_ASSERTE(pResourceSystem)
    return pResourceSystem


#------------------------------------------------------------------
#	FuncName	: GetResourceSystem
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def GetResourceSystem(self, strSystemName) -> "CNtlResourceComponentSystem":
    it: "svdef_ResourceComponentSystem.iterator" = None
    for it in range(m_svResourceSystem.begin(), m_svResourceSystem.end()):
        if _stricmp((*it).GetSystemName(), strSystemName) == 0:
            return (*it)
    return None

#------------------------------------------------------------------
#	FuncName	: ResetSubSystem
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def ResetSubSystem(self) -> None:
    it: "svdef_ResourceComponentSystem.iterator" = None
    for it in range(m_svResourceSystem.begin(), m_svResourceSystem.end()):
        (*it).m_bSubSystem = False

    for it in range(m_svResourceSystem.begin(), m_svResourceSystem.end()):
        if (*it).GetSystemType() == CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_PARTICLE:
            pResourceParticleSystem = (*it)
            if pResourceParticleSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGPRTEMITTER) and not pResourceParticleSystem.m_strSubSystem.empty():
                pResourceComponentSystem = GetResourceSystem(pResourceParticleSystem.m_strSubSystem.c_str())
                NTL_ASSERTE(pResourceComponentSystem.GetSystemType() == CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_PARTICLE)

                pResourceComponentSystem.m_bSubSystem = True


#------------------------------------------------------------------
#	FuncName	: Load
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Load(self, pFile) -> "RwBool":
    if not pFile:
        return False

    nSystemCount: "RwInt32" = None
    fread(nSystemCount, len(RwInt32), 1, pFile)

    if nSystemCount > 0:
        strName = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
        for i in range(0, nSystemCount):

            nSystemType: "RwInt32" = None
            fread(nSystemType, len(RwInt32), 1, pFile)  # 1

            length: "RwInt32" = None
            fread(length, len(RwInt32), 1, pFile)  # 14

            memset(strName, 0, NTL_MAX_DIR_PATH)
            fread(strName, len(RwChar) * length, 1, pFile)  # mark_pa_01_01

            pResourceSystem = CNtlResourceEffect.CreateResourceSystem(nSystemType, strName)

            if pResourceSystem.Load(pFile):
                m_svResourceSystem.push_back(pResourceSystem)
            else:
                NTL_DELETE(pResourceSystem)


    # Sound
    if CNtlResourceEffect.m_nVersion >= 0x00000018:
        fread(m_EffectSound, len(SEffectSoundEx), 1, pFile)

        # not sure what hthis could be
        fread(m_abyVersion18Value, len(m_abyVersion18Value), 1, pFile)

        #	DBO_WARNING_MESSAGE("a: " << (int)unknown[0] << " b: " << (int)unknown[1] << " c: " << (int)unknown[2] << " d: " << (int)unknown[3]);
    elif CNtlResourceEffect.m_nVersion >= 0x00000014:
        fread(m_EffectSound, len(SEffectSoundEx), 1, pFile)
    else:
        fread(m_EffectSound, len(SEffectSound), 1, pFile)

    fread(m_EffectBoundingSphere, len(SEffectBoundingSphere), 1, pFile)

    return True

def IsAutoDelete(self) -> "RwBool":
    for each(CNtlResourceComponentSystem* pSystem in m_svResourceSystem)
        # If one is a loop, the whole effect is a loop effect.
        if pSystem and pSystem.m_bEternity:
            return False

    return True

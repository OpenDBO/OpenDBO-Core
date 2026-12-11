# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLXMLScriptHelper.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLXMLScriptHelper.cpp` (325 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLXMLScriptHelper import *  # noqa: F403 (it is fine)

import atlbase  # surely this is on PyPI
import comutil  # surely this is on PyPI

from NtlPLHelpers import *  # noqa: F403 (it is fine)
from NtlSoundDefines import *  # noqa: F403 (it is fine)

WCHAR CNtlPLXMLScriptHelper.wBuf[128] = [0,]
char CNtlPLXMLScriptHelper.szBuf[128] = [0,]

def __init__(self):
    ZeroMemory(wBuf, len(wBuf))
    ZeroMemory(szBuf, len(szBuf))

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SaveTMQEvent(self, pElemEvent, pEventTMQ) -> "RwBool":
    if not pElemEvent or not pEventTMQ:
        return False

    SaveAttribute(pElemEvent, L"TYPE", pEventTMQ.eAnimCinematicEventType)

    return True

def LoadTMQEvent(self, pNodeEvent, pEventTMQ) -> "RwBool":
    if not pNodeEvent or not pEventTMQ:
        return False

    ZeroMemory(szBuf, len(szBuf))

    GetTextWithAttributeName(pNodeEvent, "TYPE", szBuf, len(szBuf))
    pEventTMQ.eAnimCinematicEventType = atoi(szBuf)

    return True

def SaveAlphaEvent(self, pElemEvent, pEventAlpha) -> "RwBool":
    if not pElemEvent or not pEventAlpha:
        return False

    SaveAttribute(pElemEvent, L"START_ALPHA", pEventAlpha.nStartAlpha)
    SaveAttribute(pElemEvent, L"DEST_ALPHA", pEventAlpha.nDestAlpha)
    SaveAttribute(pElemEvent, L"LIFE_TIME", pEventAlpha.fLifeTime)
    SaveAttribute(pElemEvent, L"FADE_TIME", pEventAlpha.fFadeTime)
    SaveAttribute(pElemEvent, L"TYPE", pEventAlpha.eAlphaEventType)
    SaveAttribute(pElemEvent, L"ATOMIC", pEventAlpha.bfAtomicList)

    return True

def LoadAlphaEvent(self, pNodeEvent, pEventAlpha) -> "RwBool":
    if not pNodeEvent or not pEventAlpha:
        return False

    GetTextWithAttributeName(pNodeEvent, "START_ALPHA", szBuf, len(szBuf))
    pEventAlpha.nStartAlpha = atoi(szBuf)

    GetTextWithAttributeName(pNodeEvent, "DEST_ALPHA", szBuf, len(szBuf))
    pEventAlpha.nDestAlpha = atoi(szBuf)

    GetTextWithAttributeName(pNodeEvent, "LIFE_TIME", szBuf, len(szBuf))
    pEventAlpha.fLifeTime = atof(szBuf)

    GetTextWithAttributeName(pNodeEvent, "FADE_TIME", szBuf, len(szBuf))
    pEventAlpha.fFadeTime = atof(szBuf)

    GetTextWithAttributeName(pNodeEvent, "TYPE", szBuf, len(szBuf))
    pEventAlpha.eAlphaEventType = (SEventAlpha.EAlphaEventType)atoi(szBuf)

    GetTextWithAttributeName(pNodeEvent, "ATOMIC", szBuf, len(szBuf))
    pEventAlpha.bfAtomicList = atoi(szBuf)

    return True

def SaveExplosionEvent(self, pElemEvent, pEventExplosion) -> "RwBool":
    if not pElemEvent or not pEventExplosion:
        return False

    SaveAttribute(pElemEvent, L"TYPE", pEventExplosion.eType)

    return True

def LoadExplosionEvent(self, pNodeEvent, pEventExplosion) -> "RwBool":
    if not pNodeEvent or not pEventExplosion:
        return False

    GetTextWithAttributeName(pNodeEvent, "TYPE", szBuf, len(szBuf))
    pEventExplosion.eType = atoi(szBuf)

    return True

def SaveSoundEvent(self, pElemEvent, pEventSound) -> "RwBool":
    if not pElemEvent or not pEventSound:
        return False

    SaveAttribute(pElemEvent, L"SOUNDFILE", pEventSound.chSoundName)
    SaveAttribute(pElemEvent, L"SOUNDFILE2", pEventSound.chSoundName2)
    SaveAttribute(pElemEvent, L"SOUNDFILE3", pEventSound.chSoundName3)
    SaveAttribute(pElemEvent, L"SOUNDFILE4", pEventSound.chSoundName4)
    SaveAttribute(pElemEvent, L"TYPE", pEventSound.eSoundType)
    SaveAttribute(pElemEvent, L"LOOP", pEventSound.bLoop)
    SaveAttribute(pElemEvent, L"VOL", pEventSound.fSoundVolume)
    SaveAttribute(pElemEvent, L"DIST", pEventSound.fSoundDist)
    SaveAttribute(pElemEvent, L"DECAY", pEventSound.fSoundDecayDist)
    SaveAttribute(pElemEvent, L"PITCH", pEventSound.fSoundPitchMin)
    SaveAttribute(pElemEvent, L"PITCH_MAX", pEventSound.fSoundPitchMax)

    return True

def LoadSoundEvent(self, pNodeEvent, pEventSound) -> "RwBool":
    if not pNodeEvent or not pEventSound:
        return False

    if GetTextWithAttributeName(pNodeEvent, "SOUNDFILE", szBuf, len(szBuf)):
        strcpy_s(pEventSound.chSoundName, szBuf)

    if GetTextWithAttributeName(pNodeEvent, "SOUNDFILE2", szBuf, len(szBuf)):
        strcpy_s(pEventSound.chSoundName2, szBuf)

    if GetTextWithAttributeName(pNodeEvent, "SOUNDFILE3", szBuf, len(szBuf)):
        strcpy_s(pEventSound.chSoundName3, szBuf)

    if GetTextWithAttributeName(pNodeEvent, "SOUNDFILE4", szBuf, len(szBuf)):
        strcpy_s(pEventSound.chSoundName4, szBuf)

    if GetTextWithAttributeName(pNodeEvent, "TYPE", szBuf, len(szBuf)):
        pEventSound.eSoundType = atoi(szBuf)

    if GetTextWithAttributeName(pNodeEvent, "LOOP", szBuf, len(szBuf)):
        pEventSound.bLoop = atoi(szBuf)

    if GetTextWithAttributeName(pNodeEvent, "VOL", szBuf, len(szBuf)):
        if atof(szBuf) > 0.0:
            pEventSound.fSoundVolume = atof(szBuf)

    if GetTextWithAttributeName(pNodeEvent, "DIST", szBuf, len(szBuf)):
        if atof(szBuf) > 0.0:
            pEventSound.fSoundDist = atof(szBuf)

    if GetTextWithAttributeName(pNodeEvent, "DECAY", szBuf, len(szBuf)):
        if atof(szBuf) > 0.0:
            pEventSound.fSoundDecayDist = atof(szBuf)

    if GetTextWithAttributeName(pNodeEvent, "PITCH", szBuf, len(szBuf)):
        if atof(szBuf) > 0.0:
            pEventSound.fSoundPitchMin = atof(szBuf)

    if GetTextWithAttributeName(pNodeEvent, "PITCH_MAX", szBuf, len(szBuf)):
        if atof(szBuf) > 0.0:
            pEventSound.fSoundPitchMax = atof(szBuf)

    return True

def SaveEffectEvent(self, pElemEvent, pEventVisualEffect) -> "RwBool":
    if not pElemEvent or not pEventVisualEffect:
        return False

    SaveAttribute(pElemEvent, L"NAME", pEventVisualEffect.chEffectName)
    SaveAttribute(pElemEvent, L"BONE_TYPE", pEventVisualEffect.eBoneType)
    SaveAttribute(pElemEvent, L"BONE", pEventVisualEffect.chBoneName)
    SaveAttribute(pElemEvent, L"POS", pEventVisualEffect.vOffSetPos)
    SaveAttribute(pElemEvent, L"ATTACH", pEventVisualEffect.bAttach)
    SaveAttribute(pElemEvent, L"ATTACH_BONE", pEventVisualEffect.bAttachBone)
    SaveAttribute(pElemEvent, L"APPLY_SCALE", pEventVisualEffect.bApplyScale)
    SaveAttribute(pElemEvent, L"PROJECTILE", pEventVisualEffect.bProjectileType)

    return True

def LoadEffectEvent(self, pNodeEvent, pEventEffect) -> "RwBool":
    if not pNodeEvent or not pEventEffect:
        return False

    szEffectName = [0,]
    szBoneType = [0,]
    szBoneName = [0,]
    szOffsetPos = [0,]
    szAttachBone = [0,]
    szApplyScale = [0,]
    szProjectile = [0,]
    szAttach = [0,]


    GetTextWithAttributeName(pNodeEvent, "NAME", szEffectName, len(szEffectName))
    GetTextWithAttributeName(pNodeEvent, "BONE_TYPE", szBoneType, len(szBoneType))
    GetTextWithAttributeName(pNodeEvent, "BONE", szBoneName, len(szBoneName))
    GetTextWithAttributeName(pNodeEvent, "POS", szOffsetPos, len(szOffsetPos))
    GetTextWithAttributeName(pNodeEvent, "ATTACH_BONE", szAttachBone, len(szAttachBone))
    GetTextWithAttributeName(pNodeEvent, "PROJECTILE", szProjectile, len(szProjectile))

    sprintf(pEventEffect.chEffectName, "%s", szEffectName)
    pEventEffect.eBoneType = atoi(szBoneType)
    sprintf(pEventEffect.chBoneName, "%s", szBoneName)
    pEventEffect.vOffSetPos = Helper_String2V3D(szOffsetPos)
    pEventEffect.bAttachBone = atoi(szAttachBone)
    pEventEffect.bProjectileType = atoi(szProjectile)

    if GetTextWithAttributeName(pNodeEvent, "APPLY_SCALE", szApplyScale, len(szApplyScale)):
        pEventEffect.bApplyScale = atoi(szApplyScale)

    if GetTextWithAttributeName(pNodeEvent, "ATTACH", szAttach, len(szAttach)):
        pEventEffect.bAttach = atoi(szAttach)

    return True

def SaveAttribute(self, pElem, szKey, nInt) -> None:
    swprintf_s(wBuf, L"%d", nInt)
    pElem.setAttribute(szKey, wBuf)

def SaveAttribute(self, pElem, szKey, nInt) -> None:
    SaveAttribute(pElem, szKey, nInt)

def SaveAttribute(self, pElem, szKey, fFloat) -> None:
    swprintf_s(wBuf, L"%.2f", fFloat)
    pElem.setAttribute(szKey, wBuf)

def SaveAttribute(self, pElem, szKey, szChar) -> None:
    USES_CONVERSION
    pElem.setAttribute(szKey, A2W(szChar))

def SaveAttribute(self, pElem, szKey, v3d) -> None:
    Helper_V3D2StringU(wBuf, v3d)
    pElem.setAttribute(szKey, wBuf)

def SaveAttribute(self, pElem, szKey, v2d) -> None:
    Helper_V2D2StringU(wBuf, v2d)
    pElem.setAttribute(szKey, wBuf)

def SaveAttribute(self, pElem, szKey, rgba) -> None:
    Helper_RGBA2String(wBuf, rgba)
    pElem.setAttribute(szKey, wBuf)

def SaveAnimData(self, pElemAnimData, pAnimData) -> "RwBool":
    if not pElemAnimData or not pAnimData:
        return False

    SaveAttribute(pElemAnimData, L"KEYID", pAnimData.uiAnimKey)
    SaveAttribute(pElemAnimData, L"FILE", pAnimData.strAnimName.c_str())
    SaveAttribute(pElemAnimData, L"PLAYTIME", pAnimData.fPlayTime)
    SaveAttribute(pElemAnimData, L"FLAG", pAnimData.flagAnim)

    return True

def LoadAnimData(self, pNodeAnimData, pAnimData) -> "RwBool":
    if not pNodeAnimData or not pAnimData:
        return False

    if GetTextWithAttributeName(pNodeAnimData,"KEYID", szBuf, len(szBuf)):
        pAnimData.uiAnimKey = atoi(szBuf)

    if GetTextWithAttributeName(pNodeAnimData,"FILE", szBuf, len(szBuf)):
        pAnimData.strAnimName = szBuf

    if GetTextWithAttributeName(pNodeAnimData,"PLAYTIME", szBuf, len(szBuf)):
        pAnimData.fPlayTime = atof(szBuf)

    if GetTextWithAttributeName(pNodeAnimData, "FLAG", szBuf, len(szBuf)):
        pAnimData.flagAnim = atoi(szBuf)

    return True

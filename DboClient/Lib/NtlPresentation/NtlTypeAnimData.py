# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlTypeAnimData.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlTypeAnimData.cpp` (334 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlTypeAnimData import *  # noqa: F403 (it is fine)

def __del__(self):
    Destroy()

def Create(self) -> None:
    pass  # TODO(snake): port the rest of this
    #m_strFilePath = strFilePath;
    #Add(COMMON_NORMAL_IDLE_LOOP, "A_HFI_F_Idle1.anm");

#
# .anm Resource 해제
def Destroy(self) -> None:
    stAnimMapIT = m_mapTypeAnim.begin()
    endAnimMapIT = m_mapTypeAnim.end()
    while True:  # was: for(;stAnimMapIT != endAnimMapIT;)  TODO(snake): figure out what this loop does
        pTypeAnimData = stAnimMapIT.second
        if pTypeAnimData:
            NTL_DELETE(pTypeAnimData)

        stAnimMapIT += 1

    m_mapTypeAnim.clear()


#
# Key값으로 vaule를 생성을 한다. 초기 생성시에만 사용
# \param strAnimName Animation 파일 이름
# \return STypeAnimData
def Add(self, uiKey, strAnimName) -> "STypeAnimData":
    # 중복 데이터가 들어오는 부분을 체크한다 (by agebreak. 2006.4.20)
    pTypeAnimData = None

    if m_mapTypeAnim.find(uiKey) != m_mapTypeAnim.end():
        pTypeAnimData = m_mapTypeAnim[uiKey]
    else:
        pTypeAnimData = NTL_NEW STypeAnimData

    pTypeAnimData.strAnimName = strAnimName
    pTypeAnimData.uiAnimKey = uiKey
    m_mapTypeAnim[uiKey] = pTypeAnimData

    return m_mapTypeAnim[uiKey]


def Add(self, uiKey, pTypeAnimData) -> "STypeAnimData":
    # 기존의 코드로는 새로운 데이터를 추가할수가 없다.=_=; (By agebreak. 2006.4.25)
    pTypeAnimData.uiAnimKey = uiKey
    m_mapTypeAnim[uiKey] = pTypeAnimData
    return m_mapTypeAnim[uiKey]

#
# 내부적으로 사용하는 Map을 Return 한다.
# \return TYPE_ANIM_MAP *
def GetTypeAnimMap(self) -> "TYPE_ANIM_MAP":
    return &m_mapTypeAnim

#
# Key값으로 STypeAnimData를 얻는다.
# \param uiKey 고유 Key 값
# \return STypeAnimData *
def Get(self, uiKey) -> "STypeAnimData":
    if m_mapTypeAnim.find( uiKey ) == m_mapTypeAnim.end():
        return None

    pTypeAnimData = m_mapTypeAnim[uiKey]
    if pTypeAnimData == None:
        return None

    return pTypeAnimData

#
# Key값으로 AnimFile을 얻는다.
# \param uiKey 고유 Key 값
# \return Animation File Name
def GetFileName(self, uiKey) -> "str":
    if m_mapTypeAnim.find( uiKey ) == m_mapTypeAnim.end():
        return None

    pTypeAnimData = m_mapTypeAnim[uiKey]
    if pTypeAnimData == None:
        return None

    return (pTypeAnimData.strAnimName)

def Remove(self, uiKey) -> None:
    if m_mapTypeAnim.find(uiKey) == m_mapTypeAnim.end():
        return

    pTypeAnimData = m_mapTypeAnim[uiKey]
    if pTypeAnimData:
        NTL_DELETE(pTypeAnimData)
        pTypeAnimData = None

    m_mapTypeAnim.erase(uiKey)

def SaveSerialize(self, sOut) -> None:
    sOut<<m_strAnimPath
    sOut<<m_mapTypeAnim.size()  # Size
    it = m_mapTypeAnim.begin()
    while True:  # was: for(; it != m_mapTypeAnim.end(); ++it)  TODO(snake): figure out what this loop does
        pTypeAnimData = it.second
        if not pTypeAnimData:
            continue

        sOut<<pTypeAnimData.strAnimName  # Anim Name
        sOut<<pTypeAnimData.uiAnimKey  # Anim Key
        sOut<<pTypeAnimData.fPlayTime  # Play Time
        sOut<<pTypeAnimData.flagAnim  # Anim Flag

        sOut<<pTypeAnimData.vecAnimEvent.size()  # Event Size
        for each(SEventAnim* pEventAnim in pTypeAnimData.vecAnimEvent)
            if pEventAnim:
                sOut<<pEventAnim.eEventID  # 이벤트 타입을 헤더로 넣는다.
                match pEventAnim.eEventID:
                    case EVENT_ANIM_HIT:
                        pEventAnimHit = pEventAnim
                        pEventAnimHit.SaveSerialize(sOut)
                    break
                    case EVENT_ANIM_VISUAL_EFFECT:
                        sOut.In(pEventAnim, len(SEventVisualEffect))
                    break
                    case EVENT_ANIM_VISUAL_SOUND:
                        sOut.In(pEventAnim, len(SEventSound))
                    break
                    case EVENT_ANIM_FOOT_STEP:
                        sOut.In(pEventAnim, len(SEventFootStep))
                    break
                    case EVENT_ANIM_LINK_EFFECT:
                        sOut.In(pEventAnim, len(SEventLinkEffect))
                    break
                    case EVENT_ANIM_WEIGHT_TIME:
                        sOut.In(pEventAnim, len(SEventWeightTime))
                    break
                    case EVENT_ANIM_TRACE_EFFECT:
                        sOut.In(pEventAnim, len(SEventTrace))
                    break
                    case EVENT_ANIM_SUB_WEAPON:
                        sOut.In(pEventAnim, len(SEventSubWeapon))
                    break
                    case EVENT_ANIM_POST_EFFECT:
                        sOut.In(pEventAnim, len(SEventPostEffect))
                    break
                    case EVENT_ANIM_SUMMON_PET:
                        sOut.In(pEventAnim, len(SEventSummonPet))
                    break
                    case EVENT_ANIM_TMQ:
                        sOut.In(pEventAnim, len(SEventAnimCinematic))
                    break
                    case EVENT_ANIM_ALPHA:
                        sOut.In(pEventAnim, len(SEventAlpha))
                    break
                    case EVENT_ANIM_EXPLOSION:
                        sOut.In(pEventAnim, len(SEventExplosion))
                    break
                    case EVENT_ANIM_DIRECT:
                        sOut.In(pEventAnim, len(SEventDirect))
                    break
                    case EVENT_ANIM_COLOR_CHANGE:
                        sOut.In(pEventAnim, len(SEventColorChange))
                    break
                    case EVENT_ANIM_STRETCH:
                        sOut.In(pEventAnim, len(SEventStretch))
                    break
                    case EVENT_ANIM_TRIGGER:
                        sOut.In(pEventAnim, len(SEventTrigger))
                    break
                    case EVENT_ANIM_SKILL_CANCEL:
                        sOut.In(pEventAnim, len(SEventSkillCancel))
                    break
                    case _:
                        assert(not "Data is Wrong")
                    break

def LoadSerialize(self, sIn) -> None:
    sIn>>m_strAnimPath
    nAnimDataCount = 0
    sIn>>nAnimDataCount

    for i in range(0, nAnimDataCount):
        pTypeAnimData = NTL_NEW STypeAnimData()
        sIn>>pTypeAnimData.strAnimName
        sIn>>pTypeAnimData.uiAnimKey
        sIn>>pTypeAnimData.fPlayTime
        sIn>>pTypeAnimData.flagAnim
        Add(pTypeAnimData.uiAnimKey, pTypeAnimData)

        nAnimEventSize = 0
        sIn>>nAnimEventSize
        for j in range(0, nAnimEventSize):
            nEventID = 0
            sIn>>nEventID

            pEventAnim = None
            match nEventID:
                case EVENT_ANIM_HIT:
                    pEventAnim = NTL_NEW SEventAnimHit()
                    pEventAnimHit = pEventAnim
                    pEventAnimHit.LoadSerialize(sIn)
                break
                case EVENT_ANIM_VISUAL_EFFECT:
                    pEventAnim = NTL_NEW SEventVisualEffect()
                sIn.Out(pEventAnim, len(SEventVisualEffect))
                break
                case EVENT_ANIM_VISUAL_SOUND:
                    pEventAnim = NTL_NEW SEventSound()
                sIn.Out(pEventAnim, len(SEventSound))
                break
                case EVENT_ANIM_FOOT_STEP:
                    pEventAnim = NTL_NEW SEventFootStep()
                sIn.Out(pEventAnim, len(SEventFootStep))
                break
                case EVENT_ANIM_LINK_EFFECT:
                    pEventAnim = NTL_NEW SEventLinkEffect()
                sIn.Out(pEventAnim, len(SEventLinkEffect))
                break
                case EVENT_ANIM_WEIGHT_TIME:
                    pEventAnim = NTL_NEW SEventWeightTime()
                sIn.Out(pEventAnim, len(SEventWeightTime))
                break
                case EVENT_ANIM_TRACE_EFFECT:
                    pEventAnim = NTL_NEW SEventTrace()
                sIn.Out(pEventAnim, len(SEventTrace))
                break
                case EVENT_ANIM_SUB_WEAPON:
                    pEventAnim = NTL_NEW SEventSubWeapon()
                sIn.Out(pEventAnim, len(SEventSubWeapon))
                break
                case EVENT_ANIM_POST_EFFECT:
                    pEventAnim = NTL_NEW SEventPostEffect()
                sIn.Out(pEventAnim, len(SEventPostEffect))
                break
                case EVENT_ANIM_SUMMON_PET:
                    pEventAnim = NTL_NEW SEventSummonPet()
                sIn.Out(pEventAnim, len(SEventSummonPet))
                break
                case EVENT_ANIM_TMQ:
                    pEventAnim = NTL_NEW SEventAnimCinematic
                sIn.Out(pEventAnim, len(SEventAnimCinematic))
                break
                case EVENT_ANIM_ALPHA:
                    pEventAnim = NTL_NEW SEventAlpha()
                sIn.Out(pEventAnim, len(SEventAlpha))
                break
                case EVENT_ANIM_EXPLOSION:
                    pEventAnim = NTL_NEW SEventExplosion()
                sIn.Out(pEventAnim, len(SEventExplosion))
                break
                case EVENT_ANIM_DIRECT:
                    pEventAnim = NTL_NEW SEventDirect()
                sIn.Out(pEventAnim, len(SEventDirect))
                break
                case EVENT_ANIM_COLOR_CHANGE:
                    pEventAnim = NTL_NEW SEventColorChange()
                sIn.Out(pEventAnim, len(SEventColorChange))
                break
                case EVENT_ANIM_STRETCH:
                    pEventAnim = NTL_NEW SEventStretch()
                sIn.Out(pEventAnim, len(SEventStretch))
                break
                case EVENT_ANIM_TRIGGER:
                    pEventAnim = NTL_NEW SEventTrigger()
                sIn.Out(pEventAnim, len(SEventTrigger))
                break
                case EVENT_ANIM_SKILL_CANCEL:
                    pEventAnim = NTL_NEW SEventSkillCancel()
                sIn.Out(pEventAnim, len(SEventSkillCancel))
                break
                case _:
                    assert(not "Data is Wrong")
                break

            DBO_ASSERT(pEventAnim, "CNtlTypeAnimTable::LoadSerialize::pEventAnim, NULL")
            if pEventAnim:
                pTypeAnimData.vecAnimEvent.push_back(pEventAnim)

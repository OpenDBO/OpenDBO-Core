# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLLinkEffect.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLLinkEffect.cpp` (148 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLLinkEffect import *  # noqa: F403 (it is fine)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    for i in range(0, m_vecLinkEffect.size()):
        if m_vecLinkEffect[i]:
            m_vecLinkEffect[i].SetVisible(False)
            GetSceneManager().DeleteEntity(m_vecLinkEffect[i])
            m_vecLinkEffect[i] = None

    m_vecLinkEffect.clear()

#
# LinkEffect를 생성하여 부착한다.
# \param pAttach 부착할 부모 객체
# \param pEventLinkEffect 이펙트를 생성할 프로퍼티 객체
# \param vLinkEffect Instance Effect를 생성할 vector
# return 생성된 Effect 객체, 실패시엔 NULL을 반환
def AttachLinkEffect(self, pAttach, pEventLinkEffect) -> "CNtlInstanceEffect":
    if not pAttach or not pEventLinkEffect:
        return None

    # Add an effect to the screen
    pEffect = None
    if pEffect == None:
        #	DBO_WARNING_MESSAGE("pEventLinkEffect->chEffectName: " << pEventLinkEffect->chEffectName);
        pEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, pEventLinkEffect.chEffectName)
        if not pEffect:
            return None

        # Auto Delete 이펙트는 사용할수 없다.
        if pEffect.IsAutoDelete():
            pEffect.SetVisible(False)
            GetSceneManager().DeleteEntity(pEffect)
            return None

    # Attach 한다.
    bSuccess = False
    if pEventLinkEffect.bAttachBone:
        attr: "SPLAttachAttr" = None
        attr.vOffsetPos = pEventLinkEffect.vOffsetPos
        bSuccess = pAttach.AttachBone(pEffect, pEventLinkEffect.chBoneName, attr)
    else:
        bSuccess = pAttach.AttachWorldPosAndRotate(pEffect, pEventLinkEffect.vOffsetPos)

    if not bSuccess:  # Attach가 정상적으로 되지 않았을때 (본이 없다던가..)
        GetSceneManager().DeleteEntity(pEffect)
        return None

    # 부모의 Visible 속성을 따른다.
    pEffect.SetVisible(pAttach.IsVisible())

    m_vecLinkEffect.push_back(pEffect)

    return pEffect

#
# LinkEffect를 제거한다.
# \param pAttach LinkEffect를 제거할 부모 객체
# \param pEventLinkEffect 제거할 LinkEffect
# \param vLinkEffect Instance Effect를 제거할 vector
# return 성공 유무
def DetachLinkEffect(self, pAttach, pLinkEffect) -> "RwBool":
    if not pAttach or not pLinkEffect:
        return False

    pAttach.Detach(pLinkEffect)
    pLinkEffect.SetVisible(False)
    GetSceneManager().DeleteEntity(pLinkEffect)

    # Intance들의 Vector에서 제거한다.
    it = m_vecLinkEffect.begin()
    while True:  # was: for(; it != m_vecLinkEffect.end(); ++it)  TODO(snake): figure out what this loop does
        pLinkEfffectInstance = *it
        if pLinkEffect == pLinkEfffectInstance:
            m_vecLinkEffect.erase(it)
            break

    return True


#
# Effect 인스턴트 리스트중에서 이름에 해당하는 인스턴스 이펙트를 반환한다.
# \param szName 찾을 이펙트의 이름
# return 찾은 인스턴스 이펙트 객체. 찾지못하면 NULL을 반환한다.
def GetLinkEffectFromName(self, szName) -> "CNtlInstanceEffect":
    if not szName:
        return None

    for i in range(0, m_vecLinkEffect.size()):
        if m_vecLinkEffect[i]:
            if strcmp(m_vecLinkEffect[i].GetName(), szName) == 0:
                return m_vecLinkEffect[i]

    return None

def SetVisible(self, bVisible) -> None:
    for i in range(0, m_vecLinkEffect.size()):
        if m_vecLinkEffect[i]:
            m_vecLinkEffect[i].SetVisible(bVisible)

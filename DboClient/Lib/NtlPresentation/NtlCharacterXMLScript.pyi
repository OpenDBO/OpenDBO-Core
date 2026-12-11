# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlCharacterXMLScript.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlCharacterXMLScript.h` (75 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
# #pragma warning( disable : 4996 )

from NtlSharedCommon import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)
from NtlPLCharacterProperty import *  # noqa: F403 (it is fine)
from NtlPLXMLScriptHelper import *  # noqa: F403 (it is fine)

# 1.1 : Bone Scale이 적용되지 않은 경우 Bone Scale Data를 저장/로드하지 않도록 변경

CHARACTER_XML_SCRIPT_VER = L"2"

#
# \ingroup NtlPresentation
# \brief 캐릭터 스크립트(XML)을 Save/Load 하는 클래스
# \date 2006-05-16
# \author agebreak
class CNtlCharacterXMLScript(CNtlXMLDoc):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def SaveCharacterScript(self, strFileName, pProperty) -> "RwBool": ...  #/< 캐릭터 프로퍼티를 XML 스크립트로 저장한다.
    def LoadCharacterScript(self, strFileName, pProperty) -> "RwBool": ...  #/< XML 스크립트를 로드하여 캐릭터 프로퍼티에 세팅한다.

    # protected:  (we are all consenting adults here)
    def SaveHeader(self, pProperty) -> "RwBool": ...  #/< Header 부분을 저장한다.
    def SaveBoneData(self, pProperty) -> "RwBool": ...  #/< Bone Data 부분을 저장한다
    def SaveLinkEffect(self, pProperty) -> "RwBool": ...  #/< Link Effect Data 부분을 저장한다.
    def SaveAnimTable(self, pProperty) -> "RwBool": ...  #/< AnimTable 부분을 저장한다.

    def LoadHeader(self, pProperty) -> "RwBool": ...  #/< Header 부분을 로드한다.
    def LoadBoneData(self, pProperty) -> "RwBool": ...  #/< Bone Data 부분을 로드한다.
    def LoadLinkEffect(self, pProperty) -> "RwBool": ...  #/< Link Effect Data 부분을 로드한다.
    def LoadAnimTable(self, pProperty) -> "RwBool": ...  #/< AnimTable  부분을 로드한다.


    #////////////////////////////////////////////////////////////////////////
    def SaveHitEvent(self, pElemEvent, pEventHit) -> None: ...  #/< Hit Event를 Save 한다.
    def LoadHitEvent(self, pNodeEvent, pEventHit) -> None: ...  #/< Hit Event를 Load 한다.

    def SaveTraceEvent(self, pElemEvent, pEventTrace) -> None: ...  #/< Trace Event를 Save 한다.
    def LoadTraceEvent(self, pNodeEvent, pEventTrace) -> None: ...  #/< Trace Event를 Load 한다.

    def SaveSubWeaponEvent(self, pElemEvent, pEventSubWeapon) -> None: ...  #/< SubWeapon Event를 Save한다.
    def LoadSubWeaponEvent(self, pNodeEvent, pEventSubWeapon) -> None: ...  #/< SubWeapon Event를 Load한다.

    def SavePostEffectEvent(self, pElemEvent, pEventPostEffect) -> None: ...  #/< Post Effect Event를 Save 한다.
    def LoadPostEffectEvent(self, pNodeEvent, pPostEffect) -> None: ...  #/< Post Effect Event를 Load 한다.

    def SaveFootStepEvent(self, pElemEvent, pEventFootStep) -> None: ...  #/< 풋스텝 이벤트를 Save한다.
    def LoadFootStepEvent(self, pNodeEvent, pFootStep) -> None: ...  #/< 풋스텝 이벤트를 Load한다.

    def SaveDirectEvent(self, pElemEvent, pEventDirect) -> None: ...
    def LoadDirectEvent(self, pNodeEvent, pEventDirect) -> None: ...

    def SaveColorChangeEvent(self, pElemEvent, pEvent) -> None: ...
    def LoadColorChangeEvent(self, pNodeEvent, pEvent) -> None: ...

    def SaveStretchEvent(self, pElemEvent, pEvent) -> None: ...
    def LoadStretchEvent(self, pNodeEvent, pEvent) -> None: ...

    def SaveTriggerEvent(self, pElemEvent, pEvent) -> None: ...
    def LoadTriggerEvent(self, pNodeEvent, pEvent) -> None: ...

    def SaveSkillCancelEvent(self, pElemEvent, pEvent) -> None: ...
    def LoadSkillCancelEvent(self, pNodeEvent, pEvent) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_pElemRoot: "IXMLDOMElement" = None  #/< Root Element
    self.m_XMLScriptHelper: "CNtlPLXMLScriptHelper" = None  #/< DBO XML Script Helper

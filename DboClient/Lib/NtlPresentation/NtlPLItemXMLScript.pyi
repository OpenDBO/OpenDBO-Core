# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLItemXMLScript.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLItemXMLScript.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# #pragma warning( disable : 4996 )

from NtlSharedCommon import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)
from NtlPLItemProperty import *  # noqa: F403 (it is fine)
from NtlPLXMLScriptHelper import *  # noqa: F403 (it is fine)

ITEM_XML_SCRIPT_VER = L"2.0"

#
# \ingroup NtlPresentation
# \brief 아이템 스크립트(XML)을 Save/Load 하는 클래스
# \date 2006-06-26
# \author agebreak
class CNtlPLItemXMLScript(CNtlXMLDoc):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def SaveItemScript(self, strFileName, pProperty) -> "RwBool": ...  #/< 스크립트 파일을 저장한다.
    def LoadItemScript(self, strFileName, pProperty) -> "RwBool": ...  #/< 스크립트 파일을 로드한다.

    # protected:  (we are all consenting adults here)
    def SaveHeader(self, pProperty) -> "RwBool": ...  #/< 헤더 부분을 저장한다.
    def SaveBody(self, pProperty) -> "RwBool": ...  #/< Body 부분을 저장한다.

    def LoadHeader(self, pProperty) -> "RwBool": ...  #/< 헤더 부분을 로드한다.
    def LoadBody(self, pProperty) -> "RwBool": ...  #/< Body 부분을 저장한다


    def SaveLinkEffect(self, pProperty) -> "RwBool": ...  #/< Link Effect Data 부분을 저장한다.
    def LoadLinkEffect(self, pProperty) -> "RwBool": ...  #/< Link Effect Data 부분을 로드한다.

    def SaveTraceEvent(self, pEventTrace) -> None: ...  #/< Trace Event를 Save 한다.
    def LoadTraceEvent(self, pEventTrace) -> None: ...  #/< Trace Event를 Load 한다.

    def SaveAnimTable(self, pProperty) -> "RwBool": ...  #/< Item의 AnimTable을 저장한다.
    def LoadAnimTable(self, pProperty) -> "RwBool": ...  #/< Item의 AnimTable을 로드한다.

    def SaveUpgradeEffect(self, pProperty) -> "RwBool": ...  #/< Item의 UpgradeEffect Proeprty를 저장한다.
    def LoadUpgradeEffect(self, pProperty) -> "RwBool": ...  #/< Item의 UpgradeEffect Property를 로드한다.

    # protected:  (we are all consenting adults here)
    self.m_pElemRoot: "IXMLDOMElement" = None  #/< Root Element
    self.m_fScriptVer: "RwReal" = None  #/< 현재 로드하고 있는 스크립트의 버전
    self.m_XMLScriptHelper: "CNtlPLXMLScriptHelper" = None  #/< DBO XML Script Helper

# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLObjectXMLScript.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLObjectXMLScript.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# #pragma warning( disable : 4996 )

from NtlSharedCommon import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)
from NtlPLObjectProperty import *  # noqa: F403 (it is fine)
from NtlPLXMLScriptHelper import *  # noqa: F403 (it is fine)

OBJECT_XML_SCRIPT_VER = L"1.0"

#
# \ingroup NtlPresentation
# \brief 오브젝트 스크립트(XML)을 Save/Load 하는 클래스
# \date 2006-06-07
# \author agebreak
class CNtlPLObjectXMLScript(CNtlXMLDoc):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def SaveObjectScript(self, strFileName, pProperty) -> "RwBool": ...  #/< 스크립트 파일을 저장한다.
    def LoadObjectScript(self, strFileName, pProperty) -> "RwBool": ...  #/< 스크립트 파일을 로드한다.

    # protected:  (we are all consenting adults here)
    def SaveHeader(self, pProperty) -> "RwBool": ...  #/< 헤더 부분을 저장한다.
    def SaveBody(self, pProperty) -> "RwBool": ...  #/< 바디 부분을 저장한다.
    def SaveLinkEffect(self, pProperty) -> "RwBool": ...  #/< Link Effect Data 부분을 저장한다.
    def SaveAnimTable(self, pProperty) -> "RwBool": ...  #/< AnimTable 부분을 저장한다.

    def LoadHeader(self, pProperty) -> "RwBool": ...  #/< 헤더 부분을 로드한다.
    def LoadBody(self, pProperty) -> "RwBool": ...  #/< 헤더 부분을 로드한다.
    def LoadLinkEffect(self, pProperty) -> "RwBool": ...  #/< Link Effect Data 부분을 로드한다.
    def LoadAnimTable(self, pProperty) -> "RwBool": ...  #/< AnimTable  부분을 로드한다.

    # protected:  (we are all consenting adults here)
    self.m_pElemRoot: "IXMLDOMElement" = None  #/< Root Element
    self.m_XMLScriptHelper: "CNtlPLXMLScriptHelper" = None  #/< DBO XML Script Helper

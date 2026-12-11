# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/PropertyListXML.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/PropertyListXML.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSharedCommon import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)
from MTDef import *  # noqa: F403 (it is fine)

#
# \ingroup ModelTool2
# \brief 클라이언트에서 사용할 캐릭터(MOB 포함), 오브젝트들의 PropertyList.xml을 생성하는 클래스
# \date 2006-06-09
# \author agebreak
class CPropertyListXML(CNtlXMLDoc):
    # public:  (we are all consenting adults here)
    class EProperyListMode(IntEnum):
        PROPERTY_CHARACTER = auto()
        PROPERTY_OBJECT = auto()
        PROPERTY_ITEM = auto()

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Save(self, szFileName, eMode, pTreeCtrl, vTreeItem) -> "RwBool": ...  #/< PropertyList를 XML형태로 저장한다.

    # protected:  (we are all consenting adults here)
    def CreateHeader(self) -> "RwBool": ...
    def CreateElemList(self, pTreeCtrl, vTreeItem) -> "RwBool": ...

    def SetIndent(self) -> "RwBool": ...  #/< XML에 스타일 시트를 적용한다. (indent.xls)

    # protected:  (we are all consenting adults here)
    self.m_pRootElem: "IXMLDOMElement" = None
    self.m_pListElem: "IXMLDOMElement" = None

    self.m_strPropetyName: "CString" = None
    self.m_strDataPath: "CString" = None

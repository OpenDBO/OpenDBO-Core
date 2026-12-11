# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/NtlTreeXml.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/NtlTreeXml.h` (139 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from VenusXMLDoc import *  # noqa: F403 (it is fine)
import map  # surely this is on PyPI

class ENodeType(IntEnum):
    NODE_FOLDER = auto()
    NODE_SCIRPT = auto()
    NODE_NONE = auto()

@dataclass  # was a struct
class SItemNode:
    self.strNodeName: "CString" = None
    self.eNodeType: "ENodeType" = None

    list vecChildList  # 자식 노드들

    def __init__(self):
        eNodeType = NODE_NONE
        vecChildList.reserve(30)

    def __del__(self):
        for each(SItemNode* pItemNode in vecChildList)
            del pItemNode
            pItemNode = None
        vecChildList.clear()

    def EraseChildNode(self, pChildNode) -> "SItemNode":
        list.iterator it
        for it in range(vecChildList.begin(), vecChildList.end()):
            pItemNode = *it
            if pItemNode == pChildNode:
                vecChildList.erase(it)
                return pItemNode

        return None

    def EraseChildNode(self, strNodeName) -> "SItemNode":
        list.iterator it
        for it in range(vecChildList.begin(), vecChildList.end()):
            pItemNode = *it
            if pItemNode.strNodeName == strNodeName:
                vecChildList.erase(it)
                return pItemNode

        return None

    def IsChildNode(self, pChildNode) -> "RwBool":
        if self == pChildNode:
            return True

        for each(SItemNode* pItemNode in vecChildList)
            if pItemNode.IsChildNode(pChildNode):
                return True

        return False

    def SortChild(self) -> None:
        dict mapSort
        for each(SItemNode* pItemNode in vecChildList)
            mapSort[pItemNode.strNodeName] = pItemNode

        vecChildList.clear()

        for each(std.pair<CString, SItemNode*> it in mapSort)
            vecChildList.push_back(it.second)

    def GetChildNode(self, strName) -> "SItemNode":
        for each(SItemNode* pItemNode in vecChildList)
            if pItemNode.strNodeName == strName:
                return pItemNode

        return None

VEC_ITEM_NODE = list

#
# \ingroup NtlXMLLoader
# \brief 트리에 사용될 XML을 다루는 클래스. 파일생성/추가를 위해서 기존의 클래스에서 상속받아서 만들었다.
# \date 2006-04-26
# \author agebreak
class CNtlTreeXml(CVenusXMLDoc):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def CreateXML(self, szRootNodeName) -> "BOOL": ...  #/< 새로운 XML 객체를 만든다.
    def Save(self, szFileName) -> "bool": ...  #/< XML을 파일로 저장한다.
    def LoadTreeXML(self, szFileName, itemNode) -> "bool": ...  #/< 트리구조의 XML파일에서 아이템 벡터를 반환한다.
    def AddFolderNode(self, szParentFolder, szFolderName) -> None: ...  #/< 새로운 폴더노드를 추가한다.
    def AddScriptNode(self, szParentFolder, szScriptName) -> None: ...  #/< 새로운 스크립트 노드를 추가한다

    # protected:  (we are all consenting adults here)
    def LoadScipt(self, pNode, pParentItem, bRoot=False) -> None: ...  #/< 스크립트를 로드하는 재귀 함수

    # public:  (we are all consenting adults here)
    static dict m_mapNode  #/< Node들을 검색하기 위한 Map

    # protected:  (we are all consenting adults here)
    self.m_pRootElem: "IXMLDOMElement" = None  #/< Root Element

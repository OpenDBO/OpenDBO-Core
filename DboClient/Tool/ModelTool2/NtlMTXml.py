# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/NtlMTXml.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/NtlMTXml.cpp` (257 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from NtlMTXml import *  # noqa: F403 (it is fine)
from comutil import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlStringHandler import *  # noqa: F403 (it is fine)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def CreateXML(self, szRootNodeName) -> "BOOL":
    Create()

    pPI = None

    m_pXMLDocument.createProcessingInstruction(L"xml", L"version=\"1.0\" encoding = \"UTF-8\"", pPI)
    m_pXMLDocument.appendChild(pPI, None)

    m_pXMLDocument.createElement(L"FOLDER", m_pRootElem)
    m_pXMLDocument.appendChild(m_pRootElem, None)

    pAttr: "IXMLDOMAttribute" = None
    m_pXMLDocument.createAttribute(L"NAME", pAttr)
    m_pRootElem.setAttributeNode(pAttr, None)

    m_pRootElem.setAttribute(L"NAME", szRootNodeName)

    return True

def Save(self, szFileName) -> "bool":
    if not m_pXMLDocument or not szFileName:
        return False

    # 스타일 시트를 적용하여 세이브 한다.
    pXSL = None
    CoCreateInstance(__uuidof(DOMDocument30), None, CLSCTX_INPROC_SERVER, __uuidof(IXMLDOMDocument), (void**)&pXSL)
    if not pXSL:
        return False

    vBool: "VARIANT_BOOL" = None
    pXSL.put_async(VARIANT_FALSE)
    pXSL.load(L"indent.xsl", vBool)

    vObject: "VARIANT" = None
    VariantInit(vObject)
    vObject.vt = VT_DISPATCH
    vObject.pdispVal = m_pXMLDocument

    m_pXMLDocument.transformNodeToObject(pXSL, vObject)

    hr = m_pXMLDocument.save(szFileName)

    if pXSL:
        pXSL.Release()
        pXSL = None
    if hr == S_OK:
        return True
    else:
        return False

def LoadTreeXML(self, szFileName, itemNode) -> "bool":
    if not Create():
        return False

    if not Load(szFileName):
        return False

    # 첫번째 폴더 노드를 찾는다.
    pNodeList = SelectNodeList(L"FOLDER")
    if pNodeList:
        pNode = None
        pNodeList.get_item(0, pNode)
        LoadScipt(pNode, itemNode, True)

        pNode.Release()
        pNodeList.Release()

    return True

def LoadScipt(self, pNode, pParentItem, bRoot=False */) -> None:
    if not pNode or not pParentItem:
        return

    pItemNode = None
    if bRoot:
        pItemNode = pParentItem
    else:
        pItemNode = SItemNode()

    # 노드 자신의 정보를 설정한다.
    szNodeName = [0,]
    GetTextWithAttributeName(pNode, L"NAME", szNodeName, 32)

    pItemNode.strNodeName = szNodeName
    pItemNode.eNodeType = NODE_FOLDER


    # 자신의 자식으로 스크립트가 있으면 추가한다.
    pNodeList = None
    pNode.get_childNodes(pNodeList)
    if pNodeList:
        listLen = 0
        pNodeList.get_length(listLen)
        for i in range(0, listLen):
            pNodeChild = None
            pNodeList.get_item(i, pNodeChild)
            if not pNodeChild:
                continue

            # 폴더면 재귀 함수에 돌고, 스크립트면 자식으로 추가한다.
            strNodeName: "BSTR" = None
            pNodeChild.get_nodeName(strNodeName)
            if wcscmp(L"FOLDER", strNodeName) == 0:
                LoadScipt(pNodeChild, pItemNode)
            else:
                # 데이터 내용
                strText = None
                pNodeChild.get_text(strText)

                # a script without a name (saved by the older x64 build) is dropped
                if SysStringLen(strText) > 0:
                    pItemChild = SItemNode()
                    pItemChild.strNodeName = strText
                    pItemChild.eNodeType = NODE_SCIRPT
                    pItemNode.vecChildList.push_back(pItemChild)

                SysFreeString(strText)

            pNodeChild.Release()

        pNodeList.Release()

    if not bRoot:
        pParentItem.vecChildList.push_back(pItemNode)

#
# 새로운 폴더 노드를 추가한다
# \param szParentFolder 붙일 부모 폴더의 이름, NULL인 경우에는 루트에 붙인다.
# \param szFolderName 추가할 폴더노드의 이름
def AddFolderNode(self, szParentFolder, szFolderName) -> None:
    if not szFolderName:
        return

    pElem = None
    m_pXMLDocument.createElement(L"FOLDER", pElem)
    if not pElem:
        return

    pAttr: "IXMLDOMAttribute" = None
    m_pXMLDocument.createAttribute(L"NAME", pAttr)
    pElem.setAttributeNode(pAttr, None)
    pElem.setAttribute(L"NAME", szFolderName)

    if szParentFolder == None:
        # Attach to the root node.
        m_pRootElem.appendChild(pElem, None)
    else:
        # Locate the parent node and attach it below it.
        szNodeName = [None] * 128  # was WCHAR[128]
        swprintf(szNodeName, 128, L"//FOLDER[@NAME=\"%S\"]", szParentFolder)
        pNode = None
        m_pXMLDocument.selectSingleNode(szNodeName, pNode)
        if pNode:
            pNode.appendChild(pElem, None)
    if pElem:
        pElem.Release()
        pElem = None

def AddScriptNode(self, szParentFolder, szScriptName) -> None:
    if not szParentFolder or not szScriptName:
        return

    szParentName = [0,]
    swprintf(szParentName, 128, L"//FOLDER[@NAME=\"%S\"]", szParentFolder)
    pNode = None
    m_pXMLDocument.selectSingleNode(szParentName, pNode)
    if pNode:
        pElem = None
        m_pXMLDocument.createElement(L"SCRIPT", pElem)


        # the converted name has to outlive the call (a pointer into the temporary wrote empty names)
        strScriptName = s2ws(szScriptName)

        pText = None
        m_pXMLDocument.createTextNode(WCHAR(strScriptName.c_str()), pText)

        pElem.appendChild(pText, None)
        pNode.appendChild(pElem, None)

        if pText:
            pText.Release()
            pText = None

        if pElem:
            pElem.Release()
            pElem = None

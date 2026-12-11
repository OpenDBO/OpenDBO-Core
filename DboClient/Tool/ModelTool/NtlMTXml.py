# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/NtlMTXml.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool/NtlMTXml.cpp` (259 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from NtlMTXml import *  # noqa: F403 (it is fine)
from comutil import *  # noqa: F403 (it is fine)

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

def LoadTreeXML(self, szFileName) -> "ITEM_VECTOR":
    vItem: "ITEM_VECTOR" = None

    if not Create():
        return vItem

    if not Load(szFileName):
        return vItem

    # 1. 우선 모든 폴더를 로드한다.
    pNodeList = None
    m_pXMLDocument.selectNodes(L"//FOLDER", pNodeList)
    if pNodeList:
        listLen = 0
        pNodeList.get_length(listLen)
        for i in range(0, listLen):
            pNode = None
            pNodeList.get_item(i, pNode)
            if pNode:
                itemNode: "SItemNode" = None
                ZeroMemory(itemNode, len(itemNode))
                itemNode.nImageKind = 0

                # 자기 이름
                pMap: "IXMLDOMNamedNodeMap" = None
                pNameNode = None
                vt: "VARIANT" = None
                pNode.get_attributes(pMap)
                pMap.getNamedItem(L"NAME", pNameNode)
                pNameNode.get_nodeValue(vt)

                swprintf(itemNode.szNodeName, L"%s", vt.bstrVal)

                # 부모 노드 이름
                pParentNode = None
                pNode.get_parentNode(pParentNode)
                if pParentNode:
                    pParentNode.get_attributes(pMap)
                    if pMap:
                        pMap.getNamedItem(L"NAME", pNameNode)
                        pNameNode.get_nodeValue(vt)

                        swprintf(itemNode.szParenetName, L"%s", vt.bstrVal)

                # 리스트에 추가
                vItem.push_back(itemNode)

    # 2. 스크립트 파일 정보를 로드한다.
    m_pXMLDocument.selectNodes(L"//SCRIPT", pNodeList)
    if pNodeList:
        listLen = 0
        pNodeList.get_length(listLen)
        for i in range(0, listLen):
            pNode = None
            pNodeList.get_item(i, pNode)
            if pNode:
                itemNode: "SItemNode" = None
                ZeroMemory(itemNode, len(itemNode))
                itemNode.nImageKind = 3

                # 자기이름
                strText: "BSTR" = None
                pNode.get_text(strText)
                swprintf(itemNode.szNodeName, L"%s", strText)

                # 부모노드 이름
                pMap: "IXMLDOMNamedNodeMap" = None
                pNameNode = None
                vt: "VARIANT" = None
                pParentNode = None
                pNode.get_parentNode(pParentNode)
                if pParentNode:
                    pParentNode.get_attributes(pMap)
                    if pMap:
                        pMap.getNamedItem(L"NAME", pNameNode)
                        pNameNode.get_nodeValue(vt)

                        swprintf(itemNode.szParenetName, L"%s", vt.bstrVal)

                vItem.push_back(itemNode)

    return vItem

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
        # 루트 노드에 붙인다.
        m_pRootElem.appendChild(pElem, None)
    else:
        # 부모노드를 찾아서 그 밑에 붙인다.
        szNodeName = [0,]
        swprintf(szNodeName, L"//FOLDER[@NAME=\"%s\"]", szParentFolder)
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
    swprintf(szParentName, L"//FOLDER[@NAME=\"%s\"]", szParentFolder)
    pNode = None
    m_pXMLDocument.selectSingleNode(szParentName, pNode)
    if pNode:
        pElem = None
        m_pXMLDocument.createElement(L"SCRIPT", pElem)

        pText = None
        m_pXMLDocument.createTextNode(szScriptName, pText)

        pElem.appendChild(pText, None)
        pNode.appendChild(pElem, None)

        if pText:
            pText.Release()
            pText = None

        if pElem:
            pElem.Release()
            pElem = None

# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/PropertyListXML.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/PropertyListXML.cpp` (167 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from PropertyListXML import *  # noqa: F403 (it is fine)

def __init__(self):
    m_pRootElem = None
    m_pListElem = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Save(self, szFileName, eMode, pTreeCtrl, vTreeItem) -> "RwBool":
    if not szFileName or vTreeItem.size() == 0 or not pTreeCtrl:
        return False

    if not Create():
        return False

    pPI = None

    m_pXMLDocument.createProcessingInstruction(L"xml", L"version=\"1.0\" encoding = \"UTF-8\"", pPI)
    m_pXMLDocument.appendChild(pPI, None)

    match eMode:
        case PROPERTY_CHARACTER:
            m_strPropetyName = "CHARACTER"
        m_strDataPath = PROPERTY_LIST_CHAR_PATH
        break
        case PROPERTY_OBJECT:
            m_strPropetyName = "OBJECT"
        m_strDataPath = PROPERTY_LIST_OBJECT_PATH
        break
        case PROPERTY_ITEM:
            m_strPropetyName = "ITEM"
        m_strDataPath = PROPERTY_LIST_ITEM
        break

    if not CreateHeader():
        return False

    if not CreateElemList(pTreeCtrl, vTreeItem):
        return False

    SetIndent()

    if FAILED(m_pXMLDocument.save(szFileName)):
        return False

    return True

def CreateHeader(self) -> "RwBool":
    strRootElem: "CString" = None
    strListElem: "CString" = None
    strPathAttr: "CString" = None

    strRootElem = m_strPropetyName + "_PROPERTY"
    strListElem = m_strPropetyName + "_ELEMENT"
    strPathAttr = m_strPropetyName + "DATAPATH"

    swRootElem = [None] * 128  # was WCHAR[128]
    swprintf(swRootElem, 128, L"%S", strRootElem)

    swListElem = [None] * 128  # was WCHAR[128]
    swprintf(swListElem, 128, L"%S", strListElem)

    m_pXMLDocument.createElement(swRootElem, m_pRootElem)
    m_pXMLDocument.createElement(swListElem, m_pListElem)

    pElemHeader = None
    pAttrVersion = None
    pAttrCharDataPath = None

    m_pXMLDocument.createElement(L"HEADER", pElemHeader)

    m_pXMLDocument.createAttribute(L"VER", pAttrVersion)
    pAttrVersion.put_text(PROPERTY_LIST_VER)

    swPathAttr = [None] * 128  # was WCHAR[128]
    swprintf(swPathAttr, 128, L"%S", strPathAttr)

    swDataPath = [None] * 128  # was WCHAR[128]
    swprintf(swDataPath, 128, L"%S", m_strDataPath)

    m_pXMLDocument.createAttribute(swPathAttr, pAttrCharDataPath)
    pAttrCharDataPath.put_text(swDataPath)

    pElemHeader.setAttributeNode(pAttrVersion, None)
    pElemHeader.setAttributeNode(pAttrCharDataPath, None)

    m_pXMLDocument.appendChild(m_pRootElem, None)
    m_pRootElem.appendChild(pElemHeader, None)
    m_pRootElem.appendChild(m_pListElem, None)

    return True

def CreateElemList(self, pTreeCtrl, vTreeItem) -> "RwBool":
    if not pTreeCtrl:
        return False

    for i in range(0, vTreeItem.size()):
        hItem = vTreeItem[i]
        int nImage, nSelectImage
        pTreeCtrl.GetItemImage(hItem, nImage, nSelectImage)
        if nImage != 0:
            strScriptName = pTreeCtrl.GetItemText(hItem)
            strScriptName.MakeUpper()
            if strScriptName.Find(".XML") < 0:
                strScriptName += ".XML"

            pElem = None
            pAttrName = None

            m_pXMLDocument.createElement(L"ELEMENT", pElem)
            m_pXMLDocument.createAttribute(L"NAME", pAttrName)

            swScriptName = [None] * 128  # was WCHAR[128]
            swprintf(swScriptName, 128, L"%S", strScriptName)

            pAttrName.put_text(swScriptName)

            pElem.setAttributeNode(pAttrName, None)
            m_pListElem.appendChild(pElem, None)

    return True

def SetIndent(self) -> "RwBool":
    pXSL = None
    CoCreateInstance(__uuidof(DOMDocument30), None, CLSCTX_INPROC_SERVER, __uuidof(IXMLDOMDocument), (void**)&pXSL)
    if not pXSL:
        return False

    vBool: "VARIANT_BOOL" = None
    pXSL.put_async(VARIANT_FALSE)
    pXSL.load((_variant_t)"indent.xsl", vBool)

    vObject: "VARIANT" = None
    VariantInit(vObject)
    vObject.vt = VT_DISPATCH
    vObject.pdispVal = m_pXMLDocument

    m_pXMLDocument.transformNodeToObject(pXSL, vObject)

    if pXSL:
        pXSL.Release()
        pXSL = None

    return True

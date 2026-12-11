# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLItemXMLScript.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLItemXMLScript.cpp` (667 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLCharacterParser import *  # noqa: F403 (it is fine)
import atlbase  # surely this is on PyPI
from comutil import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)
from NtlPLItemXMLScript import *  # noqa: F403 (it is fine)
from NtlPLItemParser import *  # noqa: F403 (it is fine)
from NtlPLXMLScriptHelper import *  # noqa: F403 (it is fine)

# Header
NODE_ITEM_HEADER = L"ITEM_SCRIPT/HEADER/"
NODE_ITEM_HEADER_VER = L"ITEM_SCRIPT/HEADER/VERSION"
NODE_ITEM_HEADER_NAME = L"ITEM_SCRIPT/HEADER/NAME"
NODE_ITEM_HEADER_MESH_PATH = L"ITEM_SCRIPT/HEADER/MESH_PATH"
NODE_ITEM_HEADER_MESH = L"ITEM_SCRIPT/HEADER/MESH_FILE_NAME"
NODE_ITEM_HEADER_FLAG = L"ITEM_SCRIPT/HEADER/FLAG"

def __init__(self):
    m_pElemRoot = None
    m_fScriptVer = 1.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SaveItemScript(self, strFileName, pProperty) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    if not strFileName or not pProperty:
        NTL_RETURN(False)

    Create()

    pPI = None

    m_pXMLDocument.createProcessingInstruction(L"xml", L"version=\"1.0\" encoding = \"UTF-8\"", pPI)
    if not pPI:
        NTL_RETURN(False)
    m_pXMLDocument.appendChild(pPI, None)

    m_pXMLDocument.createElement(L"ITEM_SCRIPT", m_pElemRoot)
    if not m_pElemRoot:
        NTL_RETURN(False)

    m_pXMLDocument.appendChild(m_pElemRoot, None)

    if not SaveHeader(pProperty):
        NTL_RETURN(False)

    if not SaveBody(pProperty):
        NTL_RETURN(False)

    if not SaveLinkEffect(pProperty):
        NTL_RETURN(False)

    if not SaveAnimTable(pProperty):
        NTL_RETURN(False)

    SaveTraceEvent(pProperty.m_eventTrace)

    if not SaveUpgradeEffect(pProperty):
        NTL_RETURN(False)

    SetIndent(L"indent.xsl")

    hr = m_pXMLDocument.save(strFileName)
    if hr != S_OK:
        NTL_RETURN(False)

    NTL_RETURN(True)

def LoadItemScript(self, strFileName, pProperty) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    if not pProperty:
        NTL_RETURN(False)

    Create()

    if not Load(strFileName):
        Destroy()
        NTL_RETURN(False)

    if not LoadHeader(pProperty):
        Destroy()
        NTL_RETURN(False)

    if not LoadBody(pProperty):
        Destroy()
        NTL_RETURN(False)

    if not LoadLinkEffect(pProperty):
        Destroy()
        NTL_RETURN(False)

    if not LoadAnimTable(pProperty):
        Destroy()
        NTL_RETURN(False)

    LoadTraceEvent(pProperty.m_eventTrace)

    if not LoadUpgradeEffect(pProperty):
        Destroy()
        NTL_RETURN(False)

    NTL_RETURN(True)

def SaveHeader(self, pProperty) -> "RwBool":
    USES_CONVERSION

    NTL_FUNCTION(__FUNCTION__)

    if not m_pElemRoot or not pProperty:
        NTL_RETURN(False)

    pElemHeader = None
    pElemVersion = None
    pElemName = None
    pElemMeshPath = None
    pElemMeshFileName = None
    pElemFlag = None
    pTextVersion = None
    pTextName = None
    pTextMeshPath = None
    pTextMeshFileName = None
    wstrFlag = [0,]

    m_pXMLDocument.createElement(L"HEADER", pElemHeader)
    m_pXMLDocument.createElement(L"VERSION", pElemVersion)
    m_pXMLDocument.createElement(L"NAME", pElemName)
    m_pXMLDocument.createElement(L"MESH_PATH", pElemMeshPath)
    m_pXMLDocument.createElement(L"MESH_FILE_NAME", pElemMeshFileName)
    m_pXMLDocument.createElement(L"FLAG", pElemFlag)

    m_pXMLDocument.createTextNode(ITEM_XML_SCRIPT_VER, pTextVersion)
    m_pXMLDocument.createTextNode(A2W(pProperty.GetName()), pTextName)
    m_pXMLDocument.createTextNode(A2W(pProperty.GetMeshPath().c_str()), pTextMeshPath)
    m_pXMLDocument.createTextNode(A2W(pProperty.GetMeshFileName().c_str()), pTextMeshFileName)

    swprintf_s(wstrFlag, L"%d", pProperty.GetFlag())
    pElemFlag.put_text(wstrFlag)


    pElemVersion.appendChild(pTextVersion, None)
    pElemName.appendChild(pTextName, None)
    pElemMeshPath.appendChild(pTextMeshPath, None)
    pElemMeshFileName.appendChild(pTextMeshFileName, None)

    pElemHeader.appendChild(pElemVersion, None)
    pElemHeader.appendChild(pElemName, None)
    pElemHeader.appendChild(pElemMeshPath, None)
    pElemHeader.appendChild(pElemMeshFileName, None)
    pElemHeader.appendChild(pElemFlag, None)

    m_pElemRoot.appendChild(pElemHeader, None)

    NTL_RETURN(True)

def LoadHeader(self, pProperty) -> "RwBool":
    USES_CONVERSION

    if not pProperty:
        NTL_RETURN(False)

    szVersion = [0,]
    szName = [0,]
    szMeshPath = [0,]
    szMeshFileName = [0,]
    szFlag = [0,]

    GetDataWithXPath(NODE_ITEM_HEADER_VER, szVersion, SIZE_PROP_BUF)
    GetDataWithXPath(NODE_ITEM_HEADER_NAME, szName, SIZE_PROP_BUF)
    GetDataWithXPath(NODE_ITEM_HEADER_MESH_PATH, szMeshPath, SIZE_PROP_BUF)
    GetDataWithXPath(NODE_ITEM_HEADER_MESH, szMeshFileName, SIZE_PROP_BUF)
    GetDataWithXPath(NODE_ITEM_HEADER_FLAG, szFlag, SIZE_PROP_BUF)

    m_fScriptVer = _wtof(szVersion)
    pProperty.SetName(W2A(szName))
    pProperty.SetMeshPath(W2A(szMeshPath))
    pProperty.SetMeshFileName(W2A(szMeshFileName))
    pProperty.SetFlag(_wtoi(szFlag))

    return True

def SaveBody(self, pProperty) -> "RwBool":
    NTL_FUNCTION( "CNTlPLItemXMLScript::SaveBody" )

    USES_CONVERSION

    pElemBody = None
    pElemAttachType = None
    pElemAttachSlotType = None
    pElemAnimPath = None
    pElemAnimFileName = None
    pElemAttachOffset = None
    pElemTraceEnableDefault = None

    m_pXMLDocument.createElement(L"BODY", pElemBody)
    m_pXMLDocument.createElement(L"ATTACH_TYPE", pElemAttachType)
    m_pXMLDocument.createElement(L"SLOT_TYPE", pElemAttachSlotType)
    m_pXMLDocument.createElement(L"ATTACH_OFFSET", pElemAttachOffset)
    m_pXMLDocument.createElement(L"TRACE_ENABLE", pElemTraceEnableDefault)

    buf = [0,]

    swprintf_s(buf, SIZE_PROP_BUF, L"%d", pProperty.GetResType())
    pElemAttachType.put_text(buf)

    swprintf_s(buf, SIZE_PROP_BUF, L"%d", pProperty.GetEquipSlotType())
    pElemAttachSlotType.put_text(buf)

    Helper_V3D2StringU(buf, pProperty.GetAttachOffset())
    pElemAttachOffset.put_text(buf)

    swprintf_s(buf, SIZE_PROP_BUF, L"%d", pProperty.GetTraceEnableDefault())
    pElemTraceEnableDefault.put_text(buf)

    pElemBody.appendChild(pElemAttachType, None)
    pElemBody.appendChild(pElemAttachSlotType, None)
    pElemBody.appendChild(pElemAttachOffset, None)
    pElemBody.appendChild(pElemTraceEnableDefault, None)

    m_pElemRoot.appendChild(pElemBody, None)

    NTL_RETURN(True)

def LoadBody(self, pProperty) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    if not pProperty:
        NTL_RETURN(False)

    strBody = "ITEM_SCRIPT/BODY/"
    strAttachType = strBody + "ATTACH_TYPE"
    strSlotType = strBody + "SLOT_TYPE"
    strAttachOffset = strBody + "ATTACH_OFFSET"
    strTraceEnableDefault = strBody + "TRACE_ENABLE"
    szAttachType = [0,]
    szSlotType = [0,]
    szAttachOffset = [0,]
    szTraceEnableDefault = [0,]

    GetDataWithXPath(strAttachType.c_str(), szAttachType, len(szAttachType))
    GetDataWithXPath(strSlotType.c_str(), szSlotType, len(szSlotType))
    GetDataWithXPath(strAttachOffset.c_str(), szAttachOffset, len(szAttachOffset))
    GetDataWithXPath(strTraceEnableDefault.c_str(), szTraceEnableDefault, len(szTraceEnableDefault))

    pProperty.SetResType(atoi(szAttachType))
    pProperty.SetEquipSlotType(atoi(szSlotType))
    pProperty.SetAttachOffset(Helper_String2V3D(szAttachOffset))
    pProperty.SetTraceEnableDefault(atoi(szTraceEnableDefault))

    NTL_RETURN(True)

def SaveLinkEffect(self, pProperty) -> "RwBool":
    USES_CONVERSION

    pElemLinkEffect: "IXMLDOMElement" = None

    m_pXMLDocument.createElement(L"LINK_EFFECT", pElemLinkEffect)

    for i in range(0, pProperty.m_vLinkEffect.size()):
        pLinkEffect = pProperty.m_vLinkEffect[i]
        if not pLinkEffect:
            continue

        pElemEffect = None

        buf = [0,]

        m_pXMLDocument.createElement(L"EFFECT", pElemEffect)

        pElemEffect.setAttribute(L"NAME", A2W(pLinkEffect.chEffectName))
        pElemEffect.setAttribute(L"BONE", A2W(pLinkEffect.chBoneName))

        swprintf_s(buf, L"%d", pLinkEffect.bAttachBone)
        pElemEffect.setAttribute(L"ATTACH_BONE", buf)

        swprintf_s(buf, L"%.2f;%.2f;%.2f", pLinkEffect.vOffsetPos.x, pLinkEffect.vOffsetPos.y, pLinkEffect.vOffsetPos.z)
        pElemEffect.setAttribute(L"OFFSET_POS", buf)

        pElemLinkEffect.appendChild(pElemEffect, None)

    m_pElemRoot.appendChild(pElemLinkEffect, None)

    return True


def LoadLinkEffect(self, pProperty) -> "RwBool":
    strLinkEffect = "ITEM_SCRIPT/LINK_EFFECT/"
    strEffect = strLinkEffect + "EFFECT"

    pEffectNodeList = SelectNodeList(strEffect.c_str())
    if pEffectNodeList:
        listLen = 0
        pEffectNodeList.get_length(listLen)
        for i in range(0, listLen):
            pNodeLinkEffect = None
            pEffectNodeList.get_item(i, pNodeLinkEffect)
            if pNodeLinkEffect:
                szEffectName = [0,]
                szBoneName = [0,]
                szAttachBone = [0,]
                szOffsetPos = [0,]

                GetTextWithAttributeName(pNodeLinkEffect, "NAME", szEffectName, len(szEffectName))
                GetTextWithAttributeName(pNodeLinkEffect, "BONE", szBoneName, len(szBoneName))
                GetTextWithAttributeName(pNodeLinkEffect, "ATTACH_BONE", szAttachBone, len(szAttachBone))
                GetTextWithAttributeName(pNodeLinkEffect, "OFFSET_POS", szOffsetPos, len(szOffsetPos))

                pLinkEffect = NTL_NEW SEventLinkEffect()
                sprintf_s(pLinkEffect.chEffectName, "%s", szEffectName)
                sprintf_s(pLinkEffect.chBoneName, "%s", szBoneName)
                pLinkEffect.bAttachBone = atoi(szAttachBone)
                pLinkEffect.vOffsetPos = Helper_String2V3D(szOffsetPos)

                pProperty.m_vLinkEffect.push_back(pLinkEffect)

        pEffectNodeList.Release()

    return True

def SaveTraceEvent(self, pEventTrace) -> None:
    USES_CONVERSION

    pElemTraceEvent: "IXMLDOMElement" = None

    m_pXMLDocument.createElement(L"TRACE_EVENT", pElemTraceEvent)

    buf = [0,]

    pElemTraceEvent.setAttribute(L"START_BONE", A2W(pEventTrace.strStartBoneName))
    pElemTraceEvent.setAttribute(L"END_BONE", A2W(pEventTrace.strEndBoneName))
    pElemTraceEvent.setAttribute(L"TEXTURE", A2W(pEventTrace.strTexture))

    Helper_V3D2StringU(buf, pEventTrace.v3dStartBoneOffset)
    pElemTraceEvent.setAttribute(L"START_OFFSET", buf)

    Helper_V3D2StringU(buf, pEventTrace.v3dEndBoneOffset)
    pElemTraceEvent.setAttribute(L"END_OFFSET", buf)

    swprintf(buf, L"%.2f", pEventTrace.fEdgeGap)
    pElemTraceEvent.setAttribute(L"EDGE_GAP", buf)

    swprintf(buf, L"%d", pEventTrace.nSplinePointCount)
    pElemTraceEvent.setAttribute(L"SPLINE_COUNT", buf)

    swprintf(buf, L"%d", pEventTrace.nMaxEdgeCount)
    pElemTraceEvent.setAttribute(L"MAX_EDGE", buf)

    swprintf(buf, L"%.2f", pEventTrace.fMaxLength)
    pElemTraceEvent.setAttribute(L"MAX_LENGTH", buf)

    swprintf(buf, L"%d", pEventTrace.eSrcBlend)
    pElemTraceEvent.setAttribute(L"SRC_BLEND", buf)

    swprintf(buf, L"%d", pEventTrace.eDestBlend)
    pElemTraceEvent.setAttribute(L"DEST_BLEND", buf)

    swprintf(buf, L"%d;%d;%d;%d", pEventTrace.colStartColor.red, pEventTrace.colStartColor.green, pEventTrace.colStartColor.blue, pEventTrace.colStartColor.alpha)
    pElemTraceEvent.setAttribute(L"START_COLOR", buf)

    swprintf(buf, L"%d;%d;%d;%d", pEventTrace.colEndColor.red, pEventTrace.colEndColor.green, pEventTrace.colEndColor.blue, pEventTrace.colEndColor.alpha)
    pElemTraceEvent.setAttribute(L"END_COLOR", buf)

    m_pElemRoot.appendChild(pElemTraceEvent, None)

def LoadTraceEvent(self, pEventTrace) -> None:
    strLinkEffect = "ITEM_SCRIPT/TRACE_EVENT"

    pNodeEvent = SelectSingleNode(strLinkEffect.c_str())
    if not pNodeEvent:
        return

    buf = [0,]

    if GetTextWithAttributeName(pNodeEvent, "START_BONE", buf, len(buf)):
        strncpy_s(pEventTrace.strStartBoneName, buf, MAX_DEFAULT_NAME)

    if GetTextWithAttributeName(pNodeEvent, "END_BONE", buf, len(buf)):
        strncpy_s(pEventTrace.strEndBoneName, buf, MAX_DEFAULT_NAME)

    if GetTextWithAttributeName(pNodeEvent, "TEXTURE", buf, len(buf)):
        strncpy_s(pEventTrace.strTexture, buf, MAX_DEFAULT_NAME)

    if GetTextWithAttributeName(pNodeEvent, "START_OFFSET", buf, len(buf)):
        pEventTrace.v3dStartBoneOffset = Helper_String2V3D(buf)

    if GetTextWithAttributeName(pNodeEvent, "END_OFFSET", buf, len(buf)):
        pEventTrace.v3dEndBoneOffset = Helper_String2V3D(buf)

    if GetTextWithAttributeName(pNodeEvent, "EDGE_GAP", buf, len(buf)):
        pEventTrace.fEdgeGap = atof(buf)

    if GetTextWithAttributeName(pNodeEvent, "SPLINE_COUNT", buf, len(buf)):
        pEventTrace.nSplinePointCount = atoi(buf)

    if GetTextWithAttributeName(pNodeEvent, "MAX_EDGE", buf, len(buf)):
        pEventTrace.nMaxEdgeCount = atoi(buf)

    if GetTextWithAttributeName(pNodeEvent, "MAX_LENGTH", buf, len(buf)):
        pEventTrace.fMaxLength = atof(buf)

    if GetTextWithAttributeName(pNodeEvent, "SRC_BLEND", buf, len(buf)):
        pEventTrace.eSrcBlend = atoi(buf)

    if GetTextWithAttributeName(pNodeEvent, "DEST_BLEND", buf, len(buf)):
        pEventTrace.eDestBlend = atoi(buf)

    if GetTextWithAttributeName(pNodeEvent, "START_COLOR", buf, len(buf)):
        pEventTrace.colStartColor = Helper_String2RGBA(buf)

    if GetTextWithAttributeName(pNodeEvent, "END_COLOR", buf, len(buf)):
        pEventTrace.colEndColor = Helper_String2RGBA(buf)

    pNodeEvent.Release()

def SaveAnimTable(self, pProperty) -> "RwBool":
    USES_CONVERSION

    if not m_pElemRoot or not pProperty:
        return False

    pElemAnimTable: "IXMLDOMElement" = None
    m_pXMLDocument.createElement(L"ANIM_TABLE", pElemAnimTable)

    pElemAnimTable.setAttribute(L"ANIM_PATH", A2W(pProperty.GetAnimTable().GetAnimPath().c_str()))

    pMapAnim = pProperty.GetAnimTable().GetTypeAnimMap()
    it: "TYPE_ANIM_MAP_ITER" = None
    for it in range(pMapAnim.begin(), pMapAnim.end()):
        pAnimData = it.second
        if not pAnimData:
            continue

        pElemAnimData = None
        m_pXMLDocument.createElement(L"ANIM_DATA", pElemAnimData)

        buf = [0,]

        pStrAnimKey = CNtlPLItemParser.GetInstance().GetItemMatchTable().GetString(pAnimData.uiAnimKey)
        if pStrAnimKey:
            pElemAnimData.setAttribute(L"KEY", A2W(pStrAnimKey.c_str()))

        m_XMLScriptHelper.SaveAnimData(pElemAnimData, pAnimData)

        pElemAnimTable.appendChild(pElemAnimData, None)

    m_pElemRoot.appendChild(pElemAnimTable, None)

    return True

def LoadAnimTable(self, pProperty) -> "RwBool":
    USES_CONVERSION

    if not pProperty:
        return False


    strAnimTable = "ITEM_SCRIPT/ANIM_TABLE"
    strAnimData = strAnimTable + "/ANIM_DATA"
    pAnimTable = SelectSingleNode(strAnimTable.c_str())
    if pAnimTable:
        szAnimPath = [0,]

        GetTextWithAttributeName(pAnimTable, "ANIM_PATH", szAnimPath, len(szAnimPath))

        strAnimPath = szAnimPath
        pProperty.GetAnimTable().SetAnimPath(strAnimPath)

        pAnimTable.Release()

    pAnimDataList = SelectNodeList(strAnimData.c_str())
    if pAnimDataList:
        listLen = 0
        pAnimDataList.get_length(listLen)
        for i in range(0, listLen):
            pAnimData = None
            pAnimDataList.get_item(i, pAnimData)
            if not pAnimData:
                continue

            pTypeAnimData = NTL_NEW STypeAnimData()

            szKey = [0,]
            szAnimFile = [0,]
            szPlayTime = [0,]

            GetTextWithAttributeName(pAnimData, "KEY", szKey, len(szKey))
            GetTextWithAttributeName(pAnimData, "FILE", szAnimFile, len(szAnimFile))
            GetTextWithAttributeName(pAnimData, "PLAYTIME", szPlayTime, len(szPlayTime))

            pTypeAnimData.uiAnimKey = CNtlPLItemParser.GetInstance().GetItemMatchTable().GetKey(szKey)
            pTypeAnimData.strAnimName = szAnimFile
            pTypeAnimData.fPlayTime = atof(szPlayTime)

            pProperty.GetAnimTable().Add(pTypeAnimData.uiAnimKey, pTypeAnimData)

        pAnimDataList.Release()

    return True

def SaveUpgradeEffect(self, pProperty) -> "RwBool":
    if not pProperty:
        return False

    pUpgradeProp = pProperty.GetUpgradeEffectProperty()
    if not pUpgradeProp:
        return False

    USES_CONVERSION

    pElemUpgradeEffect: "IXMLDOMElement" = None
    m_pXMLDocument.createElement(L"UPGRADE_EFFECT", pElemUpgradeEffect)

    CNtlPLXMLScriptHelper.SaveAttribute(pElemUpgradeEffect, L"BONE_1", pUpgradeProp.szBone1)
    CNtlPLXMLScriptHelper.SaveAttribute(pElemUpgradeEffect, L"BONE_2", pUpgradeProp.szBone2)
    CNtlPLXMLScriptHelper.SaveAttribute(pElemUpgradeEffect, L"OFFSET_1", pUpgradeProp.vOffset1)
    CNtlPLXMLScriptHelper.SaveAttribute(pElemUpgradeEffect, L"OFFSET_2", pUpgradeProp.vOffset2)

    for i in range(0, MAX_UPGRADE_EFFECT_COUNT):
        buf = [ 0, ]
        swprintf_s(buf, 64, L"EFFECT_NAME_%u", i)
        CNtlPLXMLScriptHelper.SaveAttribute(pElemUpgradeEffect, buf, pUpgradeProp.szEffect[i])

    m_pElemRoot.appendChild(pElemUpgradeEffect, None)

    return True

def LoadUpgradeEffect(self, pProperty) -> "RwBool":
    if not pProperty or not pProperty.GetUpgradeEffectProperty():
        return False

    pNode = SelectSingleNode("ITEM_SCRIPT/UPGRADE_EFFECT")
    if not pNode:
        return True

    szBone1 = [0,]
    szBone2 = [0,]
    szOffset1 = [0,]
    szOffset2 = [0,]

    char szEffect[MAX_UPGRADE_EFFECT_COUNT][MAX_DEFAULT_NAME*2]

    GetTextWithAttributeName(pNode, "BONE_1", szBone1, len(szBone1))
    GetTextWithAttributeName(pNode, "BONE_2", szBone2, len(szBone2))
    GetTextWithAttributeName(pNode, "OFFSET_1", szOffset1, len(szOffset1))
    GetTextWithAttributeName(pNode, "OFFSET_2", szOffset2, len(szOffset2))

    szEffectTitle = [ 0, ]

    for i in range(0, MAX_UPGRADE_EFFECT_COUNT):
        sprintf_s(szEffectTitle, "EFFECT_NAME_%u", i)
        GetTextWithAttributeName(pNode, szEffectTitle, szEffect[i], len(szEffect[i]))


    pUpgradeProp = pProperty.GetUpgradeEffectProperty()

    for i in range(0, MAX_UPGRADE_EFFECT_COUNT):
        sprintf_s(pUpgradeProp.szEffect[i], "%s", szEffect[i])

    sprintf_s(pUpgradeProp.szBone1, "%s", szBone1)
    sprintf_s(pUpgradeProp.szBone2, "%s", szBone2)
    pUpgradeProp.vOffset1 = Helper_String2V3D(szOffset1)
    pUpgradeProp.vOffset2 = Helper_String2V3D(szOffset2)

    pNode.Release()

    return True

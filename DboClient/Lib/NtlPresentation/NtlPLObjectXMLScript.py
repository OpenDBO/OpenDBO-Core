# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLObjectXMLScript.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLObjectXMLScript.cpp` (614 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
import atlbase  # surely this is on PyPI
from comutil import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)
from NtlPLObjectXMLScript import *  # noqa: F403 (it is fine)
from NtlPLItemParser import *  # noqa: F403 (it is fine)

def __init__(self):
    m_pElemRoot = None

def __del__(self):
    pass  # TODO(snake): port the rest of this


def SaveObjectScript(self, strFileName, pProperty) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    if not strFileName or not pProperty:
        NTL_RETURN(False)

    Create()

    pPI = None

    m_pXMLDocument.createProcessingInstruction(L"xml", L"version=\"1.0\" encoding = \"UTF-8\"", pPI)
    if not pPI:
        NTL_RETURN(False)
    m_pXMLDocument.appendChild(pPI, None)

    m_pXMLDocument.createElement(L"OBJECT_SCRIPT", m_pElemRoot)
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

    SetIndent(L"indent.xsl")

    hr = m_pXMLDocument.save(strFileName)
    if hr != S_OK:
        NTL_RETURN(False)

    NTL_RETURN(True)

def LoadObjectScript(self, strFileName, pProperty) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    if not pProperty:
        NTL_RETURN(False)

    Create()

    if not Load(strFileName):
        NTL_RETURN(False)

    if not LoadHeader(pProperty):
        NTL_RETURN(False)

    if not LoadBody(pProperty):
        NTL_RETURN(False)

    if not LoadLinkEffect(pProperty):
        NTL_RETURN(False)

    if not LoadAnimTable(pProperty):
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
    pElemTexturePath = None
    pElemAnimPath = None
    pElemMeshFileName = None

    pTextVersion = None
    pTextName = None
    pTextMeshPath = None
    pTextTexturePath = None
    pTextAnimPath = None
    pTextMeshFileName = None


    m_pXMLDocument.createElement(L"HEADER", pElemHeader)
    m_pXMLDocument.createElement(L"VERSION", pElemVersion)
    m_pXMLDocument.createElement(L"NAME", pElemName)
    m_pXMLDocument.createElement(L"MESH_PATH", pElemMeshPath)
    m_pXMLDocument.createElement(L"TEXTURE_PATH", pElemTexturePath)
    m_pXMLDocument.createElement(L"ANIM_PATH", pElemAnimPath)
    m_pXMLDocument.createElement(L"MESH_FILE_NAME", pElemMeshFileName)


    m_pXMLDocument.createTextNode(OBJECT_XML_SCRIPT_VER, pTextVersion)
    m_pXMLDocument.createTextNode(A2W(pProperty.GetName()), pTextName)
    m_pXMLDocument.createTextNode(A2W(pProperty.m_strMeshPath.c_str()), pTextMeshPath)
    m_pXMLDocument.createTextNode(A2W(pProperty.m_strTexPath.c_str()), pTextTexturePath)
    m_pXMLDocument.createTextNode(A2W(pProperty.GetAnimTable().GetAnimPath().c_str()), pTextAnimPath)
    m_pXMLDocument.createTextNode(A2W(pProperty.GetDffName()), pTextMeshFileName)


    pElemVersion.appendChild(pTextVersion, None)
    pElemName.appendChild(pTextName, None)
    pElemMeshPath.appendChild(pTextMeshPath, None)
    pElemTexturePath.appendChild(pTextTexturePath, None)
    pElemAnimPath.appendChild(pTextAnimPath, None)
    pElemMeshFileName.appendChild(pTextMeshFileName, None)


    pElemHeader.appendChild(pElemVersion, None)
    pElemHeader.appendChild(pElemName, None)
    pElemHeader.appendChild(pElemMeshPath, None)
    pElemHeader.appendChild(pElemTexturePath, None)
    pElemHeader.appendChild(pElemAnimPath, None)
    pElemHeader.appendChild(pElemMeshFileName, None)


    m_pElemRoot.appendChild(pElemHeader, None)

    NTL_RETURN(True)

def SaveBody(self, pProperty) -> "RwBool":
    USES_CONVERSION

    NTL_FUNCTION(__FUNCTION__)

    pElemBody = None
    pElemShadow = None
    pElemBBox = None
    pElemUVAnim = None
    pElemUVAnimSpeed = None
    pElemCullingDistance = None
    pElemAnimFile = None
    pElemCollision = None
    pElemCollisonMeshName = None
    pElemObjectType = None
    pElemApplyPVS = None
    pElemObjSound = None
    pElemFlag = None

    m_pXMLDocument.createElement(L"BODY", pElemBody)
    m_pXMLDocument.createElement(L"SHADOW", pElemShadow)
    m_pXMLDocument.createElement(L"BBOX", pElemBBox)
    m_pXMLDocument.createElement(L"UVANIM", pElemUVAnim)
    m_pXMLDocument.createElement(L"UVANIMSPEED", pElemUVAnimSpeed)
    m_pXMLDocument.createElement(L"CULLDIST", pElemCullingDistance)
    m_pXMLDocument.createElement(L"ANIM", pElemAnimFile)
    m_pXMLDocument.createElement(L"PATH_COLLISION", pElemCollision)
    m_pXMLDocument.createElement(L"COLLISON_MESH", pElemCollisonMeshName)
    m_pXMLDocument.createElement(L"OBJECT_TYPE", pElemObjectType)
    m_pXMLDocument.createElement(L"APPLY_PVS", pElemApplyPVS)
    m_pXMLDocument.createElement(L"SOUND", pElemObjSound)
    m_pXMLDocument.createElement(L"FLAG", pElemFlag)

    buf = [0,]

    swprintf_s(buf, L"%d", pProperty.GetEnableShadow())
    pElemShadow.put_text(buf)

    Helper_V3D2StringU(buf, pProperty.GetBBox().inf)
    pElemBBox.setAttribute(L"MIN", buf)
    Helper_V3D2StringU(buf, pProperty.GetBBox().sup)
    pElemBBox.setAttribute(L"MAX", buf)

    pElemUVAnim.put_text(A2W(pProperty.m_strUVAnimFileName.c_str()))

    swprintf_s(buf, L"%.2f", pProperty.GetUVAnimSpeed())
    pElemUVAnimSpeed.put_text(buf)

    swprintf_s(buf, L"%.2f", pProperty.GetCullingDistance())
    pElemCullingDistance.put_text(buf)

    pElemAnimFile.put_text(A2W(pProperty.m_strAnimFileName.c_str()))

    swprintf_s(buf, L"%d", pProperty.GetCollision())
    pElemCollision.put_text(buf)

    pElemCollisonMeshName.put_text(A2W(pProperty.m_strCollisionMeshName.c_str()))

    swprintf_s(buf, L"%d", pProperty.GetObjectType())
    pElemObjectType.put_text(buf)

    swprintf_s(buf, L"%d", pProperty.GetApplyPVS())
    pElemApplyPVS.put_text(buf)

    swprintf_s(buf, L"%d", pProperty.GetFlag())
    pElemFlag.put_text(buf)

    # 사운드 설정
    m_XMLScriptHelper.SaveSoundEvent(pElemObjSound, pProperty.GetSoundProp())

    pElemBody.appendChild(pElemShadow, None)
    pElemBody.appendChild(pElemBBox, None)
    pElemBody.appendChild(pElemUVAnim, None)
    pElemBody.appendChild(pElemUVAnimSpeed, None)
    pElemBody.appendChild(pElemCullingDistance, None)
    pElemBody.appendChild(pElemAnimFile, None)
    pElemBody.appendChild(pElemCollision, None)
    pElemBody.appendChild(pElemCollisonMeshName, None)
    pElemBody.appendChild(pElemObjectType, None)
    pElemBody.appendChild(pElemApplyPVS, None)
    pElemBody.appendChild(pElemFlag, None)
    pElemBody.appendChild(pElemObjSound, None)

    m_pElemRoot.appendChild(pElemBody, None)

    NTL_RETURN(True)

def LoadHeader(self, pProperty) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    if not pProperty:
        NTL_RETURN(False)

    strHeader = "OBJECT_SCRIPT/HEADER/"
    strVersion = strHeader + "VERSION"
    strName = strHeader + "NAME"
    strMeshPath = strHeader + "MESH_PATH"
    strTexturePath = strHeader + "TEXTURE_PATH"
    strAnimPath = strHeader + "ANIM_PATH"
    strMeshFileName = strHeader + "MESH_FILE_NAME"


    szVersion = [0,]
    szName = [0,]
    szMeshPath = [0,]
    szTexturePath = [0,]
    szAnimPath = [0,]
    szMeshFileName = [0,]



    GetDataWithXPath(strVersion.c_str(), szVersion, len(szVersion))
    GetDataWithXPath(strName.c_str(), szName, len(szName))
    GetDataWithXPath(strMeshPath.c_str(), szMeshPath, len(szMeshPath))
    GetDataWithXPath(strTexturePath.c_str(), szTexturePath, len(szTexturePath))
    GetDataWithXPath(strAnimPath.c_str(), szAnimPath, len(szAnimPath))
    GetDataWithXPath(strMeshFileName.c_str(), szMeshFileName, len(szMeshFileName))



    pProperty.SetName(szName)
    pProperty.m_strMeshPath = szMeshPath
    pProperty.m_strTexPath = szTexturePath
    pProperty.m_strAniPath = szAnimPath
    pProperty.GetAnimTable().SetAnimPath(pProperty.m_strAniPath)
    pProperty.SetDffName(szMeshFileName)

    NTL_RETURN(True)

def LoadBody(self, pProperty) -> "RwBool":
    USES_CONVERSION

    NTL_FUNCTION(__FUNCTION__)

    strBody = "OBJECT_SCRIPT/BODY/"
    strShadow = strBody + "SHADOW"
    strBBox = strBody + "BBOX"
    strUVAnim = strBody + "UVANIM"
    strUVAnimSpeed = strBody + "UVANIMSPEED"
    strCullDist = strBody + "CULLDIST"
    strAnimFileName = strBody + "ANIM"
    strCollision = strBody + "PATH_COLLISION"
    strColiisonMeshName = strBody + "COLLISON_MESH"
    strObjectType = strBody + "OBJECT_TYPE"
    strApplyPVS = strBody + "APPLY_PVS"
    strFlag = strBody + "FLAG"
    strSound = strBody + "SOUND"

    szShadow = "1"
    szBBoxMin = [0,]
    szBBoxMax = [0,]
    char szBBoxSize[3][8] = [0,]
    szUVAnim = [0,]
    szUVAnimSpeed = "1"
    szCullDist = "300"
    szAnimFileName = [0,]
    szCollision = [0,]
    szCollisonMeshName = [0,]
    szObjectType = [0,]
    szApplyPVS = "1"
    szFlag = [0,]

    GetDataWithXPath(strShadow.c_str(), szShadow, len(szShadow))
    GetDataWithXPath(strUVAnim.c_str(), szUVAnim, len(szUVAnim))
    GetDataWithXPath(strUVAnimSpeed.c_str(), szUVAnimSpeed, len(szUVAnimSpeed))
    GetDataWithXPath(strCullDist.c_str(), szCullDist, len(szCullDist))
    GetDataWithXPath(strAnimFileName.c_str(), szAnimFileName, len(szAnimFileName))
    GetDataWithXPath(strCollision.c_str(), szCollision, len(szCollision))
    GetDataWithXPath(strColiisonMeshName.c_str(), szCollisonMeshName, len(szCollisonMeshName))
    GetDataWithXPath(strObjectType.c_str(), szObjectType, len(szObjectType))
    GetDataWithXPath(strApplyPVS.c_str(), szApplyPVS, len(szApplyPVS))
    GetDataWithXPath(strFlag.c_str(), szFlag, len(szFlag))

    GetTextWithAttributeName(SelectSingleNode(strBBox.c_str()), "MIN", szBBoxMin, len(szBBoxMin))
    GetTextWithAttributeName(SelectSingleNode(strBBox.c_str()), "MAX", szBBoxMax, len(szBBoxMax))

    pProperty.SetEnableShadow(atoi(szShadow))
    pProperty.m_strUVAnimFileName = szUVAnim
    pProperty.SetUVAnimSpeed(atof(szUVAnimSpeed))
    pProperty.SetCullingDistance(atof(szCullDist))
    pProperty.m_strAnimFileName = szAnimFileName
    pProperty.SetCollision(atoi(szCollision))
    pProperty.m_strCollisionMeshName = szCollisonMeshName
    pProperty.SetObjectType(atoi(szObjectType))
    pProperty.SetApplyPVS(atoi(szApplyPVS))
    pProperty.SetFlag(atoi(szFlag))

    bbox: "RwBBox" = None
    bbox.inf = Helper_String2V3D(szBBoxMin)
    bbox.sup = Helper_String2V3D(szBBoxMax)
    pProperty.SetBBox(bbox)

    # 사운드
    m_XMLScriptHelper.LoadSoundEvent(SelectSingleNode(strSound.c_str()), pProperty.GetSoundProp())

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
    strLinkEffect = "OBJECT_SCRIPT/LINK_EFFECT/"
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
                char szOffsetPosValue[3][MAX_DEFAULT_NAME / 3] = [0,]

                GetTextWithAttributeName(pNodeLinkEffect, "NAME", szEffectName, len(szEffectName))
                GetTextWithAttributeName(pNodeLinkEffect, "BONE", szBoneName, len(szBoneName))
                GetTextWithAttributeName(pNodeLinkEffect, "ATTACH_BONE", szAttachBone, len(szAttachBone))
                GetTextWithAttributeName(pNodeLinkEffect, "OFFSET_POS", szOffsetPos, len(szOffsetPos))

                pLinkEffect = NTL_NEW SEventLinkEffect()
                sprintf_s(pLinkEffect.chEffectName, "%s", szEffectName)
                sprintf_s(pLinkEffect.chBoneName, "%s", szBoneName)
                pLinkEffect.bAttachBone = atoi(szAttachBone)

                for i in range(0, 3):
                    Helper_StringSplit(szOffsetPos, szOffsetPosValue[i], len(szOffsetPosValue[i]), ";", i)

                pLinkEffect.vOffsetPos.x = atof(szOffsetPosValue[0])
                pLinkEffect.vOffsetPos.y = atof(szOffsetPosValue[1])
                pLinkEffect.vOffsetPos.z = atof(szOffsetPosValue[2])

                pProperty.m_vLinkEffect.push_back(pLinkEffect)
    return True

def SaveAnimTable(self, pProperty) -> "RwBool":
    USES_CONVERSION

    NTL_FUNCTION(__FUNCTION__)

    if not m_pElemRoot or not pProperty:
        NTL_RETURN(False)

    pElemAnimTable: "IXMLDOMElement" = None

    m_pXMLDocument.createElement(L"ANIM_TABLE", pElemAnimTable)

    pMapAnim = pProperty.GetAnimTable().GetTypeAnimMap()
    it: "TYPE_ANIM_MAP_ITER" = None
    for it in range(pMapAnim.begin(), pMapAnim.end()):
        pAnimData = it.second
        if pAnimData:
            pAnimData.AnimEventSort()

            pElemAnimData = None

            m_pXMLDocument.createElement(L"ANIM_DATA", pElemAnimData)

            buf = [0,]

            pElemAnimData.setAttribute(L"KEY", L"")

            m_XMLScriptHelper.SaveAnimData(pElemAnimData, pAnimData)


            for i in range(0, pAnimData.vecAnimEvent.size()):
                if not pAnimData.vecAnimEvent[i]:
                    continue

                pElemEvent = None

                m_pXMLDocument.createElement(L"ANIM_EVENT", pElemEvent)

                swprintf(buf, L"%d", pAnimData.vecAnimEvent[i].eEventID)
                pElemEvent.setAttribute(L"ID", buf)

                swprintf(buf, L"%.2f", pAnimData.vecAnimEvent[i].fTime)
                pElemEvent.setAttribute(L"TIME", buf)

                match pAnimData.vecAnimEvent[i].eEventID:
                    case EVENT_ANIM_VISUAL_SOUND:
                        m_XMLScriptHelper.SaveSoundEvent(pElemEvent, pAnimData.vecAnimEvent[i])
                    break
                    case EVENT_ANIM_VISUAL_EFFECT:
                        m_XMLScriptHelper.SaveEffectEvent(pElemEvent, pAnimData.vecAnimEvent[i])
                    break
                    case EVENT_ANIM_TMQ:
                        m_XMLScriptHelper.SaveTMQEvent(pElemEvent, pAnimData.vecAnimEvent[i])
                    break
                    case EVENT_ANIM_ALPHA:
                        m_XMLScriptHelper.SaveAlphaEvent(pElemEvent, pAnimData.vecAnimEvent[i])
                    break
                    case EVENT_ANIM_EXPLOSION:
                        m_XMLScriptHelper.SaveExplosionEvent(pElemEvent, pAnimData.vecAnimEvent[i])
                    break
                    case _:
                        NTL_ASSERTE(not "Not Event ID")
                    break
                pElemAnimData.appendChild(pElemEvent, None)
            pElemAnimTable.appendChild(pElemAnimData, None)

    m_pElemRoot.appendChild(pElemAnimTable, None)

    NTL_RETURN(True)

def LoadAnimTable(self, pProperty) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    strAnimTable = "OBJECT_SCRIPT/ANIM_TABLE/"
    strAnimData = strAnimTable + "ANIM_DATA"
    pAnimDataList = SelectNodeList(strAnimData.c_str())
    if pAnimDataList:
        listLen = 0
        pAnimDataList.get_length(listLen)
        for i in range(0, listLen):
            pAnimData = None
            pAnimDataList.get_item(i, pAnimData)
            if pAnimData:
                pTypeAnimData = NTL_NEW STypeAnimData()
                m_XMLScriptHelper.LoadAnimData(pAnimData, pTypeAnimData)

                # 이벤트
                pEventList = None
                pAnimData.selectNodes(L"ANIM_EVENT", pEventList)
                if pEventList:
                    eventCount = 0
                    pEventList.get_length(eventCount)
                    for i in range(0, eventCount):
                        pNodeEvent = None
                        pEventList.get_item(i, pNodeEvent)
                        if pNodeEvent:
                            szEventID = [0,]
                            szTime = [0,]

                            GetTextWithAttributeName(pNodeEvent, "ID", szEventID, 8)
                            GetTextWithAttributeName(pNodeEvent, "TIME", szTime, 8)
                            nEventID = atoi(szEventID)
                            match nEventID:
                                case EVENT_ANIM_VISUAL_EFFECT:
                                    pEventEffect = NTL_NEW SEventVisualEffect()
                                    pEventEffect.fTime = atof(szTime)
                                    m_XMLScriptHelper.LoadEffectEvent(pNodeEvent, pEventEffect)
                                    pTypeAnimData.vecAnimEvent.push_back(pEventEffect)
                                break
                                case EVENT_ANIM_VISUAL_SOUND:
                                    pSoundEvent = NTL_NEW SEventSound()
                                    pSoundEvent.fTime = atof(szTime)
                                    m_XMLScriptHelper.LoadSoundEvent(pNodeEvent, pSoundEvent)
                                    pTypeAnimData.vecAnimEvent.push_back(pSoundEvent)
                                break
                                case EVENT_ANIM_TMQ:
                                    pEventTMQ = NTL_NEW SEventAnimCinematic()
                                    pEventTMQ.fTime = atof(szTime)
                                    m_XMLScriptHelper.LoadTMQEvent(pNodeEvent, pEventTMQ)
                                    pTypeAnimData.vecAnimEvent.push_back(pEventTMQ)
                                break
                                case EVENT_ANIM_ALPHA:
                                    pEventAlpha = NTL_NEW SEventAlpha()
                                    pEventAlpha.fTime = atof(szTime)
                                    m_XMLScriptHelper.LoadAlphaEvent(pNodeEvent, pEventAlpha)
                                    pTypeAnimData.vecAnimEvent.push_back(pEventAlpha)
                                break
                                case EVENT_ANIM_EXPLOSION:
                                    pEventExplosion = NTL_NEW SEventExplosion()
                                    pEventExplosion.fTime = atof(szTime)
                                    m_XMLScriptHelper.LoadExplosionEvent(pNodeEvent, pEventExplosion)
                                    pTypeAnimData.vecAnimEvent.push_back(pEventExplosion)
                                break
                pProperty.GetAnimTable().Add(pTypeAnimData.uiAnimKey, pTypeAnimData)

    NTL_RETURN(True)

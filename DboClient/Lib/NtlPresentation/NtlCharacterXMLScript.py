# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlCharacterXMLScript.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlCharacterXMLScript.cpp` (1398 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlCharacterXMLScript import *  # noqa: F403 (it is fine)
from NtlPLCharacterParser import *  # noqa: F403 (it is fine)
import atlbase  # surely this is on PyPI
from comutil import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)
from NtlPLXMLScriptHelper import *  # noqa: F403 (it is fine)

def __init__(self):
    m_pElemRoot = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SaveCharacterScript(self, strFileName, pProperty) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    if not pProperty:
        NTL_RETURN(False)

    Create()

    pPI = None

    m_pXMLDocument.createProcessingInstruction(L"xml", L"version=\"1.0\" encoding = \"UTF-8\"", pPI)
    if not pPI:
        NTL_RETURN(False)
    m_pXMLDocument.appendChild(pPI, None)

    m_pXMLDocument.createElement(L"MODEL_SCRIPT", m_pElemRoot)
    if not m_pElemRoot:
        NTL_RETURN(False)

    m_pXMLDocument.appendChild(m_pElemRoot, None)

    if not SaveHeader(pProperty):
        NTL_RETURN(False)

    if not SaveBoneData(pProperty):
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

def LoadCharacterScript(self, strFileName, pProperty) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    if not pProperty:
        NTL_RETURN(False)

    Create()

    if not Load(strFileName):
        NTL_RETURN(False)

    if not LoadHeader(pProperty):
        NTL_RETURN(False)

    if not LoadLinkEffect(pProperty):
        NTL_RETURN(False)

    if not LoadBoneData(pProperty):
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
    pElemKeyName = None
    pElemMeshFilePath = None
    pElemMeshFileName = None
    pElemTexturePath = None
    pElemAnimPath = None
    pElemSoundPath = None
    pElemAnimBBox = None
    pElemUnknown = None
    pElemFaceCamera = None
    pElemFlag = None
    pElemAlphaDist = None

    m_pXMLDocument.createElement(L"HEADER", pElemHeader)
    m_pXMLDocument.createElement(L"VERSION", pElemVersion)
    m_pXMLDocument.createElement(L"NAME", pElemKeyName)
    m_pXMLDocument.createElement(L"MESH_FILE_PATH", pElemMeshFilePath)
    m_pXMLDocument.createElement(L"MESH_FILE_NAME", pElemMeshFileName)
    m_pXMLDocument.createElement(L"TEXTURE_PATH", pElemTexturePath)
    m_pXMLDocument.createElement(L"ANIM_PATH", pElemAnimPath)
    m_pXMLDocument.createElement(L"SOUND_PATH", pElemSoundPath)
    m_pXMLDocument.createElement(L"ANIM_BBOX", pElemAnimBBox)
    m_pXMLDocument.createElement(L"UNKNOWN", pElemUnknown)
    m_pXMLDocument.createElement(L"FACE_CAMERA", pElemFaceCamera)
    m_pXMLDocument.createElement(L"FLAG", pElemFlag)
    m_pXMLDocument.createElement(L"ALPHA_DIST", pElemAlphaDist)

    pElemVersion.put_text(CHARACTER_XML_SCRIPT_VER)
    pElemKeyName.put_text(A2W(pProperty.GetName()))
    pElemMeshFilePath.put_text(A2W(pProperty.GetBaseMeshFilePath().c_str()))
    pElemMeshFileName.put_text(A2W(pProperty.GetBaseMeshFileName().c_str()))
    pElemTexturePath.put_text(A2W(pProperty.GetTexturePath().c_str()))
    pElemAnimPath.put_text(A2W(pProperty.GetAnimTable().GetAnimPath().c_str()))
    pElemSoundPath.put_text(A2W(pProperty.GetSoundPath().c_str()))

    # Flag
    buf = [0,]
    swprintf_s(buf, L"%d", pProperty.GetFlag())
    pElemFlag.put_text(buf)

    # Anim BBox

    bboxAnim = pProperty.GetAnimBBox()
    fAnimBBoxX = bboxAnim.sup.x - bboxAnim.inf.x
    fAnimBBoxY = bboxAnim.sup.y - bboxAnim.inf.y
    fAnimBBoxZ = bboxAnim.sup.z - bboxAnim.inf.z
    swprintf(buf, L"%.2f;%.2f;%.2f", fAnimBBoxX, fAnimBBoxY, fAnimBBoxZ)
    pElemAnimBBox.put_text(buf)

    # unknown data
    for i in range(0, pProperty.m_vLinkUnknownProp.size()):
        pUnknown = pProperty.m_vLinkUnknownProp[i]
        if not pUnknown:
            continue

        pSubElem = None

        buf = [ 0, ]

        m_pXMLDocument.createElement(L"IDK", pSubElem)
        m_XMLScriptHelper.SaveAttribute(pSubElem, L"COUNT", pUnknown.nUnknown)
        m_XMLScriptHelper.SaveAttribute(pSubElem, L"POS", pUnknown.m_vUnknownPos)
        m_XMLScriptHelper.SaveAttribute(pSubElem, L"POS_2", pUnknown.m_vUnknownPos2)

        pElemUnknown.appendChild(pSubElem, None)

    m_pElemRoot.appendChild(pElemUnknown, None)

    # Face Camera
    m_XMLScriptHelper.SaveAttribute(pElemFaceCamera, L"POS", pProperty.GetFaceCameraPos())
    m_XMLScriptHelper.SaveAttribute(pElemFaceCamera, L"LOOKAT", pProperty.GetFaceCameraLookAt())

    # Alpha Distance
    swprintf_s(buf, L"%.2f", pProperty.GetAlphaDistance())
    pElemAlphaDist.put_text(buf)

    pElemHeader.appendChild(pElemVersion, None)
    pElemHeader.appendChild(pElemKeyName, None)
    pElemHeader.appendChild(pElemMeshFilePath, None)
    pElemHeader.appendChild(pElemMeshFileName, None)
    pElemHeader.appendChild(pElemTexturePath, None)
    pElemHeader.appendChild(pElemAnimPath, None)
    pElemHeader.appendChild(pElemSoundPath, None)
    pElemHeader.appendChild(pElemAnimBBox, None)
    pElemHeader.appendChild(pElemFaceCamera, None)
    pElemHeader.appendChild(pElemFlag, None)
    pElemHeader.appendChild(pElemAlphaDist, None)

    m_pElemRoot.appendChild(pElemHeader, None)

    NTL_RETURN(True)

def SaveBoneData(self, pProperty) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    if not m_pElemRoot or not pProperty:
        NTL_RETURN(False)

    pElemBoneData = None
    pElemBoneCount = None
    pElemEnableBoneScale = None
    pElemEnableBaseScale = None
    pElemPosOffset = None
    pElemBaseScale = None
    pElemBoneScaleData = None

    m_pXMLDocument.createElement(L"BONE_DATA", pElemBoneData)
    m_pXMLDocument.createElement(L"BONE_COUNT", pElemBoneCount)
    m_pXMLDocument.createElement(L"ENABLE_BONE_SCALE", pElemEnableBoneScale)
    m_pXMLDocument.createElement(L"ENABLE_BASE_SCALE", pElemEnableBaseScale)
    m_pXMLDocument.createElement(L"POS_OFFSET", pElemPosOffset)
    m_pXMLDocument.createElement(L"BASE_SCALE", pElemBaseScale)
    m_pXMLDocument.createElement(L"BONE_SCALE_DATA", pElemBoneScaleData)

    buf = [0,]
    swprintf(buf, L"%d", pProperty.GetBoneScaleData().nBoneCount)
    pElemBoneCount.put_text(buf)

    swprintf(buf, L"%d", pProperty.GetBoneScaleData().bBoneScale)
    pElemEnableBoneScale.put_text(buf)

    swprintf(buf, L"%d", pProperty.GetBoneScaleData().bBaseScale)
    pElemEnableBaseScale.put_text(buf)

    swprintf(buf, L"%.2f", pProperty.GetBoneScaleData().vPosOffset.y)
    pElemPosOffset.put_text(buf)

    swprintf(buf, L"%.2f", pProperty.GetBoneScaleData().vBaseScale.x)
    pElemBaseScale.put_text(buf)

    # Bone Scale이 활성화 되어있을때만 저장한다.
    if pProperty.GetBoneScaleData().bBoneScale:
        for i in range(0, pProperty.GetBoneScaleData().nBoneCount):
            pElemBoneScale = None
            m_pXMLDocument.createElement(L"BONE_SCALE", pElemBoneScale)

            m_XMLScriptHelper.SaveAttribute(pElemBoneScale, L"LENGTH", pProperty.GetBoneScaleData().BoneScale[i].fLength)
            m_XMLScriptHelper.SaveAttribute(pElemBoneScale, L"WIDTH", pProperty.GetBoneScaleData().BoneScale[i].fWidth)

            pElemBoneScaleData.appendChild(pElemBoneScale, None)

    pElemBoneData.appendChild(pElemBoneCount, None)
    pElemBoneData.appendChild(pElemEnableBoneScale, None)
    pElemBoneData.appendChild(pElemEnableBaseScale, None)
    pElemBoneData.appendChild(pElemPosOffset, None)
    pElemBoneData.appendChild(pElemBaseScale, None)
    pElemBoneData.appendChild(pElemBoneScaleData, None)

    m_pElemRoot.appendChild(pElemBoneData, None)

    NTL_RETURN(True)

def SaveLinkEffect(self, pProperty) -> "RwBool":
    pElemLinkEffect: "IXMLDOMElement" = None

    m_pXMLDocument.createElement(L"LINK_EFFECT", pElemLinkEffect)

    for i in range(0, pProperty.m_vLinkEffect.size()):
        pLinkEffect = pProperty.m_vLinkEffect[i]
        if not pLinkEffect:
            continue

        pElemEffect = None

        buf = [0,]

        m_pXMLDocument.createElement(L"EFFECT", pElemEffect)

        m_XMLScriptHelper.SaveAttribute(pElemEffect, L"NAME", pLinkEffect.chEffectName)
        m_XMLScriptHelper.SaveAttribute(pElemEffect, L"BONE", pLinkEffect.chBoneName)
        m_XMLScriptHelper.SaveAttribute(pElemEffect, L"ATTACH_BONE", pLinkEffect.bAttachBone)
        m_XMLScriptHelper.SaveAttribute(pElemEffect, L"OFFSET_POS", pLinkEffect.vOffsetPos)

        pElemLinkEffect.appendChild(pElemEffect, None)

    m_pElemRoot.appendChild(pElemLinkEffect, None)

    return True

def SaveAnimTable(self, pProperty) -> "RwBool":
    USES_CONVERSION

    NTL_FUNCTION(__FUNCTION__)

    if not m_pElemRoot or not pProperty:
        NTL_RETURN(False)

    buf = [0,]

    pElemAnimTable: "IXMLDOMElement" = None
    m_pXMLDocument.createElement(L"ANIM_TABLE", pElemAnimTable)

    # Walk Speed
    m_XMLScriptHelper.SaveAttribute(pElemAnimTable, L"WALK", pProperty.GetInitWalkFrontAnimSpeed())
    m_XMLScriptHelper.SaveAttribute(pElemAnimTable, L"RUN", pProperty.GetInitRunFrontAnimSpeed())

    pMapAnim = pProperty.GetAnimTable().GetTypeAnimMap()
    it: "TYPE_ANIM_MAP_ITER" = None
    for it in range(pMapAnim.begin(), pMapAnim.end()):
        pAnimData = it.second
        if pAnimData:
            pAnimData.AnimEventSort()

            pElemAnimData = None

            m_pXMLDocument.createElement(L"ANIM_DATA", pElemAnimData)

            pstrAnimKey = CNtlPLCharacterParser.GetInstance().GetPCMatchTable().GetString(pAnimData.uiAnimKey)

            if not pstrAnimKey:
                # PC 테이블에 없으면 NPC 테이블에서 찾아본다.
                pstrAnimKey = CNtlPLCharacterParser.GetInstance().GetNPCMatchTable().GetString(pAnimData.uiAnimKey)
                if not pstrAnimKey:
                    pstrAnimKey = CNtlPLCharacterParser.GetInstance().GetMobMatchTable().GetString(pAnimData.uiAnimKey)

            if pstrAnimKey:
                m_XMLScriptHelper.SaveAttribute(pElemAnimData, L"KEY", pstrAnimKey.c_str())
            else:
                m_XMLScriptHelper.SaveAttribute(pElemAnimData, L"KEY", "")

            m_XMLScriptHelper.SaveAnimData(pElemAnimData, pAnimData)


            for i in range(0, pAnimData.vecAnimEvent.size()):
                if not pAnimData.vecAnimEvent[i] or pAnimData.vecAnimEvent[i].fTime < 0.0:
                    continue

                pElemEvent = None

                m_pXMLDocument.createElement(L"ANIM_EVENT", pElemEvent)

                m_XMLScriptHelper.SaveAttribute(pElemEvent, L"ID", pAnimData.vecAnimEvent[i].eEventID)
                m_XMLScriptHelper.SaveAttribute(pElemEvent, L"TIME", pAnimData.vecAnimEvent[i].fTime)

                match pAnimData.vecAnimEvent[i].eEventID:
                    case EVENT_ANIM_HIT:
                        SaveHitEvent(pElemEvent, pAnimData.vecAnimEvent[i])
                    break
                    case EVENT_ANIM_VISUAL_SOUND:
                        m_XMLScriptHelper.SaveSoundEvent(pElemEvent, pAnimData.vecAnimEvent[i])
                    break
                    case EVENT_ANIM_VISUAL_EFFECT:
                        m_XMLScriptHelper.SaveEffectEvent(pElemEvent, pAnimData.vecAnimEvent[i])
                    break
                    case EVENT_ANIM_FOOT_STEP:
                        SaveFootStepEvent(pElemEvent, pAnimData.vecAnimEvent[i])
                    break
                    case EVENT_ANIM_WEIGHT_TIME:
                        pEventSlowTime = pAnimData.vecAnimEvent[i]
                        m_XMLScriptHelper.SaveAttribute(pElemEvent, L"LIFE", pEventSlowTime.fLifeTime)
                        m_XMLScriptHelper.SaveAttribute(pElemEvent, L"WEIGHT", pEventSlowTime.fWeightValue)
                    break
                    case EVENT_ANIM_TRACE_EFFECT:
                        SaveTraceEvent(pElemEvent, pAnimData.vecAnimEvent[i])
                    break
                    case EVENT_ANIM_SUB_WEAPON:
                        SaveSubWeaponEvent(pElemEvent, pAnimData.vecAnimEvent[i])
                    break
                    case EVENT_ANIM_POST_EFFECT:
                        SavePostEffectEvent(pElemEvent, pAnimData.vecAnimEvent[i])
                    break
                    case EVENT_ANIM_SUMMON_PET:  # Summon Pet은 Time외에 저장 값이 없다.
                        break
                    case EVENT_ANIM_ALPHA:
                        m_XMLScriptHelper.SaveAlphaEvent(pElemEvent, pAnimData.vecAnimEvent[i])
                    break
                    case EVENT_ANIM_DIRECT:
                        SaveDirectEvent(pElemEvent, pAnimData.vecAnimEvent[i])
                    break
                    case EVENT_ANIM_COLOR_CHANGE:
                        SaveColorChangeEvent(pElemEvent, pAnimData.vecAnimEvent[i])
                    break
                    case EVENT_ANIM_STRETCH:
                        SaveStretchEvent(pElemEvent, pAnimData.vecAnimEvent[i])
                    break
                    case EVENT_ANIM_TRIGGER:
                        SaveTriggerEvent(pElemEvent, pAnimData.vecAnimEvent[i])
                    break
                    case EVENT_ANIM_SKILL_CANCEL:
                        SaveSkillCancelEvent(pElemEvent, pAnimData.vecAnimEvent[i])
                    break
                    case _:
                        NTL_ASSERTE(not "Not Event ID")
                    break

                pElemAnimData.appendChild(pElemEvent, None)

            pElemAnimTable.appendChild(pElemAnimData, None)

    m_pElemRoot.appendChild(pElemAnimTable, None)

    NTL_RETURN(True)

def LoadHeader(self, pProperty) -> "RwBool":
    USES_CONVERSION

    NTL_FUNCTION(__FUNCTION__)

    if not pProperty:
        NTL_RETURN(False)

    strHeader = "MODEL_SCRIPT/HEADER/"
    strVersion = strHeader + "VERSION"
    strMeshFilePath = strHeader + "MESH_FILE_PATH"
    strMeshFileName = strHeader + "MESH_FILE_NAME"
    strTexturePath = strHeader + "TEXTURE_PATH"
    strAnimPath = strHeader + "ANIM_PATH"
    strSoundPath = strHeader + "SOUND_PATH"
    strKeyName = strHeader + "NAME"
    strAnimBBox = strHeader + "ANIM_BBOX"
    strFaceCamera = strHeader + "FACE_CAMERA"
    strFlag = strHeader + "FLAG"
    strAlphaDist = strHeader + "ALPHA_DIST"

    szVersion = [0,]
    szFilePath = [0,]
    szFileName = [0,]
    szTexturePath = [0,]
    szAnimPath = [0,]
    szSoundPath = [0,]
    szKeyName = [0,]
    szAnimBBox = [0,]
    szFlag = [0,]
    szAlphaDist = [0,]

    GetDataWithXPath(strVersion.c_str(), szVersion, 256)
    GetDataWithXPath(strKeyName.c_str(), szKeyName, len(szKeyName))
    GetDataWithXPath(strMeshFilePath.c_str(), szFilePath, len(szFilePath))
    GetDataWithXPath(strMeshFileName.c_str(), szFileName, 256)
    GetDataWithXPath(strTexturePath.c_str(), szTexturePath, 256)
    GetDataWithXPath(strAnimPath.c_str(), szAnimPath, len(szAnimPath))
    GetDataWithXPath(strSoundPath.c_str(), szSoundPath, len(szSoundPath))
    GetDataWithXPath(strAnimBBox.c_str(), szAnimBBox, len(szAnimBBox))
    GetDataWithXPath(strFlag.c_str(), szFlag, len(szFlag))
    GetDataWithXPath(strAlphaDist.c_str(), szAlphaDist, len(szAlphaDist))

    pProperty.m_strVer = atoi(szVersion)
    pProperty.SetName(szKeyName)
    pProperty.SetFlag(atoi(szFlag))
    pProperty.m_strMeshPath = szFilePath
    pProperty.m_TypeMeshFileName = szFileName
    pProperty.m_strTexturePath = szTexturePath
    strLoadAnimPath = szAnimPath
    pProperty.GetAnimTable().SetAnimPath(strLoadAnimPath)
    pProperty.m_strSoundPath = szSoundPath
    pProperty.SetAlphaDistance(atof(szAlphaDist))


    # Anim BBox ("0.1;0.1;0.1" 형식이다)
    szAnimBBoxX = [0,]
    szAnimBBoxY = [0,]
    szAnimBBoxZ = [0,]
    pIndex = strstr(szAnimBBox, ";")
    if pIndex:
        pIndex2 = strstr(pIndex + 1, ";")
        strncpy(szAnimBBoxX, szAnimBBox, pIndex - szAnimBBox)
        strncpy(szAnimBBoxY, pIndex + 1, pIndex2 - pIndex - 1)
        strcpy(szAnimBBoxZ, pIndex2 + 1)

        animBBox: "RwBBox" = None
        fAnimBoxInfoX = atof(szAnimBBoxX)
        fAnimBoxInfoY = atof(szAnimBBoxY)
        fAnimBoxInfoZ = atof(szAnimBBoxZ)

        animBBox.sup.x = fAnimBoxInfoX / 2.0
        animBBox.sup.y = fAnimBoxInfoY
        animBBox.sup.z = fAnimBoxInfoZ / 2.0
        animBBox.inf.x = -(fAnimBoxInfoX / 2.0)
        animBBox.inf.y = 0.0
        animBBox.inf.z = -(fAnimBoxInfoZ / 2.0)

        pProperty.SetAnimBBox(animBBox)

    # Face Camera
    pNodeFaceCamera = SelectSingleNode(A2W(strFaceCamera.c_str()))
    if pNodeFaceCamera:
        szFaceCameaPos = [0,]
        szFaceCameraHeight = [0,]

        GetTextWithAttributeName(pNodeFaceCamera, "POS", szFaceCameaPos, len(szFaceCameaPos))
        GetTextWithAttributeName(pNodeFaceCamera, "LOOKAT", szFaceCameraHeight, len(szFaceCameraHeight))

        pProperty.SetFaceCameraPos(Helper_String2V3D(szFaceCameaPos))
        pProperty.SetFaceCameraLookAt(Helper_String2V3D(szFaceCameraHeight))

    NTL_RETURN(True)

def LoadBoneData(self, pProperty) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    if not pProperty:
        NTL_RETURN(False)

    strBoneData = "MODEL_SCRIPT/BONE_DATA/"
    strBoneCount = strBoneData + "BONE_COUNT"
    strEnableBoneScale = strBoneData + "ENABLE_BONE_SCALE"
    strEnableBaseScale = strBoneData + "ENABLE_BASE_SCALE"
    strPosOffset = strBoneData + "POS_OFFSET"
    strBaseScale = strBoneData + "BASE_SCALE"
    strBoneScale = strBoneData + "BONE_SCALE_DATA/BONE_SCALE"
    szBoneCount = [0,]
    szEnableBoneScale = [0,]
    szEnableBaseScale = [0,]
    szPosOffset = [0,]
    szBaseScale = [0,]

    GetDataWithXPath(strBoneCount.c_str(), szBoneCount, 256)
    GetDataWithXPath(strEnableBoneScale.c_str(), szEnableBoneScale, 256)
    GetDataWithXPath(strEnableBaseScale.c_str(), szEnableBaseScale, 256)
    GetDataWithXPath(strPosOffset.c_str(), szPosOffset, 256)
    GetDataWithXPath(strBaseScale.c_str(), szBaseScale, 256)

    pProperty.GetBoneScaleData().nBoneCount = atoi(szBoneCount)
    pProperty.GetBoneScaleData().bBoneScale = atoi(szEnableBoneScale)
    pProperty.GetBoneScaleData().bBaseScale = atoi(szEnableBaseScale)
    pProperty.GetBoneScaleData().vPosOffset.x = atof(szPosOffset)
    pProperty.GetBoneScaleData().vPosOffset.y = atof(szPosOffset)
    pProperty.GetBoneScaleData().vPosOffset.z = atof(szPosOffset)
    pProperty.GetBoneScaleData().vBaseScale.x = atof(szBaseScale)
    pProperty.GetBoneScaleData().vBaseScale.y = atof(szBaseScale)
    pProperty.GetBoneScaleData().vBaseScale.z = atof(szBaseScale)

    if pProperty.GetBoneScaleData().bBoneScale:
        pBoneScaleList = SelectNodeList(strBoneScale.c_str())
        if pBoneScaleList:
            listLen = 0
            pBoneScaleList.get_length(listLen)
            for i in range(0, listLen):
                pNode = None
                pBoneScaleList.get_item(i, pNode)
                if pNode:
                    szBoneLength = [0,]
                    szBoneWidth = [0,]
                    GetTextWithAttributeName(pNode, "LENGTH", szBoneLength, 8)
                    GetTextWithAttributeName(pNode, "WIDTH", szBoneWidth, 8)
                    pProperty.GetBoneScaleData().BoneScale[i].fLength = atof(szBoneLength)
                    pProperty.GetBoneScaleData().BoneScale[i].fWidth = atof(szBoneWidth)

    NTL_RETURN(True)

def LoadLinkEffect(self, pProperty) -> "RwBool":
    strLinkEffect = "MODEL_SCRIPT/LINK_EFFECT/"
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

def LoadAnimTable(self, pProperty) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    strAnimTable = "MODEL_SCRIPT/ANIM_TABLE"
    strAnimData = strAnimTable + "/ANIM_DATA"

    # Walk Speed
    szWalkAnimSpeed = [0,]
    szRunAnimSpeed = [0,]

    pAnimTable = SelectSingleNode(strAnimTable.c_str())
    if GetTextWithAttributeName(pAnimTable, "WALK", szWalkAnimSpeed, len(szWalkAnimSpeed)):
        pProperty.SetInitWalkFrontAnimSpeed(atof(szWalkAnimSpeed))

    if GetTextWithAttributeName(pAnimTable, "RUN", szRunAnimSpeed, len(szRunAnimSpeed)):
        pProperty.SetInitRunFrontAnimSpeed(atof(szRunAnimSpeed))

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

                #by HongHoDong (2006. 5. 19) Key값이 변경이 되거나 했을 경우 문제가 생기므로 MatchTable에서 KeyID를 가져오도록 한다.
                #저장된 KeyID는 Server용에서 사용을 한다.
                szKey = [0,]
                GetTextWithAttributeName(pAnimData, "KEY", szKey, len(szKey))

                pTypeAnimData.uiAnimKey = CNtlPLCharacterParser.GetInstance().GetPCMatchTable().GetKey(szKey)
                if pTypeAnimData.uiAnimKey == INVALID_GRAPHIC_ANIMATION_ID:
                    pTypeAnimData.uiAnimKey = CNtlPLCharacterParser.GetInstance().GetNPCMatchTable().GetKey(szKey)
                    if pTypeAnimData.uiAnimKey == INVALID_GRAPHIC_ANIMATION_ID:
                        pTypeAnimData.uiAnimKey = CNtlPLCharacterParser.GetInstance().GetMobMatchTable().GetKey(szKey)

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
                            if nEventID == EVENT_ANIM_HIT:
                                pHitEvent = NTL_NEW SEventAnimHit()
                                pHitEvent.fTime = atof(szTime)

                                LoadHitEvent(pNodeEvent, pHitEvent)

                                pTypeAnimData.vecAnimEvent.push_back(pHitEvent)
                            elif nEventID == EVENT_ANIM_VISUAL_SOUND:
                                pSoundEvent = NTL_NEW SEventSound()
                                pSoundEvent.fTime = atof(szTime)
                                m_XMLScriptHelper.LoadSoundEvent(pNodeEvent, pSoundEvent)

                                pTypeAnimData.vecAnimEvent.push_back(pSoundEvent)
                            elif nEventID == EVENT_ANIM_VISUAL_EFFECT:
                                pEventEffect = NTL_NEW SEventVisualEffect()
                                pEventEffect.fTime = atof(szTime)
                                m_XMLScriptHelper.LoadEffectEvent(pNodeEvent, pEventEffect)

                                pTypeAnimData.vecAnimEvent.push_back(pEventEffect)
                            elif nEventID == EVENT_ANIM_FOOT_STEP:
                                pEventFootStep = NTL_NEW SEventFootStep()
                                pEventFootStep.fTime = atof(szTime)

                                LoadFootStepEvent(pNodeEvent, pEventFootStep)

                                pTypeAnimData.vecAnimEvent.push_back(pEventFootStep)
                            elif nEventID == EVENT_ANIM_WEIGHT_TIME:
                                pEventSlowTime = NTL_NEW SEventWeightTime()
                                szLifeTIme = [0,]
                                szWeightValue = [0,]

                                GetTextWithAttributeName(pNodeEvent, "LIFE", szLifeTIme, len(szLifeTIme))
                                GetTextWithAttributeName(pNodeEvent, "WEIGHT", szWeightValue, len(szWeightValue))

                                pEventSlowTime.fTime = atof(szTime)
                                pEventSlowTime.fLifeTime = atof(szLifeTIme)
                                pEventSlowTime.fWeightValue = atof(szWeightValue)

                                pTypeAnimData.vecAnimEvent.push_back(pEventSlowTime)
                            elif nEventID == EVENT_ANIM_TRACE_EFFECT:
                                pEventTrace = NTL_NEW SEventTrace()
                                pEventTrace.fTime = atof(szTime)

                                LoadTraceEvent(pNodeEvent, pEventTrace)

                                pTypeAnimData.vecAnimEvent.push_back(pEventTrace)

                            elif nEventID == EVENT_ANIM_SUB_WEAPON:
                                pEventSubWeapon = NTL_NEW SEventSubWeapon()
                                pEventSubWeapon.fTime = atof(szTime)

                                LoadSubWeaponEvent(pNodeEvent, pEventSubWeapon)

                                pTypeAnimData.vecAnimEvent.push_back(pEventSubWeapon)
                            elif nEventID == EVENT_ANIM_POST_EFFECT:
                                pEventPostEffect = NTL_NEW SEventPostEffect()
                                pEventPostEffect.fTime = atof(szTime)

                                LoadPostEffectEvent(pNodeEvent, pEventPostEffect)

                                pTypeAnimData.vecAnimEvent.push_back(pEventPostEffect)
                            elif nEventID == EVENT_ANIM_SUMMON_PET:
                                pEventSummonPet = NTL_NEW SEventSummonPet()
                                pEventSummonPet.fTime = atof(szTime)

                                pTypeAnimData.vecAnimEvent.push_back(pEventSummonPet)
                            elif nEventID == EVENT_ANIM_ALPHA:
                                pEventAlpha = NTL_NEW SEventAlpha()
                                pEventAlpha.fTime = atof(szTime)

                                m_XMLScriptHelper.LoadAlphaEvent(pNodeEvent, pEventAlpha)

                                pTypeAnimData.vecAnimEvent.push_back(pEventAlpha)
                            elif nEventID == EVENT_ANIM_DIRECT:
                                pEventDirect = NTL_NEW SEventDirect()
                                pEventDirect.fTime = atof(szTime)
                                LoadDirectEvent(pNodeEvent, pEventDirect)
                                pTypeAnimData.vecAnimEvent.push_back(pEventDirect)
                            elif nEventID == EVENT_ANIM_COLOR_CHANGE:
                                pEvent = NTL_NEW SEventColorChange()
                                pEvent.fTime = atof(szTime)
                                LoadColorChangeEvent(pNodeEvent, pEvent)
                                pTypeAnimData.vecAnimEvent.push_back(pEvent)
                            elif nEventID == EVENT_ANIM_STRETCH:
                                pEvent = NTL_NEW SEventStretch()
                                pEvent.fTime = atof(szTime)
                                LoadStretchEvent(pNodeEvent, pEvent)
                                pTypeAnimData.vecAnimEvent.push_back(pEvent)
                            elif nEventID == EVENT_ANIM_TRIGGER:
                                pEvent = NTL_NEW SEventTrigger()
                                pEvent.fTime = atof(szTime)
                                LoadTriggerEvent(pNodeEvent, pEvent)
                                pTypeAnimData.vecAnimEvent.push_back(pEvent)
                            elif nEventID == EVENT_ANIM_SKILL_CANCEL:
                                pEvent = NTL_NEW SEventSkillCancel()
                                pEvent.fTime = atof(szTime)
                                LoadSkillCancelEvent(pNodeEvent, pEvent)
                                pTypeAnimData.vecAnimEvent.push_back(pEvent)
                            else:
                                NTL_ASSERTE(not "Not Event ID")



                pProperty.GetAnimTable().Add(pTypeAnimData.uiAnimKey, pTypeAnimData)

    NTL_RETURN(True)

def SaveTraceEvent(self, pElemEvent, pEventTrace) -> None:
    USES_CONVERSION

    if not pElemEvent or not pEventTrace:
        return

    buf = [0,]

    swprintf(buf, L"%.2f", pEventTrace.fLifeTime)
    pElemEvent.setAttribute(L"LIFE", buf)

    swprintf(buf, L"%.2f", pEventTrace.fEdgeLifeTime)
    pElemEvent.setAttribute(L"EDGE_LIFE", buf)

    swprintf(buf, L"%d", pEventTrace.eAttachType)
    pElemEvent.setAttribute(L"ATTACH_TYPE", buf)

    swprintf(buf, L"%d", pEventTrace.eTraceKind)
    pElemEvent.setAttribute(L"TRACE_KIND", buf)

    pElemEvent.setAttribute(L"START_BONE", A2W(pEventTrace.strStartBoneName))
    pElemEvent.setAttribute(L"END_BONE", A2W(pEventTrace.strEndBoneName))
    pElemEvent.setAttribute(L"TEXTURE", A2W(pEventTrace.strTexture))

    Helper_V3D2StringU(buf, pEventTrace.v3dStartBoneOffset)
    pElemEvent.setAttribute(L"START_OFFSET", buf)

    Helper_V3D2StringU(buf, pEventTrace.v3dEndBoneOffset)
    pElemEvent.setAttribute(L"END_OFFSET", buf)

    swprintf(buf, L"%.2f", pEventTrace.fEdgeGap)
    pElemEvent.setAttribute(L"EDGE_GAP", buf)

    swprintf(buf, L"%d", pEventTrace.nSplinePointCount)
    pElemEvent.setAttribute(L"SPLINE_COUNT", buf)

    swprintf(buf, L"%d", pEventTrace.nMaxEdgeCount)
    pElemEvent.setAttribute(L"MAX_EDGE", buf)

    swprintf(buf, L"%.2f", pEventTrace.fMaxLength)
    pElemEvent.setAttribute(L"MAX_LENGTH", buf)

    swprintf(buf, L"%d", pEventTrace.eSrcBlend)
    pElemEvent.setAttribute(L"SRC_BLEND", buf)

    swprintf(buf, L"%d", pEventTrace.eDestBlend)
    pElemEvent.setAttribute(L"DEST_BLEND", buf)

    swprintf(buf, L"%d;%d;%d;%d", pEventTrace.colStartColor.red, pEventTrace.colStartColor.green, pEventTrace.colStartColor.blue, pEventTrace.colStartColor.alpha)
    pElemEvent.setAttribute(L"START_COLOR", buf)

    swprintf(buf, L"%d;%d;%d;%d", pEventTrace.colEndColor.red, pEventTrace.colEndColor.green, pEventTrace.colEndColor.blue, pEventTrace.colEndColor.alpha)
    pElemEvent.setAttribute(L"END_COLOR", buf)

def LoadTraceEvent(self, pNodeEvent, pEventTrace) -> None:
    if not pNodeEvent or not pEventTrace:
        return

    buf = [0,]

    if GetTextWithAttributeName(pNodeEvent, "LIFE", buf, len(buf)):
        pEventTrace.fLifeTime = atof(buf)

    if GetTextWithAttributeName(pNodeEvent, "EDGE_LIFE", buf, len(buf)):
        pEventTrace.fEdgeLifeTime = atof(buf)

    if GetTextWithAttributeName(pNodeEvent, "ATTACH_TYPE", buf, len(buf)):
        pEventTrace.eAttachType = (SEventTrace.EAttachType)atoi(buf)

    if GetTextWithAttributeName(pNodeEvent, "TRACE_KIND", buf, len(buf)):
        pEventTrace.eTraceKind = (SEventTrace.ETraceKind)atoi(buf)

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

def SaveSubWeaponEvent(self, pElemEvent, pEventSubWeapon) -> None:
    if not pElemEvent or not pEventSubWeapon:
        return

    buf = [0,]

    swprintf(buf, L"%d", pEventSubWeapon.eSubWeaponActiveFlag)
    pElemEvent.setAttribute(L"ACTIVE", buf)


def LoadSubWeaponEvent(self, pNodeEvent, pEventSubWeapon) -> None:
    if not pNodeEvent or not pEventSubWeapon:
        return

    buf = [0,]

    if GetTextWithAttributeName(pNodeEvent, "ACTIVE", buf, len(buf)):
        pEventSubWeapon.eSubWeaponActiveFlag = atoi(buf)


def SavePostEffectEvent(self, pElemEvent, pEventPostEffect) -> None:
    if not pElemEvent or not pEventPostEffect:
        return

    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"NAME", pEventPostEffect.szPostEffectName)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"TARGET", pEventPostEffect.eTarget)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"OFFSET", pEventPostEffect.v3dOffset)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"CENTER_FIX", pEventPostEffect.bCenterFixEnable)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"TARGET_HEIGHT", pEventPostEffect.fTargetHeight)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"PC_BONE", pEventPostEffect.szPCBoneName)

def LoadPostEffectEvent(self, pNodeEvent, pPostEffect) -> None:
    if not pNodeEvent or not pPostEffect:
        return

    USES_CONVERSION

    buf = [0,]

    if GetTextWithAttributeName(pNodeEvent, "NAME", buf, len(buf)):
        strcpy(pPostEffect.szPostEffectName, buf)

    if GetTextWithAttributeName(pNodeEvent, "TARGET", buf, len(buf)):
        pPostEffect.eTarget = atoi(buf)

    if GetTextWithAttributeName(pNodeEvent, "OFFSET", buf, len(buf)):
        pPostEffect.v3dOffset = Helper_String2V3D(buf)

    if GetTextWithAttributeName(pNodeEvent, "CENTER_FIX", buf, len(buf)):
        pPostEffect.bCenterFixEnable = atoi(buf)

    if GetTextWithAttributeName(pNodeEvent, "TARGET_HEIGHT", buf, len(buf)):
        pPostEffect.fTargetHeight = atof(buf)

    if GetTextWithAttributeName(pNodeEvent, "PC_BONE", buf, len(buf)):
        strcpy_s(pPostEffect.szPCBoneName, buf)

def SaveHitEvent(self, pElemEvent, pEventHit) -> None:
    if not pElemEvent or not pEventHit:
        return

    buf = [0,]

    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"BEHAVIOR", pEventHit.eTargetBehavior)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"KB2PUSH", pEventHit.bKB2Push)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"DAMAGE", pEventHit.uiDamage)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"POWER", pEventHit.bPowerEffect)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"TYPE", pEventHit.eAttackType)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"HAND", pEventHit.eHandType)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"BONE", pEventHit.chBoneName)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"SUB_WEAPON_BONE", pEventHit.nSubWeaponFlag)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"EFFECT", pEventHit.uiProjectileEffectType)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"SHOT", pEventHit.eProjectileShotType)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"PROJ_NAME", pEventHit.chProjectileEffectName)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"PROJ_SPEED", pEventHit.fProjectileSpeed)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"TARGET_ATTACH_BONE", pEventHit.bTargetAttach)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"TARGET_EFFECT", pEventHit.chTargetEffectName)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"TARGET_EFFECT_TYPE", pEventHit.eTargetEffectType)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"SUBTARGET_EFFECT", pEventHit.chSubTargetEffect)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"TARGET_SOUND", pEventHit.chTargetSoundName)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"SOUND_TYPE", pEventHit.eSoundType)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"HIT_SOUND_ECHO", pEventHit.bHitSoundEcho)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"TARGET_HEIGHT", pEventHit.fTargetHeight)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"WORD_EFFECT", pEventHit.chWordEffect)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"SHAKE", pEventHit.bCameraShake)

    # 추가 데이터 저장
    if pEventHit.eAttackType == ATTACK_TYPE_ENERGY:
        match pEventHit.uiProjectileEffectType:
            case BEID_PROJ_HISSIDAN:
                m_XMLScriptHelper.SaveAttribute(pElemEvent, L"HISSIDAN_APPLY_ANGLE", pEventHit.uEffectTypeExtraData.hissidanData.bApplyAngle)
            m_XMLScriptHelper.SaveAttribute(pElemEvent, L"HISSIDIAN_DIR", pEventHit.uEffectTypeExtraData.hissidanData.v2dAngle)
            break
            case BEID_PROJ_HELLZONE:
                m_XMLScriptHelper.SaveAttribute(pElemEvent, L"HOIDAN_OFFSET", pEventHit.uEffectTypeExtraData.hellZoneData.vTargetEffectOffset)
            m_XMLScriptHelper.SaveAttribute(pElemEvent, L"HOIDAN_WAIT_TIME", pEventHit.uEffectTypeExtraData.hellZoneData.fTargetEffectStartWaitTime)
            m_XMLScriptHelper.SaveAttribute(pElemEvent, L"HOIDAN_SPEED", pEventHit.uEffectTypeExtraData.hellZoneData.fTargetEffectSpeed)
            break
            case BEID_PROJ_MULTI_HISSIDAN:
                # Hissidan의 개수만큼 저장한다. (count는 저장하지 않아도 된다. 로드할때 읽은만큼 count를 설정한다)
                for cnt in range(0, pEventHit.uEffectTypeExtraData.multiHissidanData.nCount):
                    pElemMultiHissidanDir = None
                    m_pXMLDocument.createElement(L"MULTI_HISSIDAN_DIR", pElemMultiHissidanDir)
                    Helper_V2D2StringU(buf, pEventHit.uEffectTypeExtraData.multiHissidanData.pArrayAngle[cnt])
                    pElemMultiHissidanDir.put_text(buf)
                    pElemEvent.appendChild(pElemMultiHissidanDir, None)
            break

    # 카메라 셰이크
    if pEventHit.bCameraShake:
        m_XMLScriptHelper.SaveAttribute(pElemEvent, L"SHAKE_FACTOR", pEventHit.fCameraShakeFactor)
        m_XMLScriptHelper.SaveAttribute(pElemEvent, L"SHAKE_MAX_HEIGHT", pEventHit.fCameraShakeMaxHeight)

def LoadHitEvent(self, pNodeEvent, pEventHit) -> None:
    szBehavior = [0,]
    szKB2Push = [0,]
    szDamage = [0,]
    szPower = [0,]
    szType = [0,]
    szHand = [0,]
    szBone = [0,]
    szSubWeaponBone = [0,]
    szEffect = [0,]
    szProjShot = [0,]
    szProjName = [0,]
    szProjSpeed = [0,]
    szAttachBone = [0,]
    szTargetEffectName = [0,]
    szTargetEffectType = [0,]
    szSubTargetEffect = [0,]
    szTargetSoundName = [0,]
    szTargetSoundType = [0,]
    szHitSoundEcho = [0,]
    szTargetHeight = [0,]
    szWordEffect = [0,]
    szCameraShake = [0,]
    szShakeFactor = [0,]
    szShakeMaxHeight = [0,]
    szHoidanOffset = [0,]
    szHoidanStartWaitTime = [0,]
    szHoidanSpeed = [0,]
    szHissiDianDir = [0,]
    szHissidanApplyDir = [0,]

    GetTextWithAttributeName(pNodeEvent, "BEHAVIOR", szBehavior, len(szBehavior))
    GetTextWithAttributeName(pNodeEvent, "KB2PUSH", szKB2Push, len(szKB2Push))
    GetTextWithAttributeName(pNodeEvent, "DAMAGE", szDamage, len(szDamage))
    GetTextWithAttributeName(pNodeEvent, "POWER", szPower, len(szPower))
    GetTextWithAttributeName(pNodeEvent, "TYPE", szType, len(szType))
    GetTextWithAttributeName(pNodeEvent, "HAND", szHand, len(szHand))
    GetTextWithAttributeName(pNodeEvent, "BONE", szBone, len(szBone))
    GetTextWithAttributeName(pNodeEvent, "SUB_WEAPON_BONE", szSubWeaponBone, len(szSubWeaponBone))
    GetTextWithAttributeName(pNodeEvent, "EFFECT", szEffect, len(szEffect))
    GetTextWithAttributeName(pNodeEvent, "SHOT", szProjShot, len(szProjShot))
    GetTextWithAttributeName(pNodeEvent, "PROJ_NAME", szProjName, len(szProjName))
    GetTextWithAttributeName(pNodeEvent, "TARGET_ATTACH_BONE", szAttachBone, len(szAttachBone))
    GetTextWithAttributeName(pNodeEvent, "TARGET_EFFECT", szTargetEffectName, len(szTargetEffectName))
    GetTextWithAttributeName(pNodeEvent, "TARGET_EFFECT_TYPE", szTargetEffectType, len(szTargetEffectType))
    GetTextWithAttributeName(pNodeEvent, "SUBTARGET_EFFECT", szSubTargetEffect, len(szSubTargetEffect))
    GetTextWithAttributeName(pNodeEvent, "TARGET_SOUND", szTargetSoundName, len(szTargetSoundName))
    GetTextWithAttributeName(pNodeEvent, "SOUND_TYPE", szTargetSoundType, len(szTargetSoundType))
    GetTextWithAttributeName(pNodeEvent, "HIT_SOUND_ECHO", szHitSoundEcho, len(szHitSoundEcho))
    GetTextWithAttributeName(pNodeEvent, "TARGET_HEIGHT", szTargetHeight, len(szTargetHeight))
    GetTextWithAttributeName(pNodeEvent, "WORD_EFFECT", szWordEffect, len(szWordEffect))
    GetTextWithAttributeName(pNodeEvent, "SHAKE", szCameraShake, len(szCameraShake))
    GetTextWithAttributeName(pNodeEvent, "HOIDAN_OFFSET", szHoidanOffset, len(szHoidanOffset))
    GetTextWithAttributeName(pNodeEvent, "HOIDAN_WAIT_TIME", szHoidanStartWaitTime, len(szHoidanStartWaitTime))
    GetTextWithAttributeName(pNodeEvent, "HOIDAN_SPEED", szHoidanSpeed, len(szHoidanSpeed))
    GetTextWithAttributeName(pNodeEvent, "HISSIDIAN_DIR", szHissiDianDir, len(szHissiDianDir))
    GetTextWithAttributeName(pNodeEvent, "HISSIDAN_APPLY_ANGLE", szHissidanApplyDir, len(szHissidanApplyDir))


    if GetTextWithAttributeName(pNodeEvent, "PROJ_SPEED", szProjSpeed, len(szProjSpeed)):
        pEventHit.fProjectileSpeed = atof(szProjSpeed)

    pEventHit.eTargetBehavior = atoi(szBehavior)
    pEventHit.bKB2Push = atoi(szKB2Push)
    pEventHit.uiDamage = atoi(szDamage)
    pEventHit.bPowerEffect = atoi(szPower)
    pEventHit.eAttackType = atoi(szType)
    pEventHit.eHandType = atoi(szHand)
    sprintf(pEventHit.chBoneName, "%s", szBone)
    pEventHit.nSubWeaponFlag = atoi(szSubWeaponBone)
    pEventHit.uiProjectileEffectType = atoi(szEffect)
    pEventHit.eProjectileShotType = atoi(szProjShot)
    sprintf(pEventHit.chProjectileEffectName, "%s", szProjName)
    pEventHit.bTargetAttach = atoi(szAttachBone)
    sprintf(pEventHit.chTargetEffectName, "%s", szTargetEffectName)
    pEventHit.eTargetEffectType = atoi(szTargetEffectType)
    sprintf(pEventHit.chSubTargetEffect, "%s", szSubTargetEffect)
    sprintf(pEventHit.chTargetSoundName, "%s", szTargetSoundName)
    pEventHit.eSoundType = atoi(szTargetSoundType)
    pEventHit.bHitSoundEcho = atoi(szHitSoundEcho)
    pEventHit.fTargetHeight = atof(szTargetHeight)
    sprintf(pEventHit.chWordEffect, "%s", szWordEffect)
    pEventHit.bCameraShake = atoi(szCameraShake)

    # 추가 데이터를 읽어들인다.
    if pEventHit.eAttackType == ATTACK_TYPE_ENERGY:
        match pEventHit.uiProjectileEffectType:
            case BEID_PROJ_HISSIDAN:
                pEventHit.uEffectTypeExtraData.hissidanData.bApplyAngle = atoi(szHissidanApplyDir)
            pEventHit.uEffectTypeExtraData.hissidanData.v2dAngle = Helper_String2V2D(szHissiDianDir)
            break
            case BEID_PROJ_MULTI_HISSIDAN:
                pMultiHissidanList: "IXMLDOMNodeList" = None
            pNodeEvent.selectNodes(L"MULTI_HISSIDAN_DIR", pMultiHissidanList)
            if pMultiHissidanList:
                lDirCount = 0
                szDir = [0,]

                pMultiHissidanList.get_length(lDirCount)
                pEventHit.uEffectTypeExtraData.multiHissidanData.nCount = lDirCount  # count
                pEventHit.uEffectTypeExtraData.multiHissidanData.pArrayAngle = NTL_NEW RwV2d[lDirCount]  # 동적 할당한다.

                for k in range(0, lDirCount):
                    pNodeDir = None
                    pMultiHissidanList.get_item(k, pNodeDir)
                    if pNodeDir:
                        bstr = None
                        pNodeDir.get_text(bstr)
                        wcscpy_s(szDir, 32, bstr)
                        pEventHit.uEffectTypeExtraData.multiHissidanData.pArrayAngle[k] = Helper_String2V2D(szDir)

                        .SysFreeString(bstr)
            break
            case BEID_PROJ_HELLZONE:
                pEventHit.uEffectTypeExtraData.hellZoneData.vTargetEffectOffset = Helper_String2V3D(szHoidanOffset)
            pEventHit.uEffectTypeExtraData.hellZoneData.fTargetEffectStartWaitTime = atof(szHoidanStartWaitTime)
            pEventHit.uEffectTypeExtraData.hellZoneData.fTargetEffectSpeed = atof(szHoidanSpeed)
            break

    # 카메라 셰이크
    if pEventHit.bCameraShake:
        if GetTextWithAttributeName(pNodeEvent, "SHAKE_FACTOR", szShakeFactor, len(szShakeFactor)):
            pEventHit.fCameraShakeFactor = atof(szShakeFactor)

        if GetTextWithAttributeName(pNodeEvent, "SHAKE_MAX_HEIGHT", szShakeMaxHeight, len(szShakeMaxHeight)):
            pEventHit.fCameraShakeMaxHeight = atof(szShakeMaxHeight)

def SaveFootStepEvent(self, pElemEvent, pEventFootStep) -> None:
    if not pElemEvent or not pEventFootStep:
        return

    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"TYPE", pEventFootStep.eFootStepType)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"MOB_TYPE", pEventFootStep.eFootStepMobType)

def LoadFootStepEvent(self, pNodeEvent, pFootStep) -> None:
    if not pNodeEvent or not pFootStep:
        return

    buf = [0,]

    if GetTextWithAttributeName(pNodeEvent, "TYPE", buf, len(buf)):
        pFootStep.eFootStepType = atoi(buf)

    if GetTextWithAttributeName(pNodeEvent, "MOB_TYPE", buf, len(buf)):
        pFootStep.eFootStepMobType = atoi(buf)

def SaveDirectEvent(self, pElemEvent, pEventDirect) -> None:
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"TYPE", pEventDirect.eType)

def LoadDirectEvent(self, pNodeEvent, pEventDirect) -> None:
    buf = [0,]
    if GetTextWithAttributeName(pNodeEvent, "TYPE", buf, len(buf)):
        pEventDirect.eType = atoi(buf)

def SaveColorChangeEvent(self, pElemEvent, pEvent) -> None:
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"TYPE", pEvent.eType)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"EDGE", pEvent.colorEdge)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"BODY", pEvent.colorBody)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"ADD", pEvent.colorAdd)

def LoadColorChangeEvent(self, pNodeEvent, pEvent) -> None:
    buf = [0,]
    if GetTextWithAttributeName(pNodeEvent, "TYPE", buf, len(buf)):
        pEvent.eType = atoi(buf)
    if GetTextWithAttributeName(pNodeEvent, "EDGE", buf, len(buf)):
        pEvent.colorEdge = Helper_String2RGBA(buf)
    if GetTextWithAttributeName(pNodeEvent, "BODY", buf, len(buf)):
        pEvent.colorBody = Helper_String2RGBA(buf)
    if GetTextWithAttributeName(pNodeEvent, "ADD", buf, len(buf)):
        pEvent.colorAdd = Helper_String2RGBA(buf)

def SaveStretchEvent(self, pElemEvent, pEvent) -> None:
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"TYPE", pEvent.eType)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"BONE1", pEvent.szBoneName[0])
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"BONE2", pEvent.szBoneName[1])
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"SPEED", pEvent.fStretchSpeed)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"WITDH", pEvent.fWidth)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"ACCEL", pEvent.fAccel)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"SCALE_BONE", pEvent.szScaleBone)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"SCALE", pEvent.fScaleSize)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"AXIS", pEvent.szAxisBone)
    m_XMLScriptHelper.SaveAttribute(pElemEvent, L"EFFECT", pEvent.szTargetEffect)

def LoadStretchEvent(self, pNodeEvent, pEvent) -> None:
    buf = [0,]
    if GetTextWithAttributeName(pNodeEvent, "TYPE", buf, MAX_DEFAULT_NAME):
        pEvent.eType = atoi(buf)

    GetTextWithAttributeName(pNodeEvent, "BONE1", pEvent.szBoneName[0], MAX_DEFAULT_NAME)
    GetTextWithAttributeName(pNodeEvent, "BONE2", pEvent.szBoneName[1], MAX_DEFAULT_NAME)

    if GetTextWithAttributeName(pNodeEvent, "SPEED", buf, len(buf)):
        pEvent.fStretchSpeed = atof(buf)

    if GetTextWithAttributeName(pNodeEvent, "WIDTH", buf, len(buf)):
        pEvent.fWidth = atof(buf)

    if GetTextWithAttributeName(pNodeEvent, "ACCEL", buf, len(buf)):
        pEvent.fAccel = atof(buf)

    GetTextWithAttributeName(pNodeEvent, "SCALE_BONE", pEvent.szScaleBone, MAX_DEFAULT_NAME)

    if GetTextWithAttributeName(pNodeEvent, "SCALE", buf, len(buf)):
        pEvent.fScaleSize = atof(buf)

    GetTextWithAttributeName(pNodeEvent, "AXIS", pEvent.szAxisBone, MAX_DEFAULT_NAME)

    GetTextWithAttributeName(pNodeEvent, "EFFECT", pEvent.szTargetEffect, MAX_DEFAULT_NAME)

def SaveTriggerEvent(self, pElemEvent, pEvent) -> None:
    pass  # TODO(snake): port the rest of this


def LoadTriggerEvent(self, pNodeEvent, pEvent) -> None:
    pass  # TODO(snake): port the rest of this

def SaveSkillCancelEvent(self, pElemEvent, pEvent) -> None:
    pass  # TODO(snake): port the rest of this

def LoadSkillCancelEvent(self, pNodeEvent, pEvent) -> None:
    pass  # TODO(snake): port the rest of this

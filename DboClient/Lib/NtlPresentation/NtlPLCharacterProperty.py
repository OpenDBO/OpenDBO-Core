# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLCharacterProperty.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLCharacterProperty.cpp` (199 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLCharacterProperty import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)
from NtlCharacterXMLScript import *  # noqa: F403 (it is fine)

unsigned int CNtlPLCharacterProperty.m_strVer
str CNtlPLCharacterProperty.m_strCharacterDataPath = "./devdata/character/"

def __init__(self):
    SetClassID("CNtlPLCharacterProperty")
    ZeroMemory(m_bboxAnim, len(m_bboxAnim))
    ZeroMemory(m_vFaceCameraPos, len(m_vFaceCameraPos))
    ZeroMemory(m_vFaceCameraLookAt, len(m_vFaceCameraLookAt))

    m_vFaceCameraPos.y = 1.0
    m_vFaceCameraPos.z = 0.5
    m_vFaceCameraLookAt.y = 1.0
    m_fInitWalkFrontAnimSpeed = 1.0
    m_fInitRunFrontAnimSpeed = 1.0
    m_fAlphaDistance = 0.0

    m_vLinkEffect.reserve(10)

def __del__(self):
    m_TypeAnimTable.Destroy()

    for i in range(0, m_vLinkEffect.size()):
        NTL_DELETE(m_vLinkEffect[i])

#
# xml file로 object property data를 save하는 함수
# \param pDoc는 xml wrapping class pointer.
# \param pNod는 유효한 xml node.
#
def Save(self, pDoc, pNode) -> "RwBool":
    return True

#
# xml file로부터 object property data를 loading하는 함수
# \param pDoc는 xml wrapping class pointer.
# \param pNod는 유효한 xml node.
#
def Load(self, pDoc, pNode) -> "RwBool":
    NTL_FUNCTION("CNtlPLCharacterProperty::Load")

    NTL_PRE(pDoc)
    NTL_PRE(pNode)

    chScriptFileName = [None] * 256  # was char[256]
    chBuffer = [None] * 256  # was char[256]

    if not pDoc.GetTextWithAttributeName(pNode, "NAME", chBuffer, len(chBuffer)):
        NTL_RETURN(False)
    strcpy_s(chScriptFileName, 256, m_strCharacterDataPath.c_str())
    strcat_s(chScriptFileName, 256, chBuffer)

    if not LoadScript(chScriptFileName):
        NtlLogFilePrintArgs("[ModelTool] %s Load Fail", chScriptFileName)
        NTL_ASSERTFAIL("")
        NTL_RETURN(False)
    NTL_RETURN(True)

def LoadScript(self, strFileName) -> "RwBool":
    NTL_FUNCTION("CNtlPLCharacterProperty::LoadScript")

    m_TypeAnimTable.Destroy()

    xmlScript: "CNtlCharacterXMLScript" = None
    bReturn = xmlScript.LoadCharacterScript(strFileName.c_str(), self)

    return bReturn

def SaveScript(self, strFileName) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    xmlScript: "CNtlCharacterXMLScript" = None
    bReturn = xmlScript.SaveCharacterScript(strFileName.c_str(), self)

    return bReturn

def SaveSerialize(self, sOut) -> None:
    sOut<<m_strName
    sOut<<m_uiFlag
    sOut<<m_strTexturePath
    sOut<<m_strSoundPath
    sOut<<m_TypeMeshFileName
    sOut<<m_strMeshPath
    sOut<<m_fAlphaDistance

    # Link Effect List
    sOut<<m_vLinkEffect.size()
    for i in range(0, m_vLinkEffect.size()):
        if m_vLinkEffect[i]:
            sOut.In(m_vLinkEffect[i], len(SEventLinkEffect))

    # Anim Table
    m_TypeAnimTable.SaveSerialize(sOut)

    # Bone Data
    m_TypeBoneData.SaveSerialize(sOut)

    # BBox
    sOut.In(m_bboxAnim, len(RwBBox))

    # Unknown
    sOut << m_vLinkUnknownProp.size()
    for i in range(0, m_vLinkUnknownProp.size()):
        if m_vLinkUnknownProp[i]:
            sOut.In(m_vLinkUnknownProp[i], len(sUNKNOWN_CHAR_PROP))

    #Face Camera
    sOut.In(m_vFaceCameraPos, len(RwV3d))
    sOut.In(m_vFaceCameraLookAt, len(RwV3d))

    # Walk Speed
    sOut<<m_fInitRunFrontAnimSpeed
    sOut<<m_fInitWalkFrontAnimSpeed

def LoadSerialize(self, sIn) -> None:
    sIn>>m_strName
    sIn>>m_uiFlag
    sIn>>m_strTexturePath
    sIn>>m_strSoundPath
    sIn>>m_TypeMeshFileName
    sIn>>m_strMeshPath
    sIn>>m_fAlphaDistance

    # Link Effect List
    uiLinkEffectSize = 0
    sIn>>uiLinkEffectSize

    for i in range(0, uiLinkEffectSize):
        pEventLinkEffect = NTL_NEW SEventLinkEffect()
        sIn.Out(pEventLinkEffect, len(SEventLinkEffect))
        m_vLinkEffect.push_back(pEventLinkEffect)

    # Anim Table
    m_TypeAnimTable.LoadSerialize(sIn)

    # Bone Data
    m_TypeBoneData.LoadSerialize(sIn)

    # BBox
    sIn.Out(m_bboxAnim, len(RwBBox))

    # Unknown
    uiUnknownCount = 0
    sIn >> uiUnknownCount

    for i in range(0, uiUnknownCount):
        pProp = NTL_NEW sUNKNOWN_CHAR_PROP()
        sIn.Out(pProp, len(sUNKNOWN_CHAR_PROP))
        m_vLinkUnknownProp.push_back(pProp)

    # Face Camera
    sIn.Out(m_vFaceCameraPos, len(RwV3d))
    sIn.Out(m_vFaceCameraLookAt, len(RwV3d))

    # Walk Speed
    sIn>>m_fInitWalkFrontAnimSpeed
    sIn>>m_fInitRunFrontAnimSpeed

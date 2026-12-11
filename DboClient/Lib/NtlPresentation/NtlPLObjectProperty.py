# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLObjectProperty.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLObjectProperty.cpp` (155 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLObjectProperty import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLObjectXMLScript import *  # noqa: F403 (it is fine)
from NtLPlApi import *  # noqa: F403 (it is fine)

unsigned int CNtlPLObjectProperty.m_strVer
str CNtlPLObjectProperty.m_strObjectDataPath = "devdata/Object/"
str CNtlPLObjectProperty.m_strMeshPath
str CNtlPLObjectProperty.m_strAniPath
str CNtlPLObjectProperty.m_strTexPath = "texture/object/"


def __init__(self):
    SetClassID("CNtlPLObjectProperty")

    ZeroMemory(m_bbox, len(m_bbox))

    m_bShadow = True
    m_fUvAnimSpeed = 1.0
    m_fCullingDistance = 1024
    m_bCollision = False
    m_eObjectType = E_OBJECT_NORMAL
    m_bApplyPVS = True

    m_SoundProp.bLoop = True  # �⺻ ����� �׻� Loop�̴�.


def __del__(self):
    m_TypeAnimTable.Destroy()

    for i in range(0, m_vLinkEffect.size()):
        NTL_DELETE(m_vLinkEffect[i])


def Load(self, pDoc, pNode) -> "RwBool":
    NTL_FUNCTION("CNtlPLObjecProperty::Load")

    NTL_PRE(pDoc)
    NTL_PRE(pNode)

    chBuffer = [None] * XML_PARSING_BUFFER_SIZE  # was char[XML_PARSING_BUFFER_SIZE]

    # id
    if not pDoc.GetTextWithAttributeName(pNode, "NAME", chBuffer, XML_PARSING_BUFFER_SIZE):
        NTL_RETURN(False)
    strFileName = m_strObjectDataPath
    strFileName += chBuffer

    if not LoadScript(strFileName.c_str()):
        NTL_ASSERTFAIL("Not Find Object File: " << strFileName.c_str())
        NTL_RETURN(False)

    NTL_RETURN(True)

def Save(self, pDoc, pNode) -> "RwBool":
    return True

def SaveScript(self, strFileName) -> "RwBool":
    xmlScript: "CNtlPLObjectXMLScript" = None
    return xmlScript.SaveObjectScript(strFileName.c_str(), self)

def LoadScript(self, strFileName) -> "RwBool":
    m_TypeAnimTable.Destroy()

    xmlScript: "CNtlPLObjectXMLScript" = None
    return xmlScript.LoadObjectScript(strFileName, self)

def SaveSerialize(self, sOut) -> None:
    sOut<<m_strName
    sOut<<m_uiFlag
    sOut<<m_strDffFile
    sOut<<m_strUVAnimFileName
    sOut<<m_strAnimFileName
    sOut<<m_strCollisionMeshName

    # Link Effect List
    sOut<<m_vLinkEffect.size()
    for i in range(0, m_vLinkEffect.size()):
        if m_vLinkEffect[i]:
            sOut.In(m_vLinkEffect[i], len(SEventLinkEffect))

    # BBox
    sOut.In(m_bbox, len(RwBBox))

    sOut<<m_bCollision
    sOut<<m_bShadow
    sOut<<m_fUvAnimSpeed
    sOut<<m_fCullingDistance
    sOut<<m_eObjectType
    sOut<<m_bApplyPVS
    sOut.In(m_SoundProp, len(m_SoundProp))

    m_TypeAnimTable.SaveSerialize(sOut)

def LoadSerialize(self, sIn) -> None:
    m_TypeAnimTable.Destroy()

    sIn>>m_strName
    sIn>>m_uiFlag
    sIn>>m_strDffFile
    sIn>>m_strUVAnimFileName
    sIn>>m_strAnimFileName
    sIn>>m_strCollisionMeshName

    # Link Effect List
    uiLinkEffectSize = 0
    sIn>>uiLinkEffectSize
    for i in range(0, uiLinkEffectSize):
        pEventLinkEffect = NTL_NEW SEventLinkEffect()
        sIn.Out(pEventLinkEffect, len(SEventLinkEffect))
        m_vLinkEffect.push_back(pEventLinkEffect)

    # BBox
    sIn.Out(m_bbox, len(RwBBox))

    sIn>>m_bCollision
    sIn>>m_bShadow
    sIn>>m_fUvAnimSpeed
    sIn>>m_fCullingDistance
    sIn>>E2I(m_eObjectType)
    sIn>>m_bApplyPVS
    sIn.Out(m_SoundProp, len(m_SoundProp))

    m_TypeAnimTable.LoadSerialize(sIn)

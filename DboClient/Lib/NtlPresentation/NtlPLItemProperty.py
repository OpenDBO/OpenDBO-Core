# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLItemProperty.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLItemProperty.cpp` (166 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLItemProperty import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLItem import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)
from NtlPLItemXMLScript import *  # noqa: F403 (it is fine)
from NtlPLApi import *  # noqa: F403 (it is fine)

unsigned int CNtlPLItemProperty.m_strVer
/* property file version **/
str CNtlPLItemProperty.m_strItemDataPath
/* Item mesh file의 path name **/

def __init__(self):
    SetClassID("CNtlPLItemProperty")
    m_TypeResType = ITEM_RES_EQUIP_BODY
    m_TypeEquipSlotType = ITEM_EQUIP_NONE
    ZeroMemory(m_v3dAttachOffset, len(RwV3d))

    m_vLinkEffect.reserve(10)

    m_bTraceEnableDefault = False

def __del__(self):
    m_TypeAnimTable.Destroy()

    # Link Effect의 해제는 여기서 한다.
    for i in range(0, m_vLinkEffect.size()):
        NTL_DELETE(m_vLinkEffect[i])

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
    strcpy_s(chScriptFileName, 256, m_strItemDataPath.c_str())
    strcat_s(chScriptFileName, 256, chBuffer)

    if not LoadScript(chScriptFileName):
        NTL_RETURN(False)

    NTL_RETURN(True)



#
# xml file로 object property data를 save하는 함수
#
# \param pDoc는 xml wrapping class pointer.
# \param pNod는 유효한 xml node.
#
def Save(self, pDoc, pNode) -> "RwBool":
    return True

def LoadScript(self, strFileName) -> "RwBool":
    m_TypeAnimTable.Destroy()

    xmlScript: "CNtlPLItemXMLScript" = None
    bReturn = xmlScript.LoadItemScript(strFileName.c_str(), self)
    xmlScript.Destroy()

    return bReturn
def SaveScript(self, strFileName) -> "RwBool":
    xmlScript: "CNtlPLItemXMLScript" = None
    bReturn = xmlScript.SaveItemScript(strFileName.c_str(), self)
    xmlScript.Destroy()

    return bReturn


def SaveSerialize(self, sOut) -> None:
    sOut<<m_strName

    # Flag
    sOut<<m_uiFlag

    # Link Effect List
    sOut<<m_vLinkEffect.size()
    for i in range(0, m_vLinkEffect.size()):
        if m_vLinkEffect[i]:
            sOut.In(m_vLinkEffect[i], len(SEventLinkEffect))

    # Trace Event
    sOut.In(m_eventTrace, len(SEventTrace))

    sOut<<m_TypeMeshPath
    sOut<<m_TypeMeshFileName
    sOut<<m_TypeResType
    sOut<<m_TypeEquipSlotType
    m_TypeAnimTable.SaveSerialize(sOut)  # Anim Table
    sOut<<m_v3dAttachOffset.x
    sOut<<m_v3dAttachOffset.y
    sOut<<m_v3dAttachOffset.z
    sOut<<m_bTraceEnableDefault

    # Upgrade Effect
    sOut.In(m_UpgradeEffectProp, len(SUpgradeEffectProperty))

def LoadSerialize(self, sIn) -> None:
    sIn>>m_strName

    # Flag
    sIn>>m_uiFlag

    # Link Effect List
    uiLinkEffectSize = 0
    sIn>>uiLinkEffectSize
    for i in range(0, uiLinkEffectSize):
        pEventLinkEffect = NTL_NEW SEventLinkEffect()
        sIn.Out(pEventLinkEffect, len(SEventLinkEffect))
        m_vLinkEffect.push_back(pEventLinkEffect)

    # Trace Event
    sIn.Out(m_eventTrace, len(SEventTrace))

    sIn>>m_TypeMeshPath
    sIn>>m_TypeMeshFileName
    sIn>>E2I(m_TypeResType)
    sIn>>E2I(m_TypeEquipSlotType)
    m_TypeAnimTable.LoadSerialize(sIn)
    sIn>>m_v3dAttachOffset.x
    sIn>>m_v3dAttachOffset.y
    sIn>>m_v3dAttachOffset.z
    sIn>>m_bTraceEnableDefault

    # Upgrade Effect
    sIn.Out(m_UpgradeEffectProp, len(SUpgradeEffectProperty))

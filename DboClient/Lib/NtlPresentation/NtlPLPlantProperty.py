# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLPlantProperty.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLPlantProperty.cpp` (128 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLPlantProperty import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_fClipDistance(100.0f)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Load(self, pDoc, pNode) -> "RwBool":
    NTL_FUNCTION("CNtlPLPlantProperty::Load")

    NTL_PRE(pDoc)
    NTL_PRE(pNode)

    chBuffer = [0,]
    pList = None
    pChildNode = None

    pNode.get_childNodes(pList)
    if not pList:
        NTL_RETURN(False)

    sPlantProp: "sPLANT_PROP" = None
    iIdx: "RwInt32" = None

    if not pDoc.GetTextWithAttributeName(pNode, "index", chBuffer, NTL_MAX_DIR_PATH):
        NTL_RETURN(False)

    iIdx = .atoi(chBuffer)

    if not pDoc.GetTextWithAttributeName(pNode, "name", chBuffer, NTL_MAX_DIR_PATH):
        NTL_RETURN(False)

    sPlantProp.strName = chBuffer

    if not pDoc.GetTextWithAttributeName(pNode, "nummin", chBuffer, NTL_MAX_DIR_PATH):
        NTL_RETURN(False)

    sPlantProp.iNumMin = .atoi(chBuffer)

    if not pDoc.GetTextWithAttributeName(pNode, "nummax", chBuffer, NTL_MAX_DIR_PATH):
        NTL_RETURN(False)

    sPlantProp.iNumMax = .atoi(chBuffer)

    if not pDoc.GetTextWithAttributeName(pNode, "scalemin", chBuffer, NTL_MAX_DIR_PATH):
        NTL_RETURN(False)

    sPlantProp.fScaleMin = RwReal(.atof(chBuffer))

    if not pDoc.GetTextWithAttributeName(pNode, "scalemax", chBuffer, NTL_MAX_DIR_PATH):
        NTL_RETURN(False)

    sPlantProp.fScaleMax = RwReal(.atof(chBuffer))

    if not pDoc.GetTextWithAttributeName(pNode, "rotationterrain", chBuffer, NTL_MAX_DIR_PATH):
        NTL_RETURN(False)

    sPlantProp.bIsRotationTerrain = RwBool(.atoi(chBuffer))

    lNum: "long" = None
    pList.get_length(lNum)
    for i in range(0, lNum):
        pList.get_item(i, pChildNode)

        bstr = None
        if FAILED(pChildNode.get_nodeName(bstr)) or wcscmp(bstr, L"set_res_element"):
            SysFreeString(bstr)
            pChildNode.Release()
            pChildNode = None
            continue
        SysFreeString(bstr)

        if not pDoc.GetTextWithAttributeName(pChildNode, "name", chBuffer, NTL_MAX_DIR_PATH):
            NTL_RETURN(False)

        sPlantProp.vecstrResourceName.push_back(chBuffer)

        if pChildNode:
            pChildNode.Release()
            pChildNode = None

    if pList:
        pList.Release()
        pList = None

    m_mapProperty[iIdx] = sPlantProp

    NTL_RETURN(True)

def Save(self, pDoc, pNode) -> "RwBool":
    return True

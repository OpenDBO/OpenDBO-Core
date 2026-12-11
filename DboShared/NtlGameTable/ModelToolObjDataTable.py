# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/ModelToolObjDataTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/ModelToolObjDataTable.cpp` (324 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ModelToolObjDataTable import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)

##define	XML_PROP_LIST_ELEMENT								"/OBJECT_PROPERTY/OBJECT_ELEMENT/ELEMENT"
##define XML_PROP_LIST_ELEMENT_NAME_ATTRIBUTE				"NAME"

##define XML_PROP_NAME_ATTRIBUTE								"/OBJECT_SCRIPT/HEADER/NAME"
##define XML_PROP_ANIM_DATA_ELEMENT							"/OBJECT_SCRIPT/ANIM_TABLE/ANIM_DATA"

##define XML_PROP_ANIM_DATA_ELEMENT_KEYID_ATTRIBUTE			"KEYID"
##define XML_PROP_ANIM_DATA_ELEMENT_PLAYTIME_ATTRIBUTE		"PLAYTIME"

def Add(self, nAnimKeyID, fDurationTime) -> "bool":
    nRemapAnimKeyID = GetRemapAnimKeyID(nAnimKeyID)

    _ASSERT(nRemapAnimKeyID >= 0 and nRemapAnimKeyID < NTL_MAX_SIZE_OBJ_ANIM)
    if not (nRemapAnimKeyID >= 0 and nRemapAnimKeyID < NTL_MAX_SIZE_OBJ_ANIM):
        return False

    m_aObjTbldat[nRemapAnimKeyID].fDurationTime = fDurationTime
    m_aObjTbldat[nRemapAnimKeyID].bDataLoaded = True

    return True

def GetAnim(self, nAnimKeyID) -> "sOBJ_DATA_INFO":
    nRemapAnimKeyID = GetRemapAnimKeyID(nAnimKeyID)

    _ASSERT(nRemapAnimKeyID >= 0 and nRemapAnimKeyID < NTL_MAX_SIZE_OBJ_ANIM)
    if not (nRemapAnimKeyID >= 0 and nRemapAnimKeyID < NTL_MAX_SIZE_OBJ_ANIM):
        return None

    return &m_aObjTbldat[nRemapAnimKeyID]

def GetAnimDurationTime(self, nAnimKeyID) -> "float":
    pTblidata = GetAnim(nAnimKeyID)
    if None == pTblidata:
        return 0.0
    return pTblidata.fDurationTime


def GetRemapAnimKeyID(self, nAnimKeyID) -> "int":
    return (nAnimKeyID - OBJECT_ANIMATION_START)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    Destroy()

def Create(self, lpszPath) -> "bool":
    str strPath( lpszPath )
    strFileName: "str" = None

    if LoadPropertyList(lpszPath, "ObjectPropertyList.XML") == False:
        return False

    return True

def Destroy(self) -> None:
    stTableIT = m_mapTableList.begin()
    endTableIT = m_mapTableList.end()
    while True:  # was: for(;stTableIT != endTableIT;)  TODO(snake): figure out what this loop does
        pModelToolObjData = stTableIT.second
        if pModelToolObjData != None:
            del pModelToolObjData
            pModelToolObjData = None
        stTableIT += 1
    m_mapTableList.clear()

def Add(self, strModelName, pModelToolObjData) -> "bool":
    if m_mapTableList.find( strModelName ) != m_mapTableList.end():
        _ASSERT(0)
        return False

    m_mapTableList[strModelName] = pModelToolObjData
    return True

def FindData(self, strModelName) -> "sMODELTOOL_OBJ_TBLDAT":
    if m_mapTableList.find( strModelName ) == m_mapTableList.end():
        return None

    return m_mapTableList[strModelName]

def LoadPropertyList(self, lpszPath, lpszFileName) -> "bool":
    doc: "CNtlXMLDoc" = None
    str strPath( lpszPath )
    strFileName: "str" = None

    if doc.Create() == False:
        _ASSERT(0)
        return False

    strFileName = strPath
    strFileName += "/"
    strFileName += lpszFileName

    if doc.Load( char(strFileName.c_str()) ) == False:
        _ASSERT(0)
        return False

    pList = doc.SelectNodeList("/OBJECT_PROPERTY/OBJECT_ELEMENT/ELEMENT")
    pNode = None
    szBuffer = [None] * 1024  # was char[1024]

    lNum: "long" = None
    pList.get_length(lNum)
    for i in range(0, lNum):
        pList.get_item(i,pNode)

        if not doc.GetTextWithAttributeName(pNode, "NAME", szBuffer, len(szBuffer)):
            _ASSERT(0)
            return False
        strFileName = strPath + "/" + szBuffer

        if LoadProperty( strFileName.c_str() ) == False:
            _ASSERT(0)
            return False

        if pNode:
            pNode.Release()
            pNode = None

    if pList:
        pList.Release()
        pList = None

    return True

def LoadProperty(self, lpszFullPathFileName) -> "bool":
    doc: "CNtlXMLDoc" = None
    if doc.Create() == False:
        _ASSERT(0)
        return False

    if doc.Load( char(lpszFullPathFileName) ) == False:
        _ASSERT(0)
        return False

    szBuffer = [None] * 1024  # was char[1024]
    if not doc.GetDataWithXPath(char("/OBJECT_SCRIPT/HEADER/NAME"), szBuffer, len(szBuffer)):
        _ASSERT(0)
        return False

    pModelToolObjData = sMODELTOOL_OBJ_TBLDAT

    Add(szBuffer, pModelToolObjData)

    pAnimDataList = doc.SelectNodeList("/OBJECT_SCRIPT/ANIM_TABLE/ANIM_DATA")
    pAnimDataNode = None

    lAnimDataNodeNum = 0
    nAnimKeyID = 0
    fDurationTime = 0.

    pAnimDataList.get_length(lAnimDataNodeNum)
    for m in range(0, lAnimDataNodeNum):
        pAnimDataList.get_item(m,pAnimDataNode)

        if not doc.GetTextWithAttributeName(pAnimDataNode, "KEYID", szBuffer, len(szBuffer)):
            _ASSERT(0)
            return False
        nAnimKeyID = atoi(szBuffer)

        if not doc.GetTextWithAttributeName(pAnimDataNode, "PLAYTIME", szBuffer, len(szBuffer)):
            _ASSERT(0)
            return False

        fDurationTime = atof(szBuffer)

        pModelToolObjData.Add(nAnimKeyID, fDurationTime)

        nAnimKeyID = 0
        fDurationTime = 0

        if pAnimDataNode:
            pAnimDataNode.Release()
            pAnimDataNode = None

    if pAnimDataList:
        pAnimDataList.Release()
        pAnimDataList = None

    pTokenStart = None
    pTokenEnd = None
    szToken = [None] * 64  # was char[64]

    if doc.GetTextWithAttributeName(doc.SelectSingleNode("/OBJECT_SCRIPT/BODY/BBOX"), "MIN", szBuffer, len(szBuffer)):
        pTokenStart = szBuffer
        pTokenEnd = strstr( szBuffer, ";")
        strncpy_s(szToken, len(szToken), pTokenStart, pTokenEnd - pTokenStart)
        pModelToolObjData.m_vMin.x = atof(szToken)

        pTokenStart = pTokenEnd + 1
        pTokenEnd = strstr( pTokenStart, ";")
        strncpy_s(szToken, len(szToken), pTokenStart, pTokenEnd - pTokenStart)
        pModelToolObjData.m_vMin.y = atof(szToken)

        pTokenStart = pTokenEnd + 1
        strncpy_s(szToken, len(szToken), pTokenStart, strlen(szBuffer))
        pModelToolObjData.m_vMin.z = atof(szToken)


        if not doc.GetTextWithAttributeName(doc.SelectSingleNode("/OBJECT_SCRIPT/BODY/BBOX"), "MAX", szBuffer, len(szBuffer)):
            _ASSERT(0)
            return False

        pTokenStart = szBuffer
        pTokenEnd = strstr( szBuffer, ";")
        strncpy_s(szToken, len(szToken), pTokenStart, pTokenEnd - pTokenStart)
        pModelToolObjData.m_vMax.x = atof(szToken)

        pTokenStart = pTokenEnd + 1
        pTokenEnd = strstr( pTokenStart, ";")
        strncpy_s(szToken, len(szToken), pTokenStart, pTokenEnd - pTokenStart)
        pModelToolObjData.m_vMax.y = atof(szToken)

        pTokenStart = pTokenEnd + 1
        strncpy_s(szToken, len(szToken), pTokenStart, strlen(szBuffer))
        pModelToolObjData.m_vMax.z = atof(szToken)

        pModelToolObjData.m_fScale = 1.0
    else:
        if not doc.GetDataWithXPath("/OBJECT_SCRIPT/BODY/BBOX", szBuffer, len(szBuffer)):
            _ASSERT(0)
            return False

        vTemp: "CNtlVector" = None
        pTokenStart = szBuffer
        pTokenEnd = strstr( szBuffer, ";")
        strncpy_s(szToken, len(szToken), pTokenStart, pTokenEnd - pTokenStart)
        vTemp.x = atof(szToken)

        pTokenStart = pTokenEnd + 1
        pTokenEnd = strstr( pTokenStart, ";")
        strncpy_s(szToken, len(szToken), pTokenStart, pTokenEnd - pTokenStart)
        vTemp.y = atof(szToken)

        pTokenStart = pTokenEnd + 1
        strncpy_s(szToken, len(szToken), pTokenStart, strlen(szBuffer))
        vTemp.z = atof(szToken)

        pModelToolObjData.m_vMin.x = -(vTemp.x / 2.0)
        pModelToolObjData.m_vMin.y = 0.0
        pModelToolObjData.m_vMin.z = -(vTemp.z / 2.0)

        pModelToolObjData.m_vMax.x = vTemp.x / 2.0
        pModelToolObjData.m_vMax.y = vTemp.y
        pModelToolObjData.m_vMax.z = vTemp.z / 2.0

        pModelToolObjData.m_fScale = 1.0

    return True

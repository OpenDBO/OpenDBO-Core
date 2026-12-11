# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSCont.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSCont.cpp` (293 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from NtlTSCont import *  # noqa: F403 (it is fine)
from NtlTSCoreStatic import *  # noqa: F403 (it is fine)
from NtlTSEntity import *  # noqa: F403 (it is fine)
from NtlTSEvent import *  # noqa: F403 (it is fine)
from NtlTSCond import *  # noqa: F403 (it is fine)
from NtlTSAction import *  # noqa: F403 (it is fine)
from NtlTSRecv import *  # noqa: F403 (it is fine)


#
# Container entity


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_tcID( NTL_TS_TC_ID_INVALID )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SetID(self, tcID) -> "NTL_TS_TC_ID":
    hOld = tcID
    m_tcID = tcID
    return hOld

def FindChildEntity(self, taId) -> "CNtlTSEntity":
    if NTL_TS_TA_ID_INVALID == taId:
        return 0

    nSize = m_defChildEntityList.size()
    for i in range(0, nSize):
        if m_defChildEntityList[i].IsDerivedClass( "CNtlTSAction" ):
            if (m_defChildEntityList[i]).GetActionId() == taId:
                return m_defChildEntityList[i]

    return 0

def GetEventEntity(self) -> "CNtlTSEntity":
    uiEntityType: "int" = None
    nSize = m_defChildEntityList.size()
    for i in range(0, nSize):
        uiEntityType = m_defChildEntityList[i].GetEntityType()
        if NTL_TSENTITY_TYPE_EVENT_BEGIN < uiEntityType and uiEntityType < NTL_TSENTITY_TYPE_EVENT_END:
            return m_defChildEntityList[i]

    return None

def AttachChildEntity(self, pEntity) -> "bool":
    if 0 == pEntity:
        print( "Can not find the entity. ParamInfo[%s]. [%s]", pEntity ? pEntity.GetClassName() : "NULL", TS_CODE_TRACE() )
        return False

    m_defChildEntityList.push_back( pEntity )

    return True

def DetachChildEntity(self, pEntity) -> None:
    it: "vecdef_EntityList.iterator" = None

    it = std.find( m_defChildEntityList.begin(), m_defChildEntityList.end(), pEntity )

    if it != m_defChildEntityList.end():
        m_defChildEntityList.erase( it )
    else:
        print( "Can not find the entity. ParamInfo[%s]. [%s]", pEntity ? pEntity.GetClassName() : "NULL", TS_CODE_TRACE() )

def BeginPrevLink(self) -> "NTL_TS_TC_ID":
    m_itLink = m_defPrevLink.begin()
    if m_itLink == m_defPrevLink.end():
        return 0
    return *m_itLink

def NextPrevLink(self) -> "NTL_TS_TC_ID":
    m_itLink += 1
    if m_itLink == m_defPrevLink.end():
        return 0
    return *m_itLink

def AttachPrevLink(self, tcId) -> "bool":
    if NTL_TS_TC_ID_INVALID == tcId:
        print( "Can not attach the invalid container. ParamInfo[%d]. [%s]", tcId, TS_CODE_TRACE() )
        return False

    m_defPrevLink.push_back( tcId )

    return True

def DetachPrevLink(self, tcId) -> None:
    if NTL_TS_TC_ID_INVALID == tcId:
        print( "Can not detach the invalid container. ParamInfo[%d]. [%s]", tcId, TS_CODE_TRACE() )
        return

    it = std.find( m_defPrevLink.begin(), m_defPrevLink.end(), tcId )
    if it != m_defPrevLink.end():
        m_defPrevLink.erase( it )
    else:
        print( "Can not find the container. ParamInfo[%d]. [%s]", tcId, TS_CODE_TRACE() )

def SearchAll(self, pTSRecv, pParam) -> "NTL_TSRESULT":
    rsResult = 0

    rsResult |= pTSRecv.Search( self, pParam )

    pEntity: "CNtlTSEntity" = None
    it = m_defChildEntityList.begin()
    while True:  # was: for(; it != m_defChildEntityList.end(); ++it)  TODO(snake): figure out what this loop does
        pEntity = *it
        rsResult |= pEntity.SearchSelf( pTSRecv, pParam )

    return rsResult

def RunAll(self, pTSRecv, pParam) -> "NTL_TSRESULT":
    rsResult = 0
    pEntity: "CNtlTSEntity" = None

    it = m_defChildEntityList.begin()
    while True:  # was: for(; it != m_defChildEntityList.end(); ++it)  TODO(snake): figure out what this loop does
        pEntity = *it
        rsResult |= pEntity.RunSelf( pTSRecv, pParam )

    return rsResult

def BeginChildForScript(self) -> "CNtlTSScrObject":
    if m_defChildEntityList.empty():
        return 0
    m_itChildEntityList = m_defChildEntityList.begin()
    return *m_itChildEntityList

def NextChildForScript(self) -> "CNtlTSScrObject":
    m_itChildEntityList += 1
    if m_itChildEntityList == m_defChildEntityList.end():
        return 0
    return *m_itChildEntityList

def AttachChildForScript(self, pChild) -> None:
    if 0 == pChild:
        print( "Can not attach the script object. ParamInfo[%s]. [%s]", "NULL", TS_CODE_TRACE() )
        return

    if pChild.IsDerivedClass( "CNtlTSEntity" ):
        m_defChildEntityList.push_back( pChild )
    else:
        print( "Can not do type cast from CNtlTSScrObject to CNtlTSEntity. ParamInfo[%s]. [%s]", pChild ? pChild.GetClassName() : "NULL", TS_CODE_TRACE() )

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSEntity.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "cid" ):
        m_tcID = clProperty.GetValueAsInt( "cid" )

    if clProperty.IsExist( "prelnk" ):
        strPreLnk = clProperty.GetValue( "prelnk" )
        ParsingLinkInfo( strPreLnk )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSEntity.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetID() )
    clProperty.m_defProperty["cid"] = g_NtlTSString

    if not m_defPrevLink.empty():
        strPreLnk: "str" = None
        it = m_defPrevLink.begin()
        while True:  # was: for(; it != m_defPrevLink.end(); ++it)  TODO(snake): figure out what this loop does
            sprintf_s( g_NtlTSString, "%d", *it )
            strPreLnk += g_NtlTSString
            strPreLnk += "
            "

        clProperty.m_defProperty["prelnk"] = strPreLnk

def MakeAllObjectList(self, defObjList) -> None:
    defObjList.push_back( self )

    itEntity = m_defChildEntityList.begin()
    while True:  # was: for(; itEntity != m_defChildEntityList.end(); ++itEntity)  TODO(snake): figure out what this loop does
        (*itEntity).MakeAllObjectList( defObjList )

def ParsingLinkInfo(self, strContents) -> "bool":
    strNum: "str" = None

    cit = strContents.begin()
    while True:  # was: for(; cit != strContents.end(); ++cit)  TODO(snake): figure out what this loop does
        if ';' == *cit:
            m_defPrevLink.push_back( atoi( strNum.c_str() ) )
            strNum.clear()
        elif ' ' == *cit:
            continue
        elif '0' > *cit or '9' < *cit:
            m_defPrevLink.clear()

            print( "The link info must have to be NUMERIC" )

            return False
        else:
            strNum += *cit

    if not strNum.empty():
        m_defPrevLink.push_back( atoi( strNum.c_str() ) )

    return True

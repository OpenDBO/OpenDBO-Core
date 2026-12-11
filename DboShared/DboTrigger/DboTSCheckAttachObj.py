# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCheckAttachObj.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSCheckAttachObj.cpp` (124 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSCheckAttachObj import *  # noqa: F403 (it is fine)


#
# Check attach object


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_uiWorldIdx( 0xffffffff )

def SetWorldIdx(self, uiWorldIdx) -> None:
    m_uiWorldIdx = uiWorldIdx

def HasObjectIdx(self, uiObjIdx) -> "bool":
    it = m_defObjIdxList.find( uiObjIdx )
    if it == m_defObjIdxList.end():
        return False
    return True

def BeginObjectIdx(self) -> "int":
    m_defObjIdxListIT = m_defObjIdxList.begin()
    if m_defObjIdxListIT == m_defObjIdxList.end():
        return 0xffffffff
    return m_defObjIdxListIT.second

def NextObjectIdx(self) -> "int":
    if m_defObjIdxListIT == m_defObjIdxList.end():
        return 0xffffffff
    m_defObjIdxListIT += 1
    if m_defObjIdxListIT == m_defObjIdxList.end():
        return 0xffffffff
    return m_defObjIdxListIT.second

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSCond.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "widx" ):
        SetWorldIdx( clProperty.GetValueAsInt( "widx" ) )

    if clProperty.IsExist( "objidx" ):
        UnPackingObjectIdxList( clProperty.GetValue( "objidx" ), m_defObjIdxList )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSCond.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetWorldIdx() )
    clProperty.m_defProperty["widx"] = g_NtlTSString

    strObjList: "str" = None
    PackingObjectIdxList( strObjList, m_defObjIdxList )
    if not strObjList.empty():
        clProperty.m_defProperty["objidx"] = strObjList

def PackingObjectIdxList(self, strObjList, defObjList) -> None:
    strObjList.clear()

    cit = defObjList.begin()
    while True:  # was: for(; cit != defObjList.end(); ++cit)  TODO(snake): figure out what this loop does
        sprintf_s( g_NtlTSString, "%d;", cit.first )
        strObjList += g_NtlTSString

def UnPackingObjectIdxList(self, strObjList, defObjList) -> None:
    defObjList.clear()

    strObjIdx: "str" = None
    strObjIdx.reserve( 10 )

    cit = strObjList.begin()
    while True:  # was: for(; cit != strObjList.end(); ++cit)  TODO(snake): figure out what this loop does
        if ';' == *cit:
            uiObjIdx = atoi( strObjIdx.c_str() )
            strObjIdx.clear()

            defObjList[uiObjIdx] = uiObjIdx
        elif '0' > *cit or '9' < *cit:
            defObjList.clear()
            CNtlTSLog.Log( "Only must have numbers. Info[%s]. [%s]", strObjList.c_str(), TS_CODE_TRACE() )
            return
        else:
            strObjIdx += *cit

    if not strObjIdx.empty():
        uiObjIdx = atoi( strObjIdx.c_str() )
        strObjIdx.clear()

        defObjList[uiObjIdx] = uiObjIdx

# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCheckClrQst.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSCheckClrQst.cpp` (269 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSCheckClrQst import *  # noqa: F403 (it is fine)


#
# Check cleared quest condition


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        pass  # TODO(snake): port the rest of this


def SetAndIdList(self, strIDList) -> "bool":
    strNum: "str" = None
    strNum.reserve( 10 )

    cit = strIDList.begin()
    while True:  # was: for(; cit != strIDList.end(); ++cit)  TODO(snake): figure out what this loop does
        if ';' == *cit:
            m_vecAndIdList.push_back( atoi( strNum.c_str() ) )
            strNum.clear()
        elif '0' > *cit or '9' < *cit:
            m_vecAndIdList.clear()
            CNtlTSLog.Log( "Only must have numbers. Info[%s]. [%s]", strIDList.c_str(), TS_CODE_TRACE() )
            return False
        else:
            strNum += *cit

    if not strNum.empty():
        m_vecAndIdList.push_back( atoi( strNum.c_str() ) )

    return True

def ClearAndIdList(self) -> None:
    m_vecAndIdList.clear()

def SetOrIdList(self, strIDList) -> "bool":
    strNum: "str" = None
    strNum.reserve( 10 )

    cit = strIDList.begin()
    while True:  # was: for(; cit != strIDList.end(); ++cit)  TODO(snake): figure out what this loop does
        if ';' == *cit:
            m_vecOrIdList.push_back( atoi( strNum.c_str() ) )
            strNum.clear()
        elif '0' > *cit or '9' < *cit:
            m_vecOrIdList.clear()
            CNtlTSLog.Log( "Only must have numbers. Info[%s]. [%s]", strIDList.c_str(), TS_CODE_TRACE() )
            return False
        else:
            strNum += *cit

    if not strNum.empty():
        m_vecOrIdList.push_back( atoi( strNum.c_str() ) )

    return True

def ClearOrIdList(self) -> None:
    m_vecOrIdList.clear()



def BeginNextQidLink(self) -> "NTL_TS_T_ID":
    m_itNextQidLink = m_defNextQidLink.begin()
    if m_itNextQidLink == m_defNextQidLink.end():
        return 0
    return *m_itNextQidLink

def NextNextQidLink(self) -> "NTL_TS_T_ID":
    m_itNextQidLink += 1
    if m_itNextQidLink == m_defNextQidLink.end():
        return 0
    return *m_itNextQidLink

def AttachNextQidLink(self, tId) -> "bool":
    if NTL_TS_T_ID_INVALID == tId:
        print( "Can not attach the invalid quest id. ParamInfo[%d]. [%s]", tId, TS_CODE_TRACE() )
        return False

    m_defNextQidLink.push_back( tId )

    return True

def DetachNextQidLink(self, tId) -> None:
    if NTL_TS_T_ID_INVALID == tId:
        print( "Can not detach the invalid quest id. ParamInfo[%d]. [%s]", tId, TS_CODE_TRACE() )
        return

    it = std.find( m_defNextQidLink.begin(), m_defNextQidLink.end(), tId )
    if it != m_defNextQidLink.end():
        m_defNextQidLink.erase( it )
    else:
        print( "Can not find the quest id. ParamInfo[%d]. [%s]", tId, TS_CODE_TRACE() )

def ParsingNextQidLink(self, strContents) -> "bool":
    strNum: "str" = None

    cit = strContents.begin()
    while True:  # was: for(; cit != strContents.end(); ++cit)  TODO(snake): figure out what this loop does
        if ';' == *cit:
            m_defNextQidLink.push_back( atoi( strNum.c_str() ) )
            strNum.clear()
        elif ' ' == *cit:
            continue
        elif '0' > *cit or '9' < *cit:
            m_defNextQidLink.clear()

            print( "The link info must have to be NUMERIC" )

            return False
        else:
            strNum += *cit

    if not strNum.empty():
        m_defNextQidLink.push_back( atoi( strNum.c_str() ) )

    return True

def SetFlink(self, tFlink) -> None:
    m_tFlink = tFlink
def SetNOT(self, tNOT) -> None:
    m_tNOT = tNOT

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSCond.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "and" ):
        SetAndIdList( clProperty.GetValue( "and" ) )

    if clProperty.IsExist( "or" ):
        SetOrIdList( clProperty.GetValue( "or" ) )

    if clProperty.IsExist( "flink" ):
        SetFlink( clProperty.GetValueAsInt( "flink" ) )
    if clProperty.IsExist( "not" ):
        SetNOT( clProperty.GetValueAsInt( "not" ) )
    if clProperty.IsExist( "flinknextqid" ):
        strNextQLnk = clProperty.GetValue( "flinknextqid" )
        ParsingNextQidLink( strNextQLnk )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSCond.TakeScriptDataForScript( clProperty )

    strIdList: "str" = None
    it: "list.iterator" = None

    it = m_vecAndIdList.begin()
    while True:  # was: for(; it != m_vecAndIdList.end(); ++it)  TODO(snake): figure out what this loop does
        sprintf_s( g_NtlTSString, "%d", *it )
        strIdList += g_NtlTSString
        strIdList += "
        "
    if not strIdList.empty():
        clProperty.m_defProperty["and"] = strIdList

    strIdList.clear()
    it = m_vecOrIdList.begin()
    while True:  # was: for(; it != m_vecOrIdList.end(); ++it)  TODO(snake): figure out what this loop does
        sprintf_s( g_NtlTSString, "%d", *it )
        strIdList += g_NtlTSString
        strIdList += "
        "
    if not strIdList.empty():
        clProperty.m_defProperty["or"] = strIdList

    sprintf_s( g_NtlTSString, "%d", GetFlink() )
    clProperty.m_defProperty["flink"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetNOT() )
    clProperty.m_defProperty["not"] = g_NtlTSString

    if not m_defNextQidLink.empty():
        strPreLnk: "str" = None
        it2 = m_defNextQidLink.begin()
        while True:  # was: for(; it2 != m_defNextQidLink.end(); ++it2)  TODO(snake): figure out what this loop does
            sprintf_s( g_NtlTSString, "%d", *it2 )
            strPreLnk += g_NtlTSString
            strPreLnk += "
            "

        clProperty.m_defProperty["flinknextqid"] = strPreLnk

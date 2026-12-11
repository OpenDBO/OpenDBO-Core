# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSTrigger.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSTrigger.cpp` (223 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from NtlTSTrigger import *  # noqa: F403 (it is fine)
from NtlTSCoreStatic import *  # noqa: F403 (it is fine)
from NtlTSGroup import *  # noqa: F403 (it is fine)
from NtlTSRecv import *  # noqa: F403 (it is fine)


#
# Trigger entity


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_tID( NTL_TS_T_ID_INVALID ),
        m_bCanRepeat( False ),
m_bCanShare( True ),
m_bOutStateMsg( True )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SetID(self, tID) -> "NTL_TS_T_ID":
    tOld = m_tID
    m_tID = tID
    return tOld

def SetRepeatQuest(self, bCanRepeat) -> None:
    m_bCanRepeat = bCanRepeat

def SetShareQuest(self, bCanShare) -> None:
    m_bCanShare = bCanShare

def SetOutStateMsg(self, bOutStateMsg) -> None:
    m_bOutStateMsg = bOutStateMsg

def GetGroup(self, tgId) -> "CNtlTSGroup":
    it = m_GroupList.find( tgId )
    if it == m_GroupList.end():
        return 0
    return it.second

def AttachGroup(self, pGroup) -> None:
    if 0 == pGroup:
        print( "Can not set the group. ParamInfo[%s]. [%s]", "NULL", TS_CODE_TRACE() )
        return

    if GetGroup( pGroup.GetID() ):
        print( "Is exists already. ParamInfo[%d]. [%s]", pGroup.GetID(), TS_CODE_TRACE() )
        return

    m_GroupList[pGroup.GetID()] = pGroup

def SetTitle(self, uiTitle) -> None:
    m_uiTitle = uiTitle

def SetQC(self, intQC) -> None:
    m_uiQuestCategory = intQC

def SearchAll(self, pTSRecv, pParam) -> "NTL_TSRESULT":
    tsResult = 0

    tsResult |= pTSRecv.Search( self, pParam )

    it = m_GroupList.begin()
    while True:  # was: for(; it != m_GroupList.end(); ++it)  TODO(snake): figure out what this loop does
        tsResult |= it.second.SearchAll( pTSRecv, pParam )

    return tsResult

def SearchTarget(self, tgID, tcID, pTSRecv, pParam) -> "NTL_TSRESULT":
    tsResult = 0

    tsResult |= pTSRecv.Search( self, pParam )

    pGroup = GetGroup( tgID )
    if 0 == pGroup:
        return NTL_TSRESULT_TYPE_ERROR

    tsResult |= pGroup.SearchTarget( tcID, pTSRecv, pParam )

    return tsResult

def RunTarget(self, tgID, tcID, pTSRecv, pParam) -> "NTL_TSRESULT":
    tsResult = 0

    pGroup = GetGroup( tgID )
    if 0 == pGroup:
        return NTL_TSRESULT_TYPE_ERROR

    tsResult |= pGroup.RunTarget( tcID, pTSRecv, pParam )

    return tsResult

def BeginChildForScript(self) -> "CNtlTSScrObject":
    m_itGroupList = m_GroupList.begin()
    if m_itGroupList == m_GroupList.end():
        return 0

    return m_itGroupList.second

def NextChildForScript(self) -> "CNtlTSScrObject":
    m_itGroupList += 1
    if m_itGroupList == m_GroupList.end():
        return 0

    return m_itGroupList.second

def AttachChildForScript(self, pChild) -> None:
    if 0 == pChild:
        print( "Can not attach the script object. ParamInfo[%s]. [%s]", "NULL", TS_CODE_TRACE() )
        return

    if pChild.IsDerivedClass( "CNtlTSGroup" ):
        AttachGroup( pChild )
    else:
        print( "Can not do type cast from CNtlTSScrObject to CNtlTSGroup. ParamInfo[%s]. [%s]", pChild.GetClassName(), TS_CODE_TRACE() )

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSEntity.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "tid" ):
        SetID( clProperty.GetValueAsInt( "tid" ) )
    if clProperty.IsExist( "rq" ):
        SetRepeatQuest( clProperty.GetValueAsInt( "rq" ) ? True : False )
    if clProperty.IsExist( "sq" ):
        SetShareQuest( clProperty.GetValueAsInt( "sq" ) ? True : False )
    if clProperty.IsExist( "sm" ):
        SetOutStateMsg( clProperty.GetValueAsInt( "sm" ) ? True : False )
    if clProperty.IsExist( "title" ):
        SetTitle( clProperty.GetValueAsInt( "title" ) )
    if clProperty.IsExist( "qc" ):
        SetQC( clProperty.GetValueAsInt( "qc" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSEntity.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetID() )
    clProperty.m_defProperty["tid"] = str( g_NtlTSString )

    sprintf_s( g_NtlTSString, "%d", IsRepeatQuest() ? 1 : 0 )
    clProperty.m_defProperty["rq"] = str( g_NtlTSString )

    sprintf_s( g_NtlTSString, "%d", IsShareQuest() ? 1 : 0 )
    clProperty.m_defProperty["sq"] = str( g_NtlTSString )

    sprintf_s( g_NtlTSString, "%d", IsOutStateMsg() ? 1 : 0 )
    clProperty.m_defProperty["sm"] = str( g_NtlTSString )

    sprintf_s( g_NtlTSString, "%d", GetTitle() )
    clProperty.m_defProperty["title"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetQC() )
    clProperty.m_defProperty["qc"] = g_NtlTSString

def MakeAllObjectList(self, defObjList) -> None:
    defObjList.push_back( self )

    it = m_GroupList.begin()
    while True:  # was: for(; it != m_GroupList.end(); ++it)  TODO(snake): figure out what this loop does
        it.second.MakeAllObjectList( defObjList )

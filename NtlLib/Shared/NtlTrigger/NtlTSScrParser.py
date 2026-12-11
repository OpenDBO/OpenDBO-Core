# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSScrParser.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSScrParser.cpp` (340 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from NtlTSScrParser import *  # noqa: F403 (it is fine)
from NtlTSScrTokenizer import *  # noqa: F403 (it is fine)
from NtlTSScrFactoryType import *  # noqa: F403 (it is fine)
from NtlTSScrFactory import *  # noqa: F403 (it is fine)
from NtlTSScrObject import *  # noqa: F403 (it is fine)
from NtlTSLog import *  # noqa: F403 (it is fine)
from NtlTSCoreStatic import *  # noqa: F403 (it is fine)


#
# Script parser


def Parsing(self, strScriptName, vecCreatedRootObjList) -> "bool":
    CNtlTSScrTokenizer clLexer( strScriptName, 0, 0 )

    if not Parsing( clLexer ):
        print( "Parsing error. Info[%s]. [%s]\n", strScriptName.c_str(), TS_CODE_TRACE() )
        return False

    if not Building( vecCreatedRootObjList ):
        print( "Building error. Info[%s]. [%s]\n", strScriptName.c_str(), TS_CODE_TRACE() )
        return False

    return True

def Parsing(self, strScriptName, pBuff, nSize, vecCreatedRootObjList) -> "bool":
    CNtlTSScrTokenizer clLexer( strScriptName, pBuff, nSize )

    if not Parsing( clLexer ):
        print( "Parsing error. Info[%s]. [%s]\n", strScriptName.c_str(), TS_CODE_TRACE() )
        return False

    if not Building( vecCreatedRootObjList ):
        print( "Building error. Info[%s]. [%s]\n", strScriptName.c_str(), TS_CODE_TRACE() )
        return False

    return True

def Parsing(self, pLexer) -> "bool":
    class ePARSESTATE(IntEnum):
        ePARSESTATE_GLOBAL = auto()  # Global
        ePARSESTATE_OBJTYPE = auto()  # Object type
        ePARSESTATE_OBJNAME = auto()  # Object name
        ePARSESTATE_OBJ = auto()  # Object
        ePARSESTATE_VARIABLENAME = auto()  # Variable name
        ePARSESTATE_VARIABLEVALUE = auto()  # Variable value

    pairdef_NamedObjPair = std.pair<str, sOBJ_INFO>

    stackdefObjInfoStack: "std.stack<pairdef_NamedObjPair>" = None
    dict mapdefObjEnumerator

    eState = ePARSESTATE_GLOBAL
    ePrevState = ePARSESTATE_GLOBAL
    strObjType: "str" = None
    strObjName: "str" = None
    strVariableName: "str" = None
    strVariableValue: "str" = None
    strTopLevelStyle: "str" = None

    bLoop = True
    while bLoop:
        strToken = pLexer.PeekNextToken()
        if "" == strToken:
            break

        pObjType = 0

        match eState:
            case ePARSESTATE_GLOBAL:
                pObjType = m_pObjFactory.GetFactoryType( strToken )

                if pObjType:
                    eState = ePARSESTATE_OBJTYPE
                    strObjType = strToken
                    strObjName = ""

                    Info: "sOBJ_INFO" = None
                    Info.strType = strToken
                    Info.pObj = 0
                    Info.pObjType = pObjType
                    stackdefObjInfoStack.push( pairdef_NamedObjPair( "", Info ) )
                else:
                    print( "Can not find the object type. Info[%s]. [%s] \n", strToken.c_str(), TS_CODE_TRACE() )
                    return False
            break

            case ePARSESTATE_OBJTYPE:
                if "{" == strToken:
                    nNextID = mapdefObjEnumerator[strObjType]++
                    sprintf_s( g_NtlTSString, "%d", nNextID )
                    if strlen( g_NtlTSString ) == 1:
                        strObjName = strObjType + "00" + g_NtlTSString
                    elif strlen( g_NtlTSString ) == 2:
                        strObjName = strObjType + "0" + g_NtlTSString
                    else:
                        strObjName = strObjType + g_NtlTSString
                    stackdefObjInfoStack.top().first = strObjName

                    eState = ePARSESTATE_OBJ

                else:
                    strObjName = strToken
                    stackdefObjInfoStack.top().first = strObjName

                    eState = ePARSESTATE_OBJNAME
            break

            case ePARSESTATE_OBJNAME:
                if "{" != strToken:
                    print( "\'{\' does not exist. Info[%s]. [%s] \n", strToken.c_str(), TS_CODE_TRACE() )
                    return False

                eState = ePARSESTATE_OBJ
            break

            case ePARSESTATE_OBJ:
                pObjType = m_pObjFactory.GetFactoryType( strToken )
                if 0 != pObjType:
                    if stackdefObjInfoStack.empty():
                        print( "The object stack is empty. Info[%s]. [%s] \n", strToken.c_str(), TS_CODE_TRACE() )
                        return False

                    Info: "sOBJ_INFO" = None
                    Info.strType = strToken
                    Info.pObj = 0
                    Info.pObjType = pObjType

                    stackdefObjInfoStack.push( pairdef_NamedObjPair( "", Info ) )
                    strObjType = strToken
                    strObjName = ""

                    eState = ePARSESTATE_OBJTYPE
                elif "}" == strToken:
                    if stackdefObjInfoStack.empty():
                        print( "The object stack is empty. Info[%s]. [%s] \n", strToken.c_str(), TS_CODE_TRACE() )
                        return False

                    defObjPair = stackdefObjInfoStack.top()
                    stackdefObjInfoStack.pop()

                    defObjPair.second.strName = defObjPair.first
                    std.pair<dict.iterator, bool> it
                    it = m_defObjMap.insert( dict.value_type( defObjPair.first, defObjPair.second ) )
                    if not it.second:
                        print( "Inserting a object is failed. [%s] \n", TS_CODE_TRACE() )
                        return False

                    m_defObjSortedMap.insert( mmapdef_ObjSortMap.value_type( stackdefObjInfoStack.size(), &(*it.first).second ) )

                    if not stackdefObjInfoStack.empty():
                        defParentObj = stackdefObjInfoStack.top()
                        defParentObj.second.listChildren.push_back( &(*it.first).second )
                    else:
                        eState = ePARSESTATE_GLOBAL
                elif 1 == strToken.length() and pLexer.IsOperator( strToken[0] ):
                    print( "Parsing is failed. ParamInfo[%s]. [%s] \n", strToken.c_str(), TS_CODE_TRACE() )
                    return False
                else:
                    strVariableName = strToken
                    strVariableValue.erase()

                    ePrevState = ePARSESTATE_OBJ
                    eState = ePARSESTATE_VARIABLENAME
            break

            case ePARSESTATE_VARIABLENAME:
                if "=" == strToken:
                    eState = ePARSESTATE_VARIABLEVALUE
                elif strToken == ";":
                    if not stackdefObjInfoStack.top().second.pObjType.HasProperty( strVariableName ):
                        print( "Don't have the variable type. Info[%s]. [%s] \n", strVariableName.c_str(), TS_CODE_TRACE() )
                        return False

                    stackdefObjInfoStack.top().second.Property.m_defProperty.insert( std.pair<str, str>( strVariableName, "" ) )
                    strVariableName = ""
                    strVariableValue.erase()

                    eState = ePrevState
                else:
                    print( "Must be \'=\' or \';\'. Info[%s]. [%s] \n", strToken.c_str(), TS_CODE_TRACE() )
                    return False
            break

            case ePARSESTATE_VARIABLEVALUE:
                if ";" != strToken:
                    strVariableValue += strToken
                else:
                    if stackdefObjInfoStack.empty():
                        m_defGlobalList.push_back( pairdef_VariablePair( strVariableName, strVariableValue ) )
                    elif not stackdefObjInfoStack.top().second.pObjType.HasProperty( strVariableName ):
                        print( "Don't have the variable type. Info[%s]. [%s] \n", strVariableName.c_str(), TS_CODE_TRACE() )
                        return False
                    else:
                        stackdefObjInfoStack.top().second.Property.m_defProperty.insert( std.make_pair( strVariableName, strVariableValue ) )

                    strVariableName = ""
                    strVariableValue.erase()

                    eState = ePrevState
            break

        pLexer.PopToPeek()

    return True

def Building(self, vecCreatedRootObjList) -> "bool":

    for p in :iterator cit = m_defObjSortedMap.begin(); cit != m_defObjSortedMap.end(); cit += 1:
        pInfo = (*cit).second

        if 0 == pInfo.pObj:
            pInfo.pObj = m_pObjFactory.CreateObj( pInfo.strType.c_str() )
            if 0 == pInfo.pObj:
                print( "Creating the object is failed. Info[%s]. [%s] \n", pInfo.strType.c_str(), TS_CODE_TRACE() )
                return False

            pInfo.pObj.ApplyScriptDataForScript( pInfo.Property )

            vecCreatedRootObjList.push_back( pInfo.pObj )

        if not pInfo.listChildren.empty():
            for d in :list< sOBJ_INFO* >.iterator cit2 = pInfo.listChildren.begin(); cit2 != pInfo.listChildren.end(); cit2 += 1:
                pChildInfo = *cit2
                if 0 == pChildInfo.pObj:
                    pChildInfo.pObj = m_pObjFactory.CreateObj( pChildInfo.strType.c_str() )
                    if 0 == pChildInfo.pObj:
                        print( "Creating the object is failed. Info[%s]. [%s]", pChildInfo.strType.c_str(), TS_CODE_TRACE() )
                        return False

                    pChildInfo.pObj.ApplyScriptDataForScript( pChildInfo.Property )

                    pInfo.pObj.AttachChildForScript( pChildInfo.pObj )
                    pChildInfo.pObj.SetParentForScript( pInfo.pObj )
            pInfo.listChildren.clear()

    return True

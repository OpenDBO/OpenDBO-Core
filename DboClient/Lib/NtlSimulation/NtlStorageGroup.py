# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlStorageGroup.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlStorageGroup.cpp` (586 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Precompile
from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlStorageGroup import *  # noqa: F403 (it is fine)

# Storage
from NtlStorageMTContainer import *  # noqa: F403 (it is fine)
from NtlStorageTextSerializer import *  # noqa: F403 (it is fine)
from NtlStorageBinarySerializer import *  # noqa: F403 (it is fine)

#
from NtlTokenizer import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)

def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "bool":
    return True

def Destroy(self) -> None:
    for each( std.pair< eNTL_STORAGE_TYPE, CNtlStorageUnit* > pair in m_mapStorageUnit )
        if pair.second:
            pair.second.Destroy()

            NTL_DELETE( pair.second )

    m_mapStorageUnit.clear()

#
# \brief NtlStorageGroup의 개념적인 Base load 함수
# 특정한 로딩을 해야 하는 Group이 생길 경우는 이 Class를 상속받는
# 자식 클래스에서 오버라이딩해서 사용을 한다.
# \param pS		(CNtlStorageSerializer*) Load에 사용될 Serializer buffer
# \return 성공여부
def Load(self, pS) -> "bool":
    if eNTL_STORAGE_SERIALIZER_TEXT == pS.GetStorageSerializerType():
        CNtlTokenizer lexer( pS.GetData() )
        if not lexer.IsSuccess():
            return False

        # Text Parser

        # [카테고리]
        # [KEY] = [VALUE];

        eCurrentType = eNTL_STORAGE_INVALID

        class eTextState(IntEnum):
            eTEXT_KEY = 0
            eTEXT_EQUAL = auto()
            eTEXT_VALUE = auto()
            eTEXT_SEMICOLON = auto()

        eState = eTEXT_KEY
        str strKey, strValue
        while True:  # was: for(;;)  TODO(snake): figure out what this loop does
            token = lexer.PeekNextToken()

            # 현재 토큰이 카테고리인지 확인하고 카테고리이면 다음 값은 키 -> = -> 값 -> ; 으로 데이터를 확인한다.
            for i in range(0, eNTL_STORAGE_NUMS):
                if token.compare( g_acNtlStorageTypeString[i] ) == 0:
                    eState = eTEXT_KEY
                    eCurrentType = i
                    token = lexer.PeekNextToken()
                    break

            if token.empty():
                break

            match eState:
                case eTEXT_KEY:
                    if token == "=" or token == ";":
                        return False
                    else:
                        strKey = token
                        eState = eTEXT_EQUAL
                break
                case eTEXT_EQUAL:
                    if token != "=":
                        return False
                    else:
                        eState = eTEXT_VALUE
                break
                case eTEXT_VALUE:
                    if token == "=" or token == ";":
                        return False
                    else:
                        strValue = token
                        eState = eTEXT_SEMICOLON
                break
                case eTEXT_SEMICOLON:
                    if token != ";":
                        return False
                    else:
                        # eTEXT_SEMICOLON 이 확인되면 저장하고 있는 Key와 Value를 현재의 Current Type에 맞는
                        # Unit에 넣어준다. 만약 eCurrentType의 현재의 Group에 포함되지 않은 Unit이라면
                        # 오류를 발생하고 return 한다. 그렇게 되면 현재까지 저장한 Key Value를 제외하고 이외의
                        # 항목들은 다 Default로 남아 있게 된다.
                        it = m_mapStorageUnit.find( eCurrentType )
                        if it == m_mapStorageUnit.end():
                            return False

                        # 현재 들어온 KEY값이 MappingTable에 존재하지 않는 경우, 현재의 라인을날려버린다. 그렇게 되면 잘못된
                        # KEY값의 항목만 저장이 되지 않고 나머지는 정상적으로 처리한다.
                        uiKey = 0
                        if not GetNtlStorageMTContainer().GetKeyFromString( strKey, uiKey ):
                            eState = eTEXT_KEY
                            continue
                        else:
                            (*it).second.SetData( uiKey, strValue )

                        eState = eTEXT_KEY
                break
                case _:
                    break

        return True
    elif eNTL_STORAGE_SERIALIZER_BINARY == pS.GetStorageSerializerType():
        # Binary는 각각의 알맞은 키를 가져와야함.
        # CNtlStorageBinarySerializer* pBianrySerializer = (CNtlStorageBinarySerializer*)pS;

        uiKey: "int" = None
        eCurrentType = eNTL_STORAGE_INVALID

        nCount = 0
        bLoaded = False
        while not bLoaded:
            # 무한루프 방지
            if nCount += 1 > 1000000:
                break

            if pS.IsEmpty():
                break

            (*pS) >> uiKey
            match uiKey:
                # Case By Case
                case dSTORAGE_CATEGORY:
                    # 카테고리에 알맞은 유닛을 만든다.
                    strCategory: "str" = None
                    (*pS) >> strCategory

                    # 어떠한 카테고리인지 확인
                    eType = eNTL_STORAGE_INVALID
                    for i in range(0, eNTL_STORAGE_NUMS):
                        if strCategory.compare( g_acNtlStorageTypeString[i] ) == 0:
                            eType = i

                            break

                    if eType == eNTL_STORAGE_INVALID:
                        # 정의되어 있는 카테고리를 찾지 못했으면 데이타가 잘못된 것이다.
                        return False

                    # If it does not, overwrite it if you are making it.
                    it = m_mapStorageUnit.find( eType )
                    if it == m_mapStorageUnit.end():
                        pUnit = NTL_NEW CNtlStorageUnit()
                        if not pUnit.Create( eType ):
                            return False

                    eCurrentType = eType
                break
                case dSTORAGE_EOF:
                    # 정상적으로 로딩이 완료
                    bLoaded = True
                break
                case _:
                    # 카테고리가 아닌 것은 모두 다 uiKey에 따른 데이타이다.
                    # 현재 커렌트 타입을 가져와서
                    it = m_mapStorageUnit.find( eCurrentType )
                    if it == m_mapStorageUnit.end():
                        return False

                    strData: "str" = None
                    (*pS) >> strData
                    (*it).second.SetData( uiKey, strData )
                break


        # ByNarySerializer에 다시 Data를 넣어줄 필요가 없다.
        # for each( std::pair< eNTL_STORAGE_TYPE, CNtlStorageUnit* > pair in m_mapStorageUnit )
        # {
        # if( pair.second )
        # {
        # (*pBianrySerializer) << (unsigned int)dSTORAGE_CATEGORY;
        # (*pBianrySerializer) << (std::string) g_acNtlStorageTypeString[pair.second->GetType()];
        #
        # for each( std::pair< unsigned int, std::string > pairValue in pair.second->m_mapStorageData )
        # {
        # (*pBianrySerializer) << (std::string)GetNtlStorageMTContainer()->GetString( pairValue.first );
        # (*pBianrySerializer) << (std::string)pairValue.second;
        # }
        # }
        # }

        return True

    return False

#
# \brief NtlStorageGroup의 개념적인 Base save 함수
# 특별한 저장을 해야 하는 Group이 생길 경우는 이 Class를 상속받는
# 자식 클래스에서 오버라이딩해서 사용을 한다.
# \param pS		(CNtlStorageSerializer*) save에 사용될 Serializer buffer
# \return 성공여부
def Save(self, pS) -> "bool":
    # Storage
    if eNTL_STORAGE_SERIALIZER_TEXT == pS.GetStorageSerializerType():
        #CNtlStorageTextSerializer pSerializer = (CNtlStorageTextSerializer)s;

        pTextSerializer = pS

        for each( std.pair< eNTL_STORAGE_TYPE, CNtlStorageUnit* > pair in m_mapStorageUnit )
            (*pTextSerializer) << g_acNtlStorageTypeString[pair.second.GetType()]
            (*pTextSerializer) << "\n"

            if pair.second:
                for each( std.pair< unsigned int, str > pairValue in pair.second.m_mapStorageData )
                    (*pTextSerializer) << (str)GetNtlStorageMTContainer().GetString( pairValue.first )
                    (*pTextSerializer) << " = "
                    (*pTextSerializer) << (str)pairValue.second  # Data ( std::string )
                    (*pTextSerializer) << ";\n"

            (*pTextSerializer) << "\0"

        return True
    elif eNTL_STORAGE_SERIALIZER_BINARY == pS.GetStorageSerializerType():
        pBianrySerializer = pS

        for each( std.pair< eNTL_STORAGE_TYPE, CNtlStorageUnit* > pair in m_mapStorageUnit )
            if pair.second:
                (*pBianrySerializer) << dSTORAGE_CATEGORY
                (*pBianrySerializer) << (str) g_acNtlStorageTypeString[pair.second.GetType()]

                for each( std.pair< unsigned int, str > pairValue in pair.second.m_mapStorageData )
                    (*pBianrySerializer) << pairValue.first
                    (*pBianrySerializer) << (str)pairValue.second

        (*pBianrySerializer) << dSTORAGE_EOF

        return True

    return False

def Reset(self) -> "bool":
    for each( std.pair<eNTL_STORAGE_TYPE, CNtlStorageUnit*> pair in m_mapStorageUnit )
    if pair.second.Reset():
        return True

    return False

def SetData(self, uiKey, nData) -> "bool":
    outstream: "std.ostringstream" = None
    outstream << nData
    strData = outstream.str()

    for each( std.pair<eNTL_STORAGE_TYPE, CNtlStorageUnit*> pair in m_mapStorageUnit )
    if pair.second.SetData( uiKey, strData ):
        return True

    return False

def SetData(self, uiKey, fData) -> "bool":
    outstream: "std.ostringstream" = None
    outstream << fData
    strData = outstream.str()

    for each( std.pair<eNTL_STORAGE_TYPE, CNtlStorageUnit*> pair in m_mapStorageUnit )
    if pair.second.SetData( uiKey, strData ):
        return True

    return False

def SetData(self, uiKey, strData) -> "bool":
    for each( std.pair<eNTL_STORAGE_TYPE, CNtlStorageUnit*> pair in m_mapStorageUnit )
    if pair.second.SetData( uiKey, strData ):
        return True

    return False

def SetData(self, uiKey, bData) -> "bool":
    strData: "str" = None
    if bData:
        strData = dSTORAGE_TRUE
    else:
        strData = dSTORAGE_FALSE

    for each( std.pair<eNTL_STORAGE_TYPE, CNtlStorageUnit*> pair in m_mapStorageUnit )
    if pair.second.SetData( uiKey, strData ):
        return True

    return False

def SetData(self, uiKey, acData) -> "bool":
    str strData( acData )

    for each( std.pair<eNTL_STORAGE_TYPE, CNtlStorageUnit*> pair in m_mapStorageUnit )
    if pair.second.SetData( uiKey, strData ):
        return True

    return False

def GetIntData(self, uiKey, nData) -> "bool":
    strOut: "str" = None

    for each( std.pair<eNTL_STORAGE_TYPE, CNtlStorageUnit*> pair in m_mapStorageUnit )
    if pair.second.GetData( uiKey, strOut ):
        nData = atoi(strOut.c_str())
        return True


    return False

def GetStringData(self, uiKey, strData) -> "bool":
    strOut: "str" = None

    for each( std.pair<eNTL_STORAGE_TYPE, CNtlStorageUnit*> pair in m_mapStorageUnit )
    if pair.second.GetData( uiKey, strOut ):
        strData = strOut.c_str()
        return True

    return False


def GetBoolData(self, uiKey, bData) -> "bool":
    strOut: "str" = None

    for each(std.pair<eNTL_STORAGE_TYPE, CNtlStorageUnit*> pair in m_mapStorageUnit)
        if pair.second.GetData(uiKey, strOut):
            if strOut.compare(dSTORAGE_TRUE) == 0:
                bData = True
            else:
                bData = False

            return True

    return False

def GetFloatData(self, uiKey, fData) -> "bool":
    strOut: "str" = None

    for each( std.pair<eNTL_STORAGE_TYPE, CNtlStorageUnit*> pair in m_mapStorageUnit )
    if pair.second.GetData( uiKey, strOut ):
        fData = atof( strOut.c_str() )
        return True

    return False


def UnitCheck(self) -> None:
    for each( std.pair< eNTL_STORAGE_TYPE, CNtlStorageUnit* > pair in m_mapStorageUnit )
    pair.second.UnitCheck()

def SetStorageGroupType(self, eType) -> None:
    m_eGroupType = eType

def GetStorageGroupType(self) -> "eNTL_STORAGE_GROUP_TYPE":
    return m_eGroupType

def GetIntData(self, uiKey) -> "int":
    strOut: "str" = None

    for each( std.pair<eNTL_STORAGE_TYPE, CNtlStorageUnit*> pair in m_mapStorageUnit )
    if pair.second.GetData( uiKey, strOut ):
        return atoi(strOut.c_str())

    return 0

def GetBoolData(self, uiKey) -> "bool":
    strOut: "str" = None

    for each( std.pair<eNTL_STORAGE_TYPE, CNtlStorageUnit*> pair in m_mapStorageUnit )
    if pair.second.GetData( uiKey, strOut ):
        if strOut.compare( dSTORAGE_TRUE ) == 0:
            return True
        else:
            return False

    return False

def GetFloatData(self, uiKey) -> "float":
    strOut: "str" = None

    for each( std.pair<eNTL_STORAGE_TYPE, CNtlStorageUnit*> pair in m_mapStorageUnit )
    if pair.second.GetData( uiKey, strOut ):
        return atof( strOut.c_str() )

    return 0.0

def GetStringData(self, uiKey) -> "str":
    strOut: "str" = None

    for each( std.pair<eNTL_STORAGE_TYPE, CNtlStorageUnit*> pair in m_mapStorageUnit )
    if pair.second.GetData( uiKey, strOut ):
        return strOut

    return strOut

def IsHave(self, eType) -> "bool":
    it = m_mapStorageUnit.find( eType )
    if it == m_mapStorageUnit.end():
        return False

    return True

def GetStorageUnit(self, eType) -> "CNtlStorageUnit":
    it = m_mapStorageUnit.find( eType )
    if it == m_mapStorageUnit.end():
        return None

    return (*it).second

def SetUnitApplyFunc(self, func) -> "bool":
    for each( std.pair<eNTL_STORAGE_TYPE, CNtlStorageUnit*> pair in m_mapStorageUnit )
    pair.second.SetApplyFunc( func )

    return True

# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSEMTeleport.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSEMTeleport.cpp` (306 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSEMTeleport import *  # noqa: F403 (it is fine)
from DboTSCoreDefine import *  # noqa: F403 (it is fine)
from NtlTSMemIO import *  # noqa: F403 (it is fine)


@dataclass  # was a struct
class sTELEPORT_PARAM:
    def __init__(self, false):
        return

    self.bFind: "bool" = None

class CDboTSEMTeleport_Recv(CNtlTSRecv):
    # public:  (we are all consenting adults here)
    def Search(self, pEntity, pParam) -> "NTL_TSRESULT": ...
    def Run(self, arg1, void) -> "NTL_TSRESULT":
        return 0

def Search(self, pEntity, pParam) -> "NTL_TSRESULT":
    if pEntity.GetEntityType() == DBO_EVENT_TYPE_ID_TELEPORT:
        (pParam).bFind = True

    return 0


#
# Event mapper teleport


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def FindTSList(self, uiId, strKey) -> "CNtlTSEvtMapper.vecdef_TID_LIST":
    UNREFERENCED_PARAMETER( uiId )

    it = m_defTeleportMapper.find( strKey )
    if it == m_defTeleportMapper.end():
        return None

    return &(it.second)

def Clear(self) -> None:
    m_defTeleportMapper.clear()

def Load(self, strFileName) -> "bool":
    pFile = None
    fopen_s( pFile, strFileName.c_str(), "rb" )

    if None == pFile:
        return False

    m_defTeleportMapper.clear()

    #////////////////////////////////////////////////////////////////////////
    #
    #	Mapper counter
    #
    #////////////////////////////////////////////////////////////////////////
    nMapperCnt: "int" = None
    fread( nMapperCnt, len(nMapperCnt), 1, pFile )

    for nCurMapperCnt in range(0, nMapperCnt):
        #////////////////////////////////////////////////////////////////////////
        #
        #	String
        #
        #////////////////////////////////////////////////////////////////////////
        nStrLen: "int" = None
        fread( nStrLen, len(nStrLen), 1, pFile )

        pStr = char[nStrLen+1]
        fread( pStr, nStrLen, 1, pFile )
        pStr[nStrLen] = '\0'

        pTrigList = &m_defTeleportMapper.insert( mapdef_TELEPORT_MAPPER.value_type( pStr, vecdef_TID_LIST() ) ).first.second

        del pStr
        pStr = None

        #////////////////////////////////////////////////////////////////////////
        #	Trigger counter
        #////////////////////////////////////////////////////////////////////////
        nTrigCnt: "int" = None
        fread( nTrigCnt, len(nTrigCnt), 1, pFile )

        for nCurTrigCnt in range(0, nTrigCnt):
            #////////////////////////////////////////////////////////////////////////
            #	Trigger
            #////////////////////////////////////////////////////////////////////////
            tID: "NTL_TS_T_ID" = None
            fread( tID, len(tID), 1, pFile )

            pTrigList.push_back( tID )

    fclose( pFile )

    return True

def Load(self, pData, nDataSize) -> "bool":
    CNtlTSMemInput clMemInput( pData, nDataSize )

    m_defTeleportMapper.clear()

    #////////////////////////////////////////////////////////////////////////
    #
    #	Mapper counter
    #
    #////////////////////////////////////////////////////////////////////////
    nMapperCnt: "int" = None
    if not clMemInput.Read( nMapperCnt, len(nMapperCnt) ):
        m_defTeleportMapper.clear()
        return False

    for nCurMapperCnt in range(0, nMapperCnt):
        #////////////////////////////////////////////////////////////////////////
        #
        #	String
        #
        #////////////////////////////////////////////////////////////////////////
        nStrLen: "int" = None
        if not clMemInput.Read( nStrLen, len(nStrLen) ):
            m_defTeleportMapper.clear()
            return False

        pStr = char[nStrLen+1]

        if not clMemInput.Read( pStr, nStrLen ):
            m_defTeleportMapper.clear()
            return False

        pStr[nStrLen] = '\0'

        pTrigList = &m_defTeleportMapper.insert( mapdef_TELEPORT_MAPPER.value_type( pStr, vecdef_TID_LIST() ) ).first.second

        del pStr
        pStr = None

        #////////////////////////////////////////////////////////////////////////
        #	Trigger counter
        #////////////////////////////////////////////////////////////////////////
        nTrigCnt: "int" = None
        if not clMemInput.Read( nTrigCnt, len(nTrigCnt) ):
            m_defTeleportMapper.clear()
            return False

        for nCurTrigCnt in range(0, nTrigCnt):
            #////////////////////////////////////////////////////////////////////////
            #	Trigger
            #////////////////////////////////////////////////////////////////////////
            tID: "NTL_TS_T_ID" = None
            if not clMemInput.Read( tID, len(tID) ):
                m_defTeleportMapper.clear()
                return False

            pTrigList.push_back( tID )

    return True

def Save(self, strFileName) -> "bool":
    pFile = None
    fopen_s( pFile, strFileName.c_str(), "wb" )

    if None == pFile:
        return False

    #////////////////////////////////////////////////////////////////////////
    #
    #	Mapper counter
    #
    #////////////////////////////////////////////////////////////////////////
    nMapperCnt = m_defTeleportMapper.size()
    fwrite( nMapperCnt, len(nMapperCnt), 1, pFile )

    itMapper = m_defTeleportMapper.begin()
    while True:  # was: for(; itMapper != m_defTeleportMapper.end(); ++itMapper)  TODO(snake): figure out what this loop does
        #////////////////////////////////////////////////////////////////////////
        #
        #	String
        #
        #////////////////////////////////////////////////////////////////////////
        nStrLen = itMapper.first.size()
        pStr = itMapper.first.c_str()
        fwrite( nStrLen, len(nStrLen), 1, pFile )
        fwrite( pStr, nStrLen, 1, pFile )

        #////////////////////////////////////////////////////////////////////////
        #
        #	Trigger list size
        #
        #////////////////////////////////////////////////////////////////////////
        nTrigListSize = itMapper.second.size()
        fwrite( nTrigListSize, len(nTrigListSize), 1, pFile )

        itTList = itMapper.second.begin()
        while True:  # was: for(; itTList != itMapper->second.end(); ++itTList)  TODO(snake): figure out what this loop does
            #////////////////////////////////////////////////////////////////////////
            #	Trigger
            #////////////////////////////////////////////////////////////////////////
            tID = *itTList
            fwrite( tID, len(tID), 1, pFile )

    fclose( pFile )

    return True

def AddBuildData(self, strKey, TList, pTblList, pParameter) -> "bool":
    UNREFERENCED_PARAMETER( pTblList )
    UNREFERENCED_PARAMETER( pParameter )

    if m_defTeleportMapper.find( strKey ) == m_defTeleportMapper.end():
        m_defTeleportMapper[strKey] = vecdef_TID_LIST()

    defTIDList = m_defTeleportMapper[strKey]

    # Trigger system script들을 순회하면서 해당 teleport 로 시작할 수 있는
    # trigger를 찾는다

    sParam: "sTELEPORT_PARAM" = None
    clRecv: "CDboTSEMTeleport_Recv" = None

    pTrig: "CNtlTSTrigger" = None
    citTSBegin = TList.begin()
    citTSEnd = TList.end()

    while True:  # was: for(; citTSBegin != citTSEnd; ++citTSBegin)  TODO(snake): figure out what this loop does
        pTrig = citTSBegin.second

        sParam.bFind = False

        pTrig.SearchTarget( NTL_TS_MAIN_GROUP_ID, START_CONTAINER_ID, clRecv, sParam )

        if sParam.bFind:
            defTIDList.push_back( citTSBegin.first )

    return True

def DelBuildData(self, strKey) -> "bool":
    it = m_defTeleportMapper.find( strKey )
    if it != m_defTeleportMapper.end():
        m_defTeleportMapper.erase( it )

    return True

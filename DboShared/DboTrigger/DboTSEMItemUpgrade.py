# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSEMItemUpgrade.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSEMItemUpgrade.cpp` (306 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSEMItemUpgrade import *  # noqa: F403 (it is fine)
from DboTSCoreDefine import *  # noqa: F403 (it is fine)
from NtlTSMemIO import *  # noqa: F403 (it is fine)


@dataclass  # was a struct
class sITEMUPGRADE_PARAM:
    def __init__(self, false):
        return

    self.bFind: "bool" = None

class CDboTSEMItemUpgrade_Recv(CNtlTSRecv):
    # public:  (we are all consenting adults here)
    def Search(self, pEntity, pParam) -> "NTL_TSRESULT": ...
    def Run(self, arg1, void) -> "NTL_TSRESULT":
        return 0

def Search(self, pEntity, pParam) -> "NTL_TSRESULT":
    if pEntity.GetEntityType() == DBO_EVENT_TYPE_ID_ITEM_UPGRADE:
        (pParam).bFind = True

    return 0


#
# Event mapper item upgrade


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def FindTSList(self, uiId, strKey) -> "CNtlTSEvtMapper.vecdef_TID_LIST":
    UNREFERENCED_PARAMETER( uiId )

    it = m_defItemUpgradeMapper.find( strKey )
    if it == m_defItemUpgradeMapper.end():
        return None

    return &(it.second)

def Clear(self) -> None:
    m_defItemUpgradeMapper.clear()

def Load(self, strFileName) -> "bool":
    pFile = None
    fopen_s( pFile, strFileName.c_str(), "rb" )

    if None == pFile:
        return False

    m_defItemUpgradeMapper.clear()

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

        pTrigList = &m_defItemUpgradeMapper.insert( mapdef_ITEMUPGRADE_MAPPER.value_type( pStr, vecdef_TID_LIST() ) ).first.second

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

    m_defItemUpgradeMapper.clear()

    #////////////////////////////////////////////////////////////////////////
    #
    #	Mapper counter
    #
    #////////////////////////////////////////////////////////////////////////
    nMapperCnt: "int" = None
    if not clMemInput.Read( nMapperCnt, len(nMapperCnt) ):
        m_defItemUpgradeMapper.clear()
        return False

    for nCurMapperCnt in range(0, nMapperCnt):
        #////////////////////////////////////////////////////////////////////////
        #
        #	String
        #
        #////////////////////////////////////////////////////////////////////////
        nStrLen: "int" = None
        if not clMemInput.Read( nStrLen, len(nStrLen) ):
            m_defItemUpgradeMapper.clear()
            return False

        pStr = char[nStrLen+1]

        if not clMemInput.Read( pStr, nStrLen ):
            m_defItemUpgradeMapper.clear()
            return False

        pStr[nStrLen] = '\0'

        pTrigList = &m_defItemUpgradeMapper.insert( mapdef_ITEMUPGRADE_MAPPER.value_type( pStr, vecdef_TID_LIST() ) ).first.second

        del pStr
        pStr = None

        #////////////////////////////////////////////////////////////////////////
        #	Trigger counter
        #////////////////////////////////////////////////////////////////////////
        nTrigCnt: "int" = None
        if not clMemInput.Read( nTrigCnt, len(nTrigCnt) ):
            m_defItemUpgradeMapper.clear()
            return False

        for nCurTrigCnt in range(0, nTrigCnt):
            #////////////////////////////////////////////////////////////////////////
            #	Trigger
            #////////////////////////////////////////////////////////////////////////
            tID: "NTL_TS_T_ID" = None
            if not clMemInput.Read( tID, len(tID) ):
                m_defItemUpgradeMapper.clear()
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
    nMapperCnt = m_defItemUpgradeMapper.size()
    fwrite( nMapperCnt, len(nMapperCnt), 1, pFile )

    itMapper = m_defItemUpgradeMapper.begin()
    while True:  # was: for(; itMapper != m_defItemUpgradeMapper.end(); ++itMapper)  TODO(snake): figure out what this loop does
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

    if m_defItemUpgradeMapper.find( strKey ) == m_defItemUpgradeMapper.end():
        m_defItemUpgradeMapper[strKey] = vecdef_TID_LIST()

    defTIDList = m_defItemUpgradeMapper[strKey]

    # Trigger system script들을 순회하면서 해당 Item upgrade 로 시작할 수 있는
    # trigger를 찾는다

    sParam: "sITEMUPGRADE_PARAM" = None
    clRecv: "CDboTSEMItemUpgrade_Recv" = None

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
    it = m_defItemUpgradeMapper.find( strKey )
    if it != m_defItemUpgradeMapper.end():
        m_defItemUpgradeMapper.erase( it )

    return True

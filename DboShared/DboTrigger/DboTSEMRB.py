# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSEMRB.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSEMRB.cpp` (332 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSEMRB import *  # noqa: F403 (it is fine)
from DboTSCoreDefine import *  # noqa: F403 (it is fine)
from DboTSRB import *  # noqa: F403 (it is fine)
from NtlTSMemIO import *  # noqa: F403 (it is fine)


#
# Event mapper rank-battle receiver

@dataclass  # was a struct
class sRB_PARAM:
    def __init__(self, xffffffff):
        return

    self.bFind: "bool" = None
    self.uiTblIdx: "int" = None

class CDboTSEMRB_Recv(CNtlTSRecv):
    # public:  (we are all consenting adults here)
    def Search(self, pEntity, pParam) -> "NTL_TSRESULT": ...
    def Run(self, arg1, void) -> "NTL_TSRESULT":
        return 0

def Search(self, pEntity, pParam) -> "NTL_TSRESULT":
    if pEntity.GetEntityType() == DBO_EVENT_TYPE_ID_RB:
        (pParam).bFind = True

        pRB = pEntity
        (pParam).uiTblIdx = pRB.GetRBTblIdx()

    return 0


#
# Event mapper rank-battle


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def FindTSList(self, uiId, strKey) -> "CNtlTSEvtMapper.vecdef_TID_LIST":
    if 0xffffffff == uiId:
        it = m_defTotalTSList.find( strKey )
        if it == m_defTotalTSList.end():
            return 0
        else:
            return &(it.second)
    else:
        return CNtlTSEvtMapper.FindTSList( uiId, strKey )

def Load(self, strFileName) -> "bool":
    pFile = None
    fopen_s( pFile, strFileName.c_str(), "rb" )

    if None == pFile:
        return False

    m_defTotalTSList.clear()

    #////////////////////////////////////////////////////////////////////////
    #	TS list counter
    #////////////////////////////////////////////////////////////////////////
    nTSListCnt: "int" = None
    fread( nTSListCnt, len(nTSListCnt), 1, pFile )

    for nCurTSListCnt in range(0, nTSListCnt):
        #////////////////////////////////////////////////////////////////////////
        #	string
        #////////////////////////////////////////////////////////////////////////
        nStrLen: "int" = None
        fread( nStrLen, len(nStrLen), 1, pFile )

        pStr = char[nStrLen+1]
        fread( pStr, nStrLen, 1, pFile )
        pStr[nStrLen] = '\0'

        pTrigList = &m_defTotalTSList.insert( hashdef_TS_LIST.value_type( pStr, vecdef_TID_LIST() ) ).first.second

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

    m_defTotalTSList.clear()

    #////////////////////////////////////////////////////////////////////////
    #	TS list counter
    #////////////////////////////////////////////////////////////////////////
    nTSListCnt: "int" = None
    if not clMemInput.Read( nTSListCnt, len(nTSListCnt) ):
        m_defTotalTSList.clear()
        return False

    for nCurTSListCnt in range(0, nTSListCnt):
        #////////////////////////////////////////////////////////////////////////
        #	string
        #////////////////////////////////////////////////////////////////////////
        nStrLen: "int" = None
        if not clMemInput.Read( nStrLen, len(nStrLen) ):
            m_defTotalTSList.clear()
            return False

        pStr = char[nStrLen+1]

        if not clMemInput.Read( pStr, nStrLen ):
            m_defTotalTSList.clear()
            return False

        pStr[nStrLen] = '\0'

        pTrigList = &m_defTotalTSList.insert( hashdef_TS_LIST.value_type( pStr, vecdef_TID_LIST() ) ).first.second

        del pStr
        pStr = None

        #////////////////////////////////////////////////////////////////////////
        #	Trigger counter
        #////////////////////////////////////////////////////////////////////////
        nTrigCnt: "int" = None
        if not clMemInput.Read( nTrigCnt, len(nTrigCnt) ):
            m_defTotalTSList.clear()
            return False

        for nCurTrigCnt in range(0, nTrigCnt):
            #////////////////////////////////////////////////////////////////////////
            #	Trigger
            #////////////////////////////////////////////////////////////////////////
            tID: "NTL_TS_T_ID" = None
            if not clMemInput.Read( tID, len(tID) ):
                m_defTotalTSList.clear()
                return False

            pTrigList.push_back( tID )

    return True

def Save(self, strFileName) -> "bool":
    pFile = None
    fopen_s( pFile, strFileName.c_str(), "wb" )

    if None == pFile:
        return False

    #////////////////////////////////////////////////////////////////////////
    #	TS list counter
    #////////////////////////////////////////////////////////////////////////
    nTSListCnt = m_defTotalTSList.size()
    fwrite( nTSListCnt, len(nTSListCnt), 1, pFile )

    itTSList = m_defTotalTSList.begin()
    while True:  # was: for(; itTSList != m_defTotalTSList.end(); ++itTSList)  TODO(snake): figure out what this loop does
        #////////////////////////////////////////////////////////////////////////
        #	string
        #////////////////////////////////////////////////////////////////////////
        nStrLen = itTSList.first.size()
        pStr = itTSList.first.c_str()
        fwrite( nStrLen, len(nStrLen), 1, pFile )
        fwrite( pStr, nStrLen, 1, pFile )

        #////////////////////////////////////////////////////////////////////////
        #	Trigger counter
        #////////////////////////////////////////////////////////////////////////
        nTrigCnt = itTSList.second.size()
        fwrite( nTrigCnt, len(nTrigCnt), 1, pFile )

        itTList = itTSList.second.begin()
        while True:  # was: for(; itTList != itTSList->second.end(); ++itTList)  TODO(snake): figure out what this loop does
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

    sParam: "sRB_PARAM" = None
    clRecv: "CDboTSEMRB_Recv" = None

    # Trigger system script들을 순회하면서 해당 rank-battle table index로 시작할 수 있는
    # trigger를 찾는다

    pTrig: "CNtlTSTrigger" = None
    citTSBegin = TList.begin()
    citTSEnd = TList.end()

    while True:  # was: for(; citTSBegin != citTSEnd; ++citTSBegin)  TODO(snake): figure out what this loop does
        pTrig = citTSBegin.second

        sParam.bFind = False

        pTrig.SearchTarget( NTL_TS_MAIN_GROUP_ID, START_CONTAINER_ID, clRecv, sParam )

        if sParam.bFind:
            if m_defMapper.find( sParam.uiTblIdx ) == m_defMapper.end():
                m_defMapper[sParam.uiTblIdx][strKey] = vecdef_TID_LIST()

                m_defMapper[sParam.uiTblIdx][strKey].push_back( pTrig.GetID() )
            else:
                if m_defMapper[sParam.uiTblIdx].find( strKey ) == m_defMapper[sParam.uiTblIdx].end():
                    m_defMapper[sParam.uiTblIdx][strKey] = vecdef_TID_LIST()

                    m_defMapper[sParam.uiTblIdx][strKey].push_back( pTrig.GetID() )
                else:
                    m_defMapper[sParam.uiTblIdx][strKey].push_back( pTrig.GetID() )

            if m_defTotalTSList.find( strKey ) == m_defTotalTSList.end():
                m_defTotalTSList[strKey] = vecdef_TID_LIST()
                m_defTotalTSList[strKey].push_back( pTrig.GetID() )
            else:
                m_defTotalTSList[strKey].push_back( pTrig.GetID() )

    return True

def DelBuildData(self, strKey) -> "bool":
    itMapper = m_defMapper.begin()
    while True:  # was: for(; itMapper != m_defMapper.end(); ++itMapper)  TODO(snake): figure out what this loop does
        TSList = itMapper.second
        itFind = TSList.find( strKey )
        if itFind != TSList.end():
            TSList.erase( itFind )

    return True

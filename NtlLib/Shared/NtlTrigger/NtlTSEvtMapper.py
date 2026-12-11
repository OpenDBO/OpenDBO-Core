# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSEvtMapper.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSEvtMapper.cpp` (276 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from NtlTSEvtMapper import *  # noqa: F403 (it is fine)
from NtlTSMemIO import *  # noqa: F403 (it is fine)


#
# Event mapper


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def FindTSList(self, uiId, strKey) -> "CNtlTSEvtMapper.vecdef_TID_LIST":
        citMapper = m_defMapper.find( uiId )
        if citMapper == m_defMapper.end():
            return 0

        citTS = citMapper.second.find( strKey )
        if citTS == citMapper.second.end():
            return 0

        return &citTS.second

def Clear(self) -> None:
    m_defMapper.clear()

def Load(self, strFileName) -> "bool":
    pFile = None
    fopen_s( pFile, strFileName.c_str(), "rb" )

    if None == pFile:
        return False

    m_defMapper.clear()

    #////////////////////////////////////////////////////////////////////////
    #	Mapper counter
    #////////////////////////////////////////////////////////////////////////
    nMapperCnt: "int" = None
    fread( nMapperCnt, len(nMapperCnt), 1, pFile )

    for nCurMapperCnt in range(0, nMapperCnt):
        #////////////////////////////////////////////////////////////////////////
        #	ID
        #////////////////////////////////////////////////////////////////////////
        uiID: "int" = None
        fread( uiID, len(uiID), 1, pFile )

        pTSList = &m_defMapper.insert( mapdef_MAPPER.value_type( uiID, hashdef_TS_LIST() ) ).first.second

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

            pTrigList = &pTSList.insert( hashdef_TS_LIST.value_type( pStr, vecdef_TID_LIST() ) ).first.second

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

    m_defMapper.clear()

    #////////////////////////////////////////////////////////////////////////
    #	Mapper counter
    #////////////////////////////////////////////////////////////////////////
    nMapperCnt: "int" = None
    if not clMemInput.Read( nMapperCnt, len(nMapperCnt) ):
        m_defMapper.clear()
        return False

    for nCurMapperCnt in range(0, nMapperCnt):
        #////////////////////////////////////////////////////////////////////////
        #	ID
        #////////////////////////////////////////////////////////////////////////
        uiID: "int" = None
        if not clMemInput.Read( uiID, len(uiID) ):
            m_defMapper.clear()
            return False

        pTSList = &m_defMapper.insert( mapdef_MAPPER.value_type( uiID, hashdef_TS_LIST() ) ).first.second

        #////////////////////////////////////////////////////////////////////////
        #	TS list counter
        #////////////////////////////////////////////////////////////////////////
        nTSListCnt: "int" = None
        if not clMemInput.Read( nTSListCnt, len(nTSListCnt) ):
            m_defMapper.clear()
            return False

        for nCurTSListCnt in range(0, nTSListCnt):
            #////////////////////////////////////////////////////////////////////////
            #	string
            #////////////////////////////////////////////////////////////////////////
            nStrLen: "int" = None
            if not clMemInput.Read( nStrLen, len(nStrLen) ):
                m_defMapper.clear()
                return False

            pStr = char[nStrLen+1]

            if not clMemInput.Read( pStr, nStrLen ):
                m_defMapper.clear()
                return False

            pStr[nStrLen] = '\0'

            pTrigList = &pTSList.insert( hashdef_TS_LIST.value_type( pStr, vecdef_TID_LIST() ) ).first.second

            del pStr
            pStr = None

            #////////////////////////////////////////////////////////////////////////
            #	Trigger counter
            #////////////////////////////////////////////////////////////////////////
            nTrigCnt: "int" = None
            if not clMemInput.Read( nTrigCnt, len(nTrigCnt) ):
                m_defMapper.clear()
                return False

            for nCurTrigCnt in range(0, nTrigCnt):
                #////////////////////////////////////////////////////////////////////////
                #	Trigger
                #////////////////////////////////////////////////////////////////////////
                tID: "NTL_TS_T_ID" = None
                if not clMemInput.Read( tID, len(tID) ):
                    m_defMapper.clear()
                    return False

                pTrigList.push_back( tID )

    return True

def Save(self, strFileName) -> "bool":
    pFile = None
    fopen_s( pFile, strFileName.c_str(), "wb" )

    if None == pFile:
        return False

    #////////////////////////////////////////////////////////////////////////
    #	Mapper counter
    #////////////////////////////////////////////////////////////////////////
    nMapperCnt = m_defMapper.size()
    fwrite( nMapperCnt, len(nMapperCnt), 1, pFile )

    itMapper = m_defMapper.begin()
    while True:  # was: for(; itMapper != m_defMapper.end(); ++itMapper)  TODO(snake): figure out what this loop does
        #////////////////////////////////////////////////////////////////////////
        #	ID
        #////////////////////////////////////////////////////////////////////////
        uiID = itMapper.first
        fwrite( uiID, len(uiID), 1, pFile )

        #////////////////////////////////////////////////////////////////////////
        #	TS list counter
        #////////////////////////////////////////////////////////////////////////
        nTSListCnt = itMapper.second.size()
        fwrite( nTSListCnt, len(nTSListCnt), 1, pFile )

        itTSList = itMapper.second.begin()
        while True:  # was: for(; itTSList != itMapper->second.end(); ++itTSList)  TODO(snake): figure out what this loop does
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

def AddBuildData(self, string, mapdef_TLIST, void, void) -> "bool":
    return False

def DelBuildData(self, string) -> "bool":
    return False

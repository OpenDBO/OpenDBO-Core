# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/NpcSpeechTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/NpcSpeechTable.cpp` (476 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NpcSpeechTable.cpp
#
#	Begin		:	2007-10-29
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:
#
#	Desc		:
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NpcSpeechTable import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSerializer import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
const WCHAR* CNpcSpeechTable.m_pwszSheetList[] =
    NTL_W("Table_Data_KOR"),
    None
#-----------------------------------------------------------------------------------



#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self):
    Init()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    Destroy()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Create(self, dwCodePage) -> "bool":
    return CTable.Create(dwCodePage)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Destroy(self) -> None:
    m_speechGroupList.clear()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Init(self) -> None:
    pass  # TODO(snake): port the rest of this


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def AllocNewTable(self, pwszSheetName, dwCodePage) -> None:
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pNpcSpeech = sNPC_SPEECH_TBLDAT
        if None == pNpcSpeech:
            return None

        cpInfo: "CPINFO" = None
        if False == GetCPInfo(dwCodePage, cpInfo):
            del pNpcSpeech
            return None

        m_dwCodePage = dwCodePage
        return pNpcSpeech

    return None


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pNpcSpeech = pvTable
        if False != IsBadReadPtr(pNpcSpeech, len(*pNpcSpeech)):
            return False

        del pNpcSpeech

        return True

    return False


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def AddTable(self, pvTable, bReload, bUpdate) -> "bool":
    UNREFERENCED_PARAMETER(bReload)
    UNREFERENCED_PARAMETER(bUpdate)

    pTbldat = pvTable

    if False == m_mapTableList.insert(std.pair<TBLIDX, sTBLDAT*>(pTbldat.tblidx, pTbldat)).second:
        CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "),m_wszXmlFileName, pTbldat.tblidx )
        _ASSERTE( 0 )
        return False


    if INVALID_NPC_SPEECH_TYPE != pTbldat.bySpeechType:
        if False == AddSpeechGroup( pTbldat ):
            _ASSERTE( "AddSpeechGroup Fail" )
            return False

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool":

    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pNpcSpeech = pvTable

        if 0 == wcscmp(pstrDataName.c_str(), NTL_W("Tblidx")):
            pNpcSpeech.tblidx = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Dialog_Group")):
            pNpcSpeech.dwDialogGroup = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Dialog_Type")):
            READ_STRING( bstrData, pNpcSpeech.szDialogType, _countof(pNpcSpeech.szDialogType) )

            if 0 == _strnicmp( pNpcSpeech.szDialogType, "Fainting", strlen("Fainting") ):
                pNpcSpeech.bySpeechType = NPC_SPEECH_TYPE_FAINT
            elif 0 == _strnicmp( pNpcSpeech.szDialogType, "Idle", strlen("Idle") ):
                pNpcSpeech.bySpeechType = NPC_SPEECH_TYPE_IDLE
            elif 0 == _strnicmp( pNpcSpeech.szDialogType, "Fighting", strlen("Fighting") ):
                pNpcSpeech.bySpeechType = NPC_SPEECH_TYPE_FIGHTING
            else:
                pNpcSpeech.bySpeechType = INVALID_NPC_SPEECH_TYPE
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Rate")):
            pNpcSpeech.byRate = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Text_Index")):
            pNpcSpeech.textIndex = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Ballon_Type")):
            pNpcSpeech.byBallonType = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Display_Time")):
            pNpcSpeech.dwDisplayTime = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Note")):
            READ_STRING(bstrData, pNpcSpeech.szNote, _countof(pNpcSpeech.szNote))
        else:
            CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
            return False
    else:
        return False

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def FindData(self, tblidx) -> "sTBLDAT":
    if 0 == tblidx:
        return None

    iter: "TABLEIT" = None
    iter = m_mapTableList.find(tblidx)
    if End() == iter:
        return None

    return (iter.second)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool":
    if False == bReload:
        Reset()

    byMargin = 1
    serializer >> byMargin

    bLoop = True
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        pTableData = sNPC_SPEECH_TBLDAT
        if None == pTableData:
            #- yoshiki : To log system!
            Destroy()
            return False

        if False == pTableData.LoadFromBinary(serializer):
            del pTableData
            bLoop = False
            break
        #printf("npc speech %u \n", pTableData->tblidx);
        #  [4/26/2008 zeroera] : 설명 : 실패하더라도 Load의 종료여부는 File Loading에서 결정한다
        if False == AddTable(pTableData, bReload, bUpdate):
            del pTableData

    if not (False != bLoop): break  # end of do-while

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SaveToBinary(self, serializer) -> "bool":
    serializer.Refresh()

    byMargin = 1
    serializer << byMargin

    iter: "TABLE.iterator" = None
    while True:  # was: for(iter = Begin() ; End() != iter ; iter++)  TODO(snake): figure out what this loop does
        pTableData = (iter.second)

        pTableData.SaveToBinary(serializer)

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def FindSpeechGroup(self, dwSpeechGroup) -> "sNPC_SPEECH_GROUP":
    if INVALID_DWORD == dwSpeechGroup:
        return None

    it = m_speechGroupList.find( dwSpeechGroup )
    if it == m_speechGroupList.end():
        return None

    return it.second


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def AddSpeechGroup(self, pNpcSpeechTbldat) -> "bool":
    pSpeechGroup = FindSpeechGroup( pNpcSpeechTbldat.dwDialogGroup )
    if None == pSpeechGroup:
        pSpeechGroup = sNPC_SPEECH_GROUP
        if None == pSpeechGroup:
            _ASSERTE( 0 )
            return False

        if False == m_speechGroupList.insert( SPEECH_GROUP_VAL( pNpcSpeechTbldat.dwDialogGroup, pSpeechGroup ) ).second:
            _ASSERTE( 0 )
            return False


    if False == pSpeechGroup.SetSpeechData( pNpcSpeechTbldat.bySpeechType, pNpcSpeechTbldat.byRate, pNpcSpeechTbldat.tblidx):
        _ASSERTE( 0 )
        return False


    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SetSpeechData(self, eSpeechType, byProbValue, speechTblidx) -> "bool":
    if eSpeechType >= MAX_NPC_SPEECH_TYPE:
        _ASSERTE( "Speech Type exceed MAX_NPC_SPEECH_TYPE" )
        return False

    pSpeechGroupData = &asSpeechGroupDataData[ eSpeechType ]

    byLastProb = 0
    for A in :LIST_IT it = pSpeechGroupData.speechDataList.begin() ; pSpeechGroupData.speechDataList.end() != it ; it += 1:
        byLastProb = (*it).bySpeechProb - byLastProb

    speechData: "sSPEECH_DATA" = None
    speechData.bySpeechProb = byLastProb + byProbValue
    speechData.speechTblidx = speechTblidx

    if speechData.bySpeechProb > DBO_MAX_SPEECH_RANDOM_VALUE:
        _ASSERTE( "Speech Prob exceed DBO_MAX_SPEECH_RANDOM_VALUE" )
        return False

    pSpeechGroupData.byNonSpeechProb = 100/*100%*/ - speechData.bySpeechProb

    pSpeechGroupData.speechDataList.push_back( speechData )

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetSpeechData(self, eSpeechType, byProbValue) -> "TBLIDX":
    if byProbValue < DBO_MIN_SPEECH_RANDOM_VALUE or byProbValue > DBO_MAX_SPEECH_RANDOM_VALUE:
        _ASSERTE( "byProbValue out of range[ DBO_MIN_SPEECH_RANDOM_VALUE <= byProvValue <= DBO_MAX_SPEECH_RANDOM_VALUE ]" )
        return INVALID_TBLIDX


    if eSpeechType >= MAX_NPC_SPEECH_TYPE:
        _ASSERTE( "Speech Type exceed MAX_NPC_SPEECH_TYPE" )
        return INVALID_TBLIDX

    pSpeechGroupData = &asSpeechGroupDataData[ eSpeechType ]

    # check non speech
    if byProbValue > pSpeechGroupData.byNonSpeechProb:
        return INVALID_TBLIDX

    # select speech
    for A in :LIST_IT it = pSpeechGroupData.speechDataList.begin(); it != pSpeechGroupData.speechDataList.end(); it += 1:
        if byProbValue <= (*it).bySpeechProb:
            return (*it).speechTblidx

    return INVALID_TBLIDX


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def HasSpeechData(self, eSpeechType) -> "bool":
    if eSpeechType >= MAX_NPC_SPEECH_TYPE:
        _ASSERTE( "Speech Type exceed MAX_NPC_SPEECH_TYPE" )
        return False

    return not ( asSpeechGroupDataData[ eSpeechType ].speechDataList.empty() )

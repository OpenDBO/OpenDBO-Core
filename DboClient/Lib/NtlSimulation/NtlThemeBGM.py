# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlThemeBGM.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlThemeBGM.cpp` (536 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlThemeBGM import *  # noqa: F403 (it is fine)

# shared
from WorldTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# util
from NtlXMLDoc import *  # noqa: F403 (it is fine)

# sound
from NtlSound import *  # noqa: F403 (it is fine)
from NtlSoundManager import *  # noqa: F403 (it is fine)
from NtlSoundEventGenerator import *  # noqa: F403 (it is fine)

# presentation
from NtlPLResourcePack import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)


dTHEME_BGM_UPDATE_TIME = (2.)


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_eCurWorldType(WORLD_MAIN_WORLD)
    ,m_hPlayOjbectHandle(INVALID_SERIAL_ID)
,m_hSound(INVALID_SOUND_HANDLE)
,m_fUpdateSkipTime(0.)


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION("CNtlThemeBGM::Create")

    LoadScript()

    NTL_RETURN(True)

def Destory(self) -> "VOID":
    NTL_FUNCTION("CNtlThemeBGM::Destroy")

    for i in range(0, NUM_WORLD_TYPE):
        it_THEME_BGM = m_mapTHEME_BGM_List[i].begin()
        while True:  # was: for(; it_THEME_BGM != m_mapTHEME_BGM_List[i].end() ; ++it_THEME_BGM)  TODO(snake): figure out what this loop does
            pTHEME_BGM = it_THEME_BGM.second
            NTL_DELETE(pTHEME_BGM)
        m_mapTHEME_BGM_List[i].clear()

    it_LiveBGM = m_mapSubjectBGMObejct.begin()
    while True:  # was: for(; it_LiveBGM != m_mapSubjectBGMObejct.end() ; ++it_LiveBGM)  TODO(snake): figure out what this loop does
        pTHEME_SUBJECT = it_LiveBGM.second
        NTL_DELETE(pTHEME_SUBJECT)
    m_mapSubjectBGMObejct.clear()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    m_fUpdateSkipTime += fElapsed
    if dTHEME_BGM_UPDATE_TIME > m_fUpdateSkipTime:
        return
    else:
        m_fUpdateSkipTime = 0.

    if INVALID_SOUND_HANDLE != m_hSound:
        return

    if INVALID_SERIAL_ID != m_hPlayOjbectHandle:
        return

    if INVALID_WORLD_TYPE == m_eCurWorldType:
        return

    if False == GetNtlSLGlobal().GetSobAvatar():
        return


    v3AvatarPos = GetNtlSLGlobal().GetSobAvatar().GetPosition()
    it_Theme_BMG_subject = m_mapSubjectBGMObejct.begin()

    while True:  # was: for(; it_Theme_BMG_subject != m_mapSubjectBGMObejct.end() ; ++it_Theme_BMG_subject)  TODO(snake): figure out what this loop does
        pTHEME_SUBJECT = it_Theme_BMG_subject.second
        pTHEME_BGM = pTHEME_SUBJECT.pTHEME_BGM

        if pTHEME_SUBJECT.bPlayed:
            continue

        pSob = GetNtlSobManager().GetSobObject(pTHEME_SUBJECT.hHandle)
        if not pSob:
            DBO_FAIL("Not exist sob object of handle : " << pTHEME_SUBJECT.hHandle)
            continue

        if pTHEME_BGM.fValidRange >= CNtlMath.GetLength(v3AvatarPos, pSob.GetPosition()):
            tSoundParam: "sNtlSoundPlayParameta" = None
            tSoundParam.iChannelGroup = CHANNEL_GROUP_BGM
            tSoundParam.pcFileName = pTHEME_BGM.strFileName.c_str()
            tSoundParam.eBGM_Type = BGM_TYPE_THEME_BGM
            GetSoundManager().Play(tSoundParam)

            if INVALID_SOUND_HANDLE != tSoundParam.hHandle:
                if pTHEME_BGM.bLoop:
                    CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_LOOP_THEME_BGM)
                else:
                    CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_NOT_LOOP_THEME_BGM)

                m_hSound = tSoundParam.hHandle
                m_hPlayOjbectHandle = pTHEME_SUBJECT.hHandle
                pTHEME_SUBJECT.bPlayed = True
            break

def RegisterLiveSobject(self, hHandle, uiTableIndex) -> "VOID":
    if INVALID_WORLD_TYPE == m_eCurWorldType:
        return

    if INVALID_SERIAL_ID == hHandle:
        DBO_FAIL("Theme BGM can not register invalid serial handle")
        return

    rMAP_THEME_BGM = m_mapTHEME_BGM_List[m_eCurWorldType]
    it = rMAP_THEME_BGM.find(uiTableIndex)

    if it == rMAP_THEME_BGM.end():
        return

    it_Subject = m_mapSubjectBGMObejct.find(hHandle)
    if it_Subject != m_mapSubjectBGMObejct.end():
        return

    pTHEME_SUBJECT = NTL_NEW sTHEME_SUBJECT
    pTHEME_SUBJECT.hHandle = hHandle
    pTHEME_SUBJECT.pTHEME_BGM = it.second
    pTHEME_SUBJECT.bPlayed = False

    m_mapSubjectBGMObejct[pTHEME_SUBJECT.hHandle] = pTHEME_SUBJECT

def UnregiLiveSobject(self, hHandle) -> "VOID":
    it = m_mapSubjectBGMObejct.find(hHandle)
    if it == m_mapSubjectBGMObejct.end():
        return


    pTHEME_SUBJECT = it.second
    NTL_DELETE(pTHEME_SUBJECT)
    m_mapSubjectBGMObejct.erase(it)


    if hHandle == m_hPlayOjbectHandle:
        m_hSound = INVALID_SOUND_HANDLE
        m_hPlayOjbectHandle = INVALID_SERIAL_ID

        CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_FINISH_THEME_BGM)

def LoadScript(self) -> "VOID":
    dTHEME_BGM_SCRIPT = "script\\ThemeBGM.xml"
    dREAD_BUFFER_SIZE = (128)

    XMLDoc: "CNtlXMLDoc" = None

    XMLDoc.Create()

    if GetNtlResourcePackManager().GetActiveFlags() & NTL_PACK_TYPE_FLAG_SCRIPT:
        pcData = None
        iSize = 0

        GetNtlResourcePackManager().LoadScript(dTHEME_BGM_SCRIPT, (void**)&pcData, iSize)
        if None == pcData:
            return

        # 버퍼 +1 생성
        pcBuffer = NTL_NEW char[iSize+1]
        memcpy(pcBuffer, pcData, len(char)*iSize)
        pcBuffer[iSize] = '\0'

        if False == XMLDoc.LoadXML(pcBuffer):
            DBO_FAIL("Not exist file : " << dTHEME_BGM_SCRIPT)

            NTL_ARRAY_DELETE( pcData )
            NTL_ARRAY_DELETE( pcBuffer )
            return

        NTL_ARRAY_DELETE( pcData )
        NTL_ARRAY_DELETE( pcBuffer )
    else:
        if not XMLDoc.Load(dTHEME_BGM_SCRIPT):
            DBO_FAIL("Not exist file : " << dTHEME_BGM_SCRIPT)
            return


    pRootNodeList = XMLDoc.SelectNodeList("ThemeBGM/node")
    if not pRootNodeList:
        DBO_FAIL("Not exist keyward : " << "ThemeBGM/node")
        return

    listLen = 0
    acReadBuffer = ""

    pRootNodeList.get_length(listLen)

    for i in range(0, listLen):
        pNode = None
        pRootNodeList.get_item(i, pNode)
        if not pNode:
            continue

        if False == XMLDoc.GetTextWithAttributeName(pNode, "index", acReadBuffer, dREAD_BUFFER_SIZE):
            DBO_FAIL("Not exist keyward : " << "node index")
            continue

        iNodeIndex = atoi(acReadBuffer)
        pTHEME_BGM = NTL_NEW sTHEME_BGM

        pChildNodeList = None

        # 월드 타입
        pNode.selectNodes(L"world", pChildNodeList)
        if pChildNodeList:
            listLenNode = 0
            acReadBuffer = ""

            pChildNodeList.get_length(listLenNode)

            for i in range(0, listLenNode):
                pChildNode = None
                pChildNodeList.get_item(i, pChildNode)

                if not pChildNode:
                    continue

                if False == XMLDoc.GetTextWithAttributeName(pChildNode, "type", acReadBuffer, dREAD_BUFFER_SIZE):
                    DBO_FAIL("Not exist keyward : " << "world type" << " of node index : " << iNodeIndex)
                    continue

            pTHEME_BGM.eWorldType = atoi(acReadBuffer)
        else:
            DBO_FAIL("Not exist keyward : " << "world" << " of node index : " << iNodeIndex)
            NTL_DELETE(pTHEME_BGM)
            continue

        # 테이블 타입과 인덱스
        pNode.selectNodes(L"table", pChildNodeList)
        if pChildNodeList:
            listLenNode = 0
            acReadBuffer = ""

            pChildNodeList.get_length(listLenNode)

            for i in range(0, listLenNode):
                pChildNode = None
                pChildNodeList.get_item(i, pChildNode)

                if not pChildNode:
                    continue

                if False == XMLDoc.GetTextWithAttributeName(pChildNode, "type", acReadBuffer, dREAD_BUFFER_SIZE):
                    DBO_FAIL("Not exist keyward : " << "table type" << " of node index : " << iNodeIndex)
                    continue
                else:
                    if strcmp(acReadBuffer, "npc") == 0:
                        pTHEME_BGM.eTableType = TABLE_NPC
                    elif strcmp(acReadBuffer, "mob") == 0:
                        pTHEME_BGM.eTableType = TABLE_MOB
                    elif strcmp(acReadBuffer, "object") == 0:
                        pTHEME_BGM.eTableType = TABLE_TRRIGER_OBJECT

                if False == XMLDoc.GetTextWithAttributeName(pChildNode, "index", acReadBuffer, dREAD_BUFFER_SIZE):
                    DBO_FAIL("Not exist keyward : " << "index of table type" << " of node index : " << iNodeIndex)
                    continue
                else:
                    pTHEME_BGM.uiTblidx = atol(acReadBuffer)
        else:
            DBO_FAIL("Not exist keyward : " << "table" << " of node index : " << iNodeIndex)
            NTL_DELETE(pTHEME_BGM)
            continue

        # 사운드
        pNode.selectNodes(L"sound", pChildNodeList)
        if pChildNodeList:
            listLenNode = 0
            acReadBuffer = ""

            pChildNodeList.get_length(listLenNode)

            for i in range(0, listLenNode):
                pChildNode = None
                pChildNodeList.get_item(i, pChildNode)

                if not pChildNode:
                    continue

                if False == XMLDoc.GetTextWithAttributeName(pChildNode, "file", acReadBuffer, dREAD_BUFFER_SIZE):
                    DBO_FAIL("Not exist keyward : " << "sound file" << " of node index : " << iNodeIndex)
                    continue

            pTHEME_BGM.strFileName = acReadBuffer
        else:
            DBO_FAIL("Not exist keyward : " << "sound" << " of node index : " << iNodeIndex)
            NTL_DELETE(pTHEME_BGM)
            continue

        # 범위
        pNode.selectNodes(L"range", pChildNodeList)
        if pChildNodeList:
            listLenNode = 0
            acReadBuffer = ""

            pChildNodeList.get_length(listLenNode)

            for i in range(0, listLenNode):
                pChildNode = None
                pChildNodeList.get_item(i, pChildNode)

                if not pChildNode:
                    continue

                if False == XMLDoc.GetTextWithAttributeName(pChildNode, "value", acReadBuffer, dREAD_BUFFER_SIZE):
                    DBO_FAIL("Not exist keyward : " << "range value" << " of node index : " << iNodeIndex)
                    continue

            pTHEME_BGM.fValidRange = atof(acReadBuffer)
        else:
            DBO_FAIL("Not exist keyward : " << "range" << " of node index : " << iNodeIndex)
            NTL_DELETE(pTHEME_BGM)
            continue

        # 반복여부
        pNode.selectNodes(L"loop", pChildNodeList)
        if pChildNodeList:
            listLenNode = 0
            acReadBuffer = ""

            pChildNodeList.get_length(listLenNode)

            for i in range(0, listLenNode):
                pChildNode = None
                pChildNodeList.get_item(i, pChildNode)

                if not pChildNode:
                    continue

                if False == XMLDoc.GetTextWithAttributeName(pChildNode, "value", acReadBuffer, dREAD_BUFFER_SIZE):
                    DBO_FAIL("Not exist keyward : " << "loop value" << " of node index : " << iNodeIndex)
                    continue

            pTHEME_BGM.bLoop = B2b(atoi(acReadBuffer))
        else:
            DBO_FAIL("Not exist keyward : " << "range" << " of node index : " << iNodeIndex)
            NTL_DELETE(pTHEME_BGM)
            continue

        if INVALID_WORLD_TYPE <= pTHEME_BGM.eWorldType or NUM_TABLE_TYPE <= pTHEME_BGM.eTableType or INVALID_TBLIDX == pTHEME_BGM.uiTblidx or -1. == pTHEME_BGM.fValidRange:
            NTL_DELETE(pTHEME_BGM)
            continue

        rMAP_THEME_BGM = m_mapTHEME_BGM_List[pTHEME_BGM.eWorldType]
        rMAP_THEME_BGM[pTHEME_BGM.uiTblidx] = pTHEME_BGM

def HandleEvents(self, pMsg) -> "VOID":
    NTL_FUNCTION("CNtlThemeBGM::HandleEvents")

    if pMsg.Id == g_EventChangeWorldConceptState:
        pEvent = SNtlEventWorldConceptState( pMsg.pData )

        # Theme BGM의 월드 타입을 결정하기 위해
        if GetNtlWorldConcept().IsGrade(WORLD_CONCEPT_FIRST_GRADE, pEvent.eWorldConcept):
            if pEvent.uiState == WORLD_STATE_EXIT:
                m_eCurWorldType = WORLD_MAIN_WORLD
            elif pEvent.uiState == WORLD_STATE_ENTER:
                match pEvent.eWorldConcept:
                    case WORLD_PLAY_PARTY_DUNGEON:
                        m_eCurWorldType = WORLD_PARTY_DUNGEON
                        break
                    case _:
                        if GetNtlWorldConcept().IsGrade(WORLD_CONCEPT_FIRST_GRADE, pEvent.eWorldConcept):
                            m_eCurWorldType = INVALID_WORLD_TYPE

                        break

    elif pMsg.Id == g_EventSobCreate:
        pEvent = SNtlEventSobBaseCreate( pMsg.pData )

        if SLCLASS_NPC == pEvent.uiClassId:
            pNPCCreateEvent = SNtlEventSobNpcCreate( pEvent )
            RegisterLiveSobject(pEvent.hSerialId, pNPCCreateEvent.pNpcBrief.tblidx)
        elif SLCLASS_MONSTER == pEvent.uiClassId:
            pMobCreateEvent = SNtlEventSobMonsterCreate( pEvent )
            RegisterLiveSobject(pEvent.hSerialId, pMobCreateEvent.pMobBrief.tblidx)
        elif SLCLASS_TRIGGER_OBJECT == pEvent.uiClassId:
            pTriggerCreateEvent = SNtlEventSobTriggerObjectCreate( pEvent )
            RegisterLiveSobject(pEvent.hSerialId, pTriggerCreateEvent.uiTriggerObjectTblid)
    elif pMsg.Id == g_EventSobDelete:
        pEvent = SNtlEventSobDelete( pMsg.pData )
        UnregiLiveSobject(pEvent.hSerialId)

    NTL_RETURNVOID()

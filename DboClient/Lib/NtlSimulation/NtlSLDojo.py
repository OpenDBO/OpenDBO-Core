# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLDojo.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLDojo.cpp` (445 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSLDojo import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION("CNtlDojo::Create")

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    if not pAvatarInfo:
        NTL_RETURN(False)

    for i in range(0, pAvatarInfo.byDojoBriefCount):
        CreateDojo( &(pAvatarInfo.sDojoBrief[i]) )

    for i in range(0, NUM_SCRAMBLE_TEAM):
        m_pScrambleTeam[i] = None

    ClearScrambleInfo()

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlDojo::Destroy")

    it = m_mapDojo.begin()
    while True:  # was: for(; it != m_mapDojo.end() ; ++it)  TODO(snake): figure out what this loop does
        pDOJO_INFO = it.second
        NTL_DELETE(pDOJO_INFO)
    m_mapDojo.clear()

    ClearScrambleInfo()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> None:
    m_ScrambleInfo.fLeftTime -= fElapsed

    if 0. > m_ScrambleInfo.fLeftTime:
        m_ScrambleInfo.fLeftTime = 0.

def CreateDojo(self, pDBO_DOJO_BRIEF) -> "sDOJO_INFO":
    if not pDBO_DOJO_BRIEF:
        DBO_FAIL("Null sDBO_DOJO_BRIEF pointer")
        return None

    pDOJO_INFO = NTL_NEW sDOJO_INFO

    pDOJO_INFO.uiDojoTableIndex = pDBO_DOJO_BRIEF.dojoTblidx
    pDOJO_INFO.guildID = pDBO_DOJO_BRIEF.guildId
    pDOJO_INFO.byLevel = pDBO_DOJO_BRIEF.byLevel
    pDOJO_INFO.tGuildMark = pDBO_DOJO_BRIEF.sMark

    m_mapDojo[pDOJO_INFO.uiDojoTableIndex] = pDOJO_INFO

    return pDOJO_INFO

def ClearDojo(self, uiDojoTableIndex) -> None:
    it = m_mapDojo.find(uiDojoTableIndex)
    if it == m_mapDojo.end():
        return

    pDOJO_INFO = it.second
    NTL_DELETE(pDOJO_INFO)
    m_mapDojo.erase(it)

def ClearScrambleInfo(self) -> None:
    for i in range(0, NUM_SCRAMBLE_TEAM):
        NTL_DELETE(m_pScrambleTeam[i])

    m_ScrambleInfo.eDojoState = eDBO_DOJO_STATUS_NORMAL
    m_ScrambleInfo.eAvatarTeam = INVALID_SCRAMBLE_TEAM
    m_ScrambleInfo.uiScrambleDojoTableIndex = INVALID_TBLIDX
    m_ScrambleInfo.byTeleportProposalIndex = TELEPORT_TYPE_INVALID
    m_ScrambleInfo.fLeftTime = 0.

    it_ScrambleSeal = m_ScrambleInfo.mapScrambleSeal.begin()
    while True:  # was: for(; it_ScrambleSeal != m_ScrambleInfo.mapScrambleSeal.end() ; ++it_ScrambleSeal)  TODO(snake): figure out what this loop does
        pSCRAMBLE_SEAL_INFO = it_ScrambleSeal.second
        NTL_DELETE(pSCRAMBLE_SEAL_INFO)
    m_ScrambleInfo.mapScrambleSeal.clear()

def GetDojoInfo(self, uiDojoTableIndex) -> "sDOJO_INFO":
    it = m_mapDojo.find(uiDojoTableIndex)
    if it == m_mapDojo.end():
        return None

    return it.second

def GetDojoInfo_fromGuildID(self, guildID) -> "sDOJO_INFO":
    it = m_mapDojo.begin()
    while True:  # was: for(; it != m_mapDojo.end() ; ++it)  TODO(snake): figure out what this loop does
        pDOJO_INFO = it.second
        if pDOJO_INFO.guildID == guildID:
            return pDOJO_INFO

    return None

def GetTeam(self, eTeam) -> "sSCRAMBLE_TEAM":
    if False == Logic_IsUsableIndex(eTeam, NUM_SCRAMBLE_TEAM):
        DBO_FAIL("Invalid index")
        return None

    return m_pScrambleTeam[eTeam]

def GetScramble(self) -> "sSCRAMBLE_INFO":
    return &m_ScrambleInfo

def HandleEvents(self, msg) -> None:
    NTL_FUNCTION("CNtlDojo::HandleEvents")

    if msg.Id == g_EventDojo:
        pEvent = SNtlEventDojo( msg.pData )

        match pEvent.byDojoEvent:
            case DOJO_EVENT_DOJO_INFO:
                pDBO_DOJO_BRIEF = sDBO_DOJO_BRIEF( pEvent.pExData )

                pDOJO_INFO = GetDojoInfo(pDBO_DOJO_BRIEF.dojoTblidx)
                if not pDOJO_INFO:
                    pDOJO_INFO = CreateDojo(pDBO_DOJO_BRIEF)

                    if not pDOJO_INFO:
                        DBO_FAIL("Fail create dojo info")
                        NTL_RETURNVOID()
                else:
                    pDOJO_INFO.guildID = pDBO_DOJO_BRIEF.guildId
                    pDOJO_INFO.byLevel = pDBO_DOJO_BRIEF.byLevel
                    pDOJO_INFO.tGuildMark = pDBO_DOJO_BRIEF.sMark

                CNtlSLEventGenerator.DojoEventNotify(DOJO_EVENT_DOJO_INFO, pDBO_DOJO_BRIEF.dojoTblidx)
                break
            case DOJO_EVENT_LOST_DOJO:
                pDOJO_INFO = GetDojoInfo(pEvent.uiParam)
                if not pDOJO_INFO:
                    DBO_FAIL("Not exist dojo info of guild ID : " << pEvent.uiParam)
                    NTL_RETURNVOID()

                CNtlSLEventGenerator.DojoEventNotify(DOJO_EVENT_LOST_DOJO, pEvent.uiParam)
                ClearDojo(pEvent.uiParam)
                break
            case DOJO_EVENT_CHANGE_LEVEL:
                pDOJO_INFO = GetDojoInfo(pEvent.uiParam)
                if not pDOJO_INFO:
                    DBO_FAIL("Not exist dojo info of dojo index : " << pEvent.uiParam)
                    NTL_RETURNVOID()

                pDOJO_INFO.byLevel = *pEvent.pExData

                CNtlSLEventGenerator.DojoEventNotify(DOJO_EVENT_CHANGE_LEVEL, pEvent.uiParam, pEvent.pExData)
                break
            case DOJO_EVENT_SCRAMBLE_SCORE:
                if pEvent.uiParam != m_ScrambleInfo.uiScrambleDojoTableIndex:
                    break

                pDOJO_SCRAMBLE_POINT = pEvent.pExData

                # 공격팀 정보
                m_pScrambleTeam[SCRAMBLE_TEAM_OFFENCE].byPlayerCount = pDOJO_SCRAMBLE_POINT.byAttCount
                m_pScrambleTeam[SCRAMBLE_TEAM_OFFENCE].bySealCount = pDOJO_SCRAMBLE_POINT.byAttSealCount
                m_pScrambleTeam[SCRAMBLE_TEAM_OFFENCE].uiScore = pDOJO_SCRAMBLE_POINT.dwAttCharge
                m_pScrambleTeam[SCRAMBLE_TEAM_OFFENCE].uiTotalPoint = pDOJO_SCRAMBLE_POINT.dwAttPoint

                # 방어팀 정보
                m_pScrambleTeam[SCRAMBLE_TEAM_DEFENCE].byPlayerCount = pDOJO_SCRAMBLE_POINT.byDefCount
                m_pScrambleTeam[SCRAMBLE_TEAM_DEFENCE].bySealCount = pDOJO_SCRAMBLE_POINT.byDefSealCount
                m_pScrambleTeam[SCRAMBLE_TEAM_DEFENCE].uiScore = pDOJO_SCRAMBLE_POINT.dwDefCharge
                m_pScrambleTeam[SCRAMBLE_TEAM_DEFENCE].uiTotalPoint = pDOJO_SCRAMBLE_POINT.dwDefPoint

                CNtlSLEventGenerator.DojoEventNotify(DOJO_EVENT_SCRAMBLE_SCORE, pEvent.uiParam, pEvent.pExData, pEvent.pExData2)
                break
            case DOJO_EVENT_SCRAMBLE_TELEPORT_PROPOSAL:
                m_ScrambleInfo.byTeleportProposalIndex = pEvent.uiParam
                CNtlSLEventGenerator.DojoEventNotify(DOJO_EVENT_SCRAMBLE_TELEPORT_PROPOSAL, pEvent.uiParam, pEvent.pExData, pEvent.pExData2, pEvent.pExData3)
                break
            case DOJO_EVENT_SEAL_ATTACK_STATE:
                idxObject = pEvent.uiParam
                byState = *pEvent.pExData
                v2Loc = *pEvent.pExData2

                it_ScrambleSeal = m_ScrambleInfo.mapScrambleSeal.find(idxObject)
                if it_ScrambleSeal == m_ScrambleInfo.mapScrambleSeal.end():
                    pSCRAMBLE_SEAL_INFO = NTL_NEW sSCRAMBLE_SEAL_INFO

                    pSCRAMBLE_SEAL_INFO.eState = byState
                    pSCRAMBLE_SEAL_INFO.v2Pos.x = v2Loc.x
                    pSCRAMBLE_SEAL_INFO.v2Pos.y = v2Loc.z

                    m_ScrambleInfo.mapScrambleSeal[idxObject] = pSCRAMBLE_SEAL_INFO
                else:
                    pSCRAMBLE_SEAL_INFO = it_ScrambleSeal.second
                    pSCRAMBLE_SEAL_INFO.eState = byState

                CNtlSLEventGenerator.DojoEventNotify(DOJO_EVENT_SEAL_ATTACK_STATE, pEvent.uiParam, pEvent.pExData, pEvent.pExData2, pEvent.pExData3)
                break
            case DOJO_EVENT_SCRAMBLE_CHANGE_SEAL_OWNER:
                uiDojoTblidx = pEvent.uiParam
                uiObjectTable = *pEvent.pExData
                guildID = *pEvent.pExData2
                pDOJO_INFO = GetDojoInfo( uiDojoTblidx )

                if not pDOJO_INFO:
                    DBO_FAIL("Not exist dojo info")
                    break

                if m_ScrambleInfo.uiScrambleDojoTableIndex != pDOJO_INFO.uiDojoTableIndex:
                    DBO_FAIL("It's not scramble dojo info : " << pDOJO_INFO.uiDojoTableIndex)
                    break

                it_ScrambleSeal = m_ScrambleInfo.mapScrambleSeal.find(uiObjectTable)
                if it_ScrambleSeal == m_ScrambleInfo.mapScrambleSeal.end():
                    break

                pSCRAMBLE_SEAL_INFO = it_ScrambleSeal.second
                pSCRAMBLE_SEAL_INFO.eState = TOBJECT_STATE_TYPE_C_NO_TEAM

                pSCRAMBLE_TEAM = GetTeam(SCRAMBLE_TEAM_OFFENCE)
                if pSCRAMBLE_TEAM and guildID == pSCRAMBLE_TEAM.guildID:
                    pSCRAMBLE_SEAL_INFO.eState = TOBJECT_STATE_TYPE_C_ATTACK_TEAM
                else:
                    pSCRAMBLE_TEAM = GetTeam(SCRAMBLE_TEAM_DEFENCE)
                    if pSCRAMBLE_TEAM and guildID == pSCRAMBLE_TEAM.guildID:
                        pSCRAMBLE_SEAL_INFO.eState = TOBJECT_STATE_TYPE_C_DEFENCE_TEAM

                CNtlSLEventGenerator.DojoEventNotify(DOJO_EVENT_SCRAMBLE_CHANGE_SEAL_OWNER, pEvent.uiParam, pEvent.pExData, pEvent.pExData2, pEvent.pExData3)
                break
            case _:
                CNtlSLEventGenerator.DojoEventNotify(pEvent.byDojoEvent, pEvent.uiParam, pEvent.pExData, pEvent.pExData2, pEvent.pExData3)
                break
    elif msg.Id == g_EventDojoState:
        pEvent = SNtlEventDojoMessage( msg.pData )

        bClearScrambleInfo = False

        if m_ScrambleInfo.uiScrambleDojoTableIndex == pEvent.uiDojoTableIndex:
            if eDBO_DOJO_STATUS_NORMAL != m_ScrambleInfo.eDojoState:
                if eDBO_DOJO_STATUS_NORMAL == pEvent.byDojoState:
                    bClearScrambleInfo = True

            m_ScrambleInfo.eDojoState = pEvent.byDojoState
            m_ScrambleInfo.fLeftTime = (pEvent.ui64time - GetNtlSLGlobal().GetServerTime())


        CNtlSLEventGenerator.DojoStateNotify(pEvent.uiDojoTableIndex, pEvent.byDojoState, pEvent.ui64time)


        if bClearScrambleInfo:
            ClearScrambleInfo()

            # 쟁탈전에 이겨서 쟁탈전이 끝나도 도장에 남아있는 유파원들을 위해서
            if GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_DOJO_SCRAMBLE):
                GetNtlWorldConcept().DeleteGradeWorldPlayConcept(WORLD_CONCEPT_FIRST_GRADE)
    elif msg.Id == g_EventScrambleDefaultInfo:
        pEvent = SNtlEventScrambleDefaultInfo( msg.pData )

        if m_pScrambleTeam[SCRAMBLE_TEAM_OFFENCE] or m_pScrambleTeam[SCRAMBLE_TEAM_DEFENCE]:
            DBO_FAIL("Already exist scramble default team infomation")
            NTL_RETURNVOID()

        pDOJO_INFO = GetDojoInfo(pEvent.uiDojoTableIndex)
        if not pDOJO_INFO:
            DBO_FAIL("Not exist dojo info of guild ID : " << pEvent.uiDojoTableIndex)
            NTL_RETURNVOID()

        pAvatar = GetNtlSLGlobal().GetSobAvatar()
        if not pAvatar:
            DBO_FAIL("Not exist sob avatar instance")
            NTL_RETURNVOID()

        pGuild = pAvatar.GetGuild()


        # 도장 쟁탈전을 진행하는 해당 도장의 테이블 인덱스
        m_ScrambleInfo.uiScrambleDojoTableIndex = pEvent.uiDojoTableIndex

        if pGuild.GetGuildID() == pEvent.uiOffenceGuildID:
            m_ScrambleInfo.eAvatarTeam = SCRAMBLE_TEAM_OFFENCE
        else:
            m_ScrambleInfo.eAvatarTeam = SCRAMBLE_TEAM_DEFENCE


        # 공격팀 정보
        m_pScrambleTeam[SCRAMBLE_TEAM_OFFENCE] = NTL_NEW sSCRAMBLE_TEAM

        m_pScrambleTeam[SCRAMBLE_TEAM_OFFENCE].guildID = pEvent.uiOffenceGuildID
        m_pScrambleTeam[SCRAMBLE_TEAM_OFFENCE].byPlayerCount = 0
        m_pScrambleTeam[SCRAMBLE_TEAM_OFFENCE].bySealCount = 0
        m_pScrambleTeam[SCRAMBLE_TEAM_OFFENCE].uiScore = 0
        m_pScrambleTeam[SCRAMBLE_TEAM_OFFENCE].uiTotalPoint = 0

        swprintf_s(m_pScrambleTeam[SCRAMBLE_TEAM_OFFENCE].awcGuildName, NTL_MAX_SIZE_GUILD_NAME + 1, L"%s", pEvent.pwcOffenceGuildName)


        pDBO_GUILD_MARK = pEvent.pOffenceGuildEmblem

        m_pScrambleTeam[SCRAMBLE_TEAM_OFFENCE].tEmblemFactor.byTypeA = pDBO_GUILD_MARK.byMarkMain
        m_pScrambleTeam[SCRAMBLE_TEAM_OFFENCE].tEmblemFactor.byTypeB = pDBO_GUILD_MARK.byMarkInLine
        m_pScrambleTeam[SCRAMBLE_TEAM_OFFENCE].tEmblemFactor.byTypeC = pDBO_GUILD_MARK.byMarkOutLine
        m_pScrambleTeam[SCRAMBLE_TEAM_OFFENCE].tEmblemFactor.byTypeAColor = pDBO_GUILD_MARK.byMarkMainColor
        m_pScrambleTeam[SCRAMBLE_TEAM_OFFENCE].tEmblemFactor.byTypeBColor = pDBO_GUILD_MARK.byMarkInColor
        m_pScrambleTeam[SCRAMBLE_TEAM_OFFENCE].tEmblemFactor.byTypeCColor = pDBO_GUILD_MARK.byMarkOutColor



        # 방어팀 정보
        m_pScrambleTeam[SCRAMBLE_TEAM_DEFENCE] = NTL_NEW sSCRAMBLE_TEAM

        m_pScrambleTeam[SCRAMBLE_TEAM_DEFENCE].guildID = pEvent.uiDefenceGuildID
        m_pScrambleTeam[SCRAMBLE_TEAM_DEFENCE].byPlayerCount = 0
        m_pScrambleTeam[SCRAMBLE_TEAM_DEFENCE].bySealCount = 0
        m_pScrambleTeam[SCRAMBLE_TEAM_DEFENCE].uiScore = 0
        m_pScrambleTeam[SCRAMBLE_TEAM_DEFENCE].uiTotalPoint = 0

        swprintf_s(m_pScrambleTeam[SCRAMBLE_TEAM_DEFENCE].awcGuildName, NTL_MAX_SIZE_GUILD_NAME + 1, L"%s", pEvent.pwcDefenceGuildName)


        pDBO_GUILD_MARK = pEvent.pDefenceGuildEmblem

        m_pScrambleTeam[SCRAMBLE_TEAM_DEFENCE].tEmblemFactor.byTypeA = pDBO_GUILD_MARK.byMarkMain
        m_pScrambleTeam[SCRAMBLE_TEAM_DEFENCE].tEmblemFactor.byTypeB = pDBO_GUILD_MARK.byMarkInLine
        m_pScrambleTeam[SCRAMBLE_TEAM_DEFENCE].tEmblemFactor.byTypeC = pDBO_GUILD_MARK.byMarkOutLine
        m_pScrambleTeam[SCRAMBLE_TEAM_DEFENCE].tEmblemFactor.byTypeAColor = pDBO_GUILD_MARK.byMarkMainColor
        m_pScrambleTeam[SCRAMBLE_TEAM_DEFENCE].tEmblemFactor.byTypeBColor = pDBO_GUILD_MARK.byMarkInColor
        m_pScrambleTeam[SCRAMBLE_TEAM_DEFENCE].tEmblemFactor.byTypeCColor = pDBO_GUILD_MARK.byMarkOutColor


        CNtlSLEventGenerator.ScrambleDefaultInfoNotify(pEvent.uiDojoTableIndex, pEvent.uiDefenceGuildID, pEvent.uiOffenceGuildID, pEvent.pwcDefenceGuildName,pEvent.pwcOffenceGuildName, pEvent.pDefenceGuildEmblem,pEvent.pOffenceGuildEmblem)

    NTL_RETURNVOID()

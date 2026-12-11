# -*- coding: utf-8 -*-
"""
DboClient/Client/LoadingScene/GameLoadingScene.py

Python module, lovingly hand-ported from `DboClient/Client/LoadingScene/GameLoadingScene.cpp` (1038 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from GameLoadingScene import *  # noqa: F403 (it is fine)

# shared
from TableContainer import *  # noqa: F403 (it is fine)
from TimeQuestTable import *  # noqa: F403 (it is fine)
from NtlSLLuaGlue import *  # noqa: F403 (it is fine)
from DirectionLinkTable import *  # noqa: F403 (it is fine)
from WorldTable import *  # noqa: F403 (it is fine)
from DungeonTable import *  # noqa: F403 (it is fine)

# framework
from NtlTimer import *  # noqa: F403 (it is fine)

# sound
from NtlSoundManager import *  # noqa: F403 (it is fine)
from NtlSoundEventGenerator import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)
from NtlPLEntityBlend import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlWorldConceptTMQ import *  # noqa: F403 (it is fine)
from NtlWorldConceptTutorial import *  # noqa: F403 (it is fine)
from InputHandler import *  # noqa: F403 (it is fine)
from NtlLuaState import *  # noqa: F403 (it is fine)
from NtlDTCinematicManager import *  # noqa: F403 (it is fine)

# dbo
from SurfaceGui import *  # noqa: F403 (it is fine)
from DboDef import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from LoadingGui import *  # noqa: F403 (it is fine)
from DialogPriority import *  # noqa: F403 (it is fine)


def __init__(self, bLoadResource=True*/):
    m_eState = CHAR_TELEPORT_NONE
    m_fTime = 0.0
    m_bFinish = False

    if bLoadResource:
        m_pLoadingGui = NTL_NEW CLoadingGui("LoadingGui")
        if not m_pLoadingGui.Create():
            m_pLoadingGui.Destroy()
            NTL_DELETE(m_pLoadingGui)

        m_pLoadingGui.Load_LoadingPage(LOADING_PAGE_FIRST_STEP)


        m_pAlphaBlend = NTL_NEW CNtlPLEntityAlphaWeightBlend
        m_pAlphaBlend.SetWeight(1.0, 0.0, 0.15, 0.15, False)
    else:
        m_pLoadingGui = None
        m_pAlphaBlend = None

def __del__(self):
    if m_pAlphaBlend:
        NTL_DELETE(m_pAlphaBlend)

    if m_pLoadingGui:
        m_pLoadingGui.Destroy()
        NTL_DELETE(m_pLoadingGui)


def Update(self, fElapsed) -> None:
    if m_bFinish:
        return

    if m_pLoadingGui:
        m_pLoadingGui.Update(fElapsed)

    m_fTime += fElapsed

    if m_eState == CHAR_TELEPORT_FINISH:
        if m_pAlphaBlend:
            m_pAlphaBlend.Update(fElapsed)
            byAlpha = ( 255.0 * m_pAlphaBlend.GetWeight() )

            if m_pLoadingGui:
                m_pLoadingGui.SetAlpha(byAlpha)

            if m_pAlphaBlend.IsFinish():
                NTL_DELETE(m_pAlphaBlend)
                m_bFinish = True

                return

def Render(self) -> None:
    if m_pLoadingGui:
        m_pLoadingGui.Render()

def SetState(self, eState) -> None:
    CGameTeleportSceneNode.SetState(eState)

    if eState == CHAR_TELEPORT_FINISH:
        m_fTime = 0.0

def IsAvatarReadySend(self) -> "RwBool":
    if m_eState >= CHAR_TELEPORT_LOAD_END:
        return True

    return False

def IsFinish(self) -> "RwBool":
    return m_bFinish

#////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////

def __init__(self, bLoadResource=True*/):
    super().__init__()  # was a C++ initializer list: CGameNormalTeleportScene( bLoadResource )
    m_eSubState = ETLQTS_MAIN_RENDER
    m_byCounter = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    if not m_bFinish:
        if m_pLoadingGui:
            m_pLoadingGui.Update( fElapsed )

        m_fTime += fElapsed

        if m_eState == CHAR_TELEPORT_LOAD_END:
            m_byCounter += 1

            if m_pAlphaBlend and m_byCounter > 20:
                m_pAlphaBlend.Update( fElapsed )

                byAlpha = ( 255.0 * m_pAlphaBlend.GetWeight() )

                if m_pLoadingGui:
                    m_pLoadingGui.SetAlpha( byAlpha )

                if m_pAlphaBlend.IsFinish():
                    NTL_DELETE( m_pAlphaBlend )
                    m_bFinish = True
    else:
        UpdateSubState( fElapsed )

def Render(self) -> None:
    if not m_bFinish:
        CGameNormalTeleportScene.Render()

def IsAvatarReadySend(self) -> "RwBool":
    return m_bFinish

def IsFinish(self) -> "RwBool":
    return (m_eSubState == ETLQTS_CINEMATIC_FINISH) ? True : False

def SetState(self, eState) -> None:
    CGameNormalTeleportScene.SetState( eState )

    if CHAR_TELEPORT_FINISH == eState:
        SetSubState( ETLQTS_CINEMATIC_RENDER )

def SetSubState(self, eSubState) -> None:
    m_eSubState = eSubState

    if ETLQTS_CINEMATIC_RENDER == m_eSubState:
        if not LoadCinematic():
            SetSubState( ETLQTS_CINEMATIC_FINISH )

def LoadCinematic(self) -> "bool":
    pWorldInfo = Logic_GetActiveWorldInfo()

    if GAMERULE_TLQ != pWorldInfo.sRuleInfo.byRuleType:
        return False

    pWorldTblData = API_GetTableContainer().GetWorldTable().FindData( pWorldInfo.tblidx )

    if None == pWorldTblData:
        return False

    if pWorldTblData.byWorldRuleType != GAMERULE_TLQ:
        return False

    pDungeonData = API_GetTableContainer().GetDungeonTable().FindData( pWorldTblData.worldRuleTbldx )

    if None == pDungeonData:
        return False

    if INVALID_TBLIDX == pDungeonData.openCine:
        return False

    pLinkTbl = API_GetTableContainer().GetDirectionLinkTable()

    if None == pLinkTbl:
        return False

    pLinkTblData = sDIRECTION_LINK_TBLDAT( pLinkTbl.FindData( pDungeonData.openCine ) )

    if None == pLinkTblData:
        return False

    strFunc = pLinkTblData.szFunctionName
    strFunc += "()"

    pLuaState = GetLuaState()
    if not pLuaState.RunString( strFunc.c_str() ):
        return False

    return True

def UpdateSubState(self, fElapsed) -> None:
    match m_eSubState:
        case ETLQTS_MAIN_RENDER:
            SetSubState( ETLQTS_CINEMATIC_RENDER )
        break

        case ETLQTS_CINEMATIC_RENDER:
            if not CNtlDTCinematicManager.GetInstance().IsRunning():
                SetSubState( ETLQTS_CINEMATIC_FINISH )
        break

#////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_eState = CHAR_TELEPORT_NONE
    m_byResCount = 0
    m_byResState = ETMQTS_MAIN_RENDER
    m_bSceneMovieEnd = False
    m_byCinematicNextState = ETMQTS_CINEMATIC_FINISH
    m_bFinish = False

    m_pLoadingGui = None

    m_pLoadingGui = NTL_NEW CLoadingGui("LoadingGui")
    if not m_pLoadingGui.Create():
        m_pLoadingGui.Destroy()
        NTL_DELETE(m_pLoadingGui)

    m_pLoadingGui.Load_LoadingPage(LOADING_PAGE_FIRST_STEP)

    for i in range(0, NUM_CHANNEL_GROUP):
        if CHANNEL_GROUP_BGM == i:
            continue

        m_fSavedChannelGroupVolume[i] = GetSoundManager().GetGroupVolume(i)
        GetSoundManager().SetGroupVolume(i, 0.)

def __del__(self):
    for i in range(0, NUM_CHANNEL_GROUP):
        if CHANNEL_GROUP_BGM == i:
            continue

        GetSoundManager().SetGroupVolume(i, m_fSavedChannelGroupVolume[i])

    if m_pLoadingGui:
        m_pLoadingGui.Destroy()
        NTL_DELETE(m_pLoadingGui)

def LoadCinematic(self) -> "bool":
    pWorldInfo = Logic_GetActiveWorldInfo()
    if GAMERULE_TIMEQUEST != pWorldInfo.sRuleInfo.byRuleType:
        return False

    pTMQTblData = API_GetTableContainer().GetTimeQuestTable().FindData( pWorldInfo.sRuleInfo.sTimeQuestRuleInfo.timeQuestTblidx )

    if None == pTMQTblData:
        return False

    if INVALID_TBLIDX == pTMQTblData.openCine:
        return False

    pLinkTbl = API_GetTableContainer().GetDirectionLinkTable()

    if None == pLinkTbl:
        return False

    pLinkTblData = sDIRECTION_LINK_TBLDAT( pLinkTbl.FindData( pTMQTblData.openCine ) )

    if None == pLinkTblData:
        return False

    strFunc = pLinkTblData.szFunctionName
    strFunc += "()"

    pLuaState = GetLuaState()
    if not pLuaState.RunString( strFunc.c_str() ):
        return False

    return True

def Update(self, fElapsed) -> None:
    if m_bFinish:
        return

    if m_eState == CHAR_TELEPORT_FINISH:
        pWorldConcept = GetNtlWorldConcept().FindGradeExtController(WORLD_CONCEPT_FIRST_GRADE)

        if pWorldConcept.GetConceptType() == WORLD_PLAY_TIME_MACHINE:
            (pWorldConcept).SetTMQState_from_Cleint(WORLD_STATE_TMQ_TERRAIN_READY)
        elif pWorldConcept.GetConceptType() == WORLD_PLAY_TUTORIAL:
            (pWorldConcept).SetTMQState_from_Cleint(WORLD_STATE_TMQ_TERRAIN_READY)
        else:
            NTL_ASSERTFAIL( "CGameTMQTeleportScene::Update, Wrong world concept : " << pWorldConcept.GetConceptType() )

        m_bFinish = True

        return

    if m_pLoadingGui:
        m_pLoadingGui.Update(fElapsed)

    if m_byResState == ETMQTS_MAIN_RENDER:
        pass  # TODO(snake): port the rest of this
    elif m_byResState == ETMQTS_AFTER_RENDER:
        pass  # TODO(snake): port the rest of this
    elif m_byResState == ETMQTS_CINEMATIC_ENTER:
        m_byResCount += 1

        if m_byResCount > 20:
            m_byResCount = 0
            m_byResState = ETMQTS_CINEMATIC_RUN

            if m_pLoadingGui:
                m_pLoadingGui.Destroy()
                NTL_DELETE(m_pLoadingGui)
    elif m_byResState == ETMQTS_CINEMATIC_RUN:
        if not CNtlDTCinematicManager.GetInstance().IsRunning():
            m_byResState = ETMQTS_CINEMATIC_FINISH
    elif m_byResState == ETMQTS_CINEMATIC_FINISH:
        m_bSceneMovieEnd = True

def Render(self) -> None:
    if m_pLoadingGui:
        m_pLoadingGui.Render()

def SetState(self, eState) -> None:
    CGameTeleportSceneNode.SetState(eState)

    if eState == CHAR_TELEPORT_LOAD_END:
        if m_pLoadingGui:
            m_pLoadingGui.Load_LoadingPage(LOADING_PAGE_SECOND_STEP)

        m_byResState = ETMQTS_AFTER_RENDER

def IsAvatarReadySend(self) -> "RwBool":
    return m_bSceneMovieEnd

def IsFinish(self) -> "RwBool":
    return m_bFinish

def OnLoadingEvent(self, byMessage) -> None:
    if LOADING_EVENT_SECOND_MOVIE_END == byMessage:
        m_byResState = ETMQTS_CINEMATIC_ENTER
        m_byCinematicNextState = LoadCinematic() ? ETMQTS_CINEMATIC_RUN : ETMQTS_CINEMATIC_FINISH


#////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////

def __init__(self, bLoadResource=True*/):
    super().__init__()  # was a C++ initializer list: CGameNormalTeleportScene(bLoadResource)
    m_eSubState = ECCBDTS_MAIN_RENDER
    m_byCounter = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    if not m_bFinish:
        if m_pLoadingGui:
            m_pLoadingGui.Update(fElapsed)

        m_fTime += fElapsed

        if m_eState == CHAR_TELEPORT_LOAD_END:
            m_byCounter += 1

            if m_pAlphaBlend and m_byCounter > 20:
                m_pAlphaBlend.Update(fElapsed)

                byAlpha = (255.0 * m_pAlphaBlend.GetWeight())

                if m_pLoadingGui:
                    m_pLoadingGui.SetAlpha(byAlpha)

                if m_pAlphaBlend.IsFinish():
                    NTL_DELETE(m_pAlphaBlend)
                    m_bFinish = True
    else:
        UpdateSubState(fElapsed)

def Render(self) -> None:
    if not m_bFinish:
        CGameNormalTeleportScene.Render()

def IsAvatarReadySend(self) -> "RwBool":
    return m_bFinish

def IsFinish(self) -> "RwBool":
    return (m_eSubState == ECCBDTS_CINEMATIC_FINISH) ? True : False

def SetState(self, eState) -> None:
    CGameNormalTeleportScene.SetState(eState)

    if eState == CHAR_TELEPORT_LOAD_END:
        SetSubState(ECCBDTS_CINEMATIC_RENDER)

def SetSubState(self, eSubState) -> None:
    m_eSubState = eSubState

    if m_eSubState == ECCBDTS_CINEMATIC_RENDER:
        if not LoadCinematic():
            SetSubState(ECCBDTS_CINEMATIC_FINISH)

def LoadCinematic(self) -> "bool":
    pWorldInfo = Logic_GetActiveWorldInfo()
    if GAMERULE_CCBATTLEDUNGEON != pWorldInfo.sRuleInfo.byRuleType:
        return False

    pLinkTbl = API_GetTableContainer().GetDirectionLinkTable()

    if None == pLinkTbl:
        return False

    pLinkTblData = sDIRECTION_LINK_TBLDAT(pLinkTbl.FindData(1074))

    if None == pLinkTblData:
        return False

    strFunc = pLinkTblData.szFunctionName
    strFunc += "()"

    pLuaState = GetLuaState()
    if not pLuaState.RunString(strFunc.c_str()):
        return False

    return True

def UpdateSubState(self, fElapsed) -> None:
    match m_eSubState:
        case ECCBDTS_MAIN_RENDER:
            SetSubState(ECCBDTS_CINEMATIC_RENDER)
        break

        case ECCBDTS_CINEMATIC_RENDER:
            if not CNtlDTCinematicManager.GetInstance().IsRunning():
                SetSubState(ECCBDTS_CINEMATIC_FINISH)
        break



#////////////////////////////////////////////////////////////////////////
#
#	CGameTeleportScene
#
#////////////////////////////////////////////////////////////////////////


def __init__(self):
    GetSoundManager().SetProhibition( CHANNEL_GROUP_UI_SOUND, True )

def __init__(self, bWorldChange):
    GetSoundManager().SetProhibition( CHANNEL_GROUP_UI_SOUND, True )

    m_pSceneNode = None
    m_byWorldRuleType = Logic_GetActiveWorldRuleType()

    if bWorldChange:
        if m_byWorldRuleType == GAMERULE_TIMEQUEST:
            m_pSceneNode = NTL_NEW CGameTMQTeleportScene
        elif m_byWorldRuleType == GAMERULE_TLQ:
            m_pSceneNode = NTL_NEW CGameTLQTeleportScene
        elif m_byWorldRuleType == GAMERULE_CCBATTLEDUNGEON:
            m_pSceneNode = NTL_NEW CGameCCBDTeleportScene
        else:
            m_pSceneNode = NTL_NEW CGameNormalTeleportScene
    else:
        m_pSceneNode = NTL_NEW CGameNormalTeleportScene

def __del__(self):
    GetSoundManager().SetProhibition( CHANNEL_GROUP_UI_SOUND, False )

    if m_pSceneNode:
        NTL_DELETE(m_pSceneNode)


def Update(self, fElapsed) -> None:
    if m_pSceneNode:
        m_pSceneNode.Update(fElapsed)

def Render(self) -> None:
    if m_pSceneNode:
        m_pSceneNode.Render()

def IsAvatarReadySend(self) -> "RwBool":
    if m_pSceneNode:
        return m_pSceneNode.IsAvatarReadySend()

    return True

def IsFinish(self) -> "RwBool":
    if m_pSceneNode:
        return m_pSceneNode.IsFinish()

    return True

def SetState(self, eState) -> None:
    if m_pSceneNode:
        m_pSceneNode.SetState(eState)

def GetState(self) -> "ECharTeleportState":
    if m_pSceneNode:
        return m_pSceneNode.GetState()

    return CHAR_TELEPORT_NONE

def OnLoadingEvent(self, byMessage) -> None:
    m_pSceneNode.OnLoadingEvent(byMessage)





#////////////////////////////////////////////////////////////////////////
#
#	CGameLoadingScene
#
#////////////////////////////////////////////////////////////////////////


def __init__(self):
    GetNtlGuiManager().GetGuiManager().DisableInput(self)

    GetSoundManager().SetProhibition( CHANNEL_GROUP_UI_SOUND, True )

    m_eInnerOldState = EGAMELOADSTATE_NONE
    m_eInnerState = EGAMELOADSTATE_NONE

    m_bFirstEnter = False

    m_pLoadingGui = NTL_NEW CLoadingGui("LoadingGui")
    if not m_pLoadingGui.Create():
        m_pLoadingGui.Destroy()
        NTL_DELETE(m_pLoadingGui)

    SetInnerState( EGAMELOADSTATE_FIRST_STEP_PREPARE )


def __del__(self):
    GetSoundManager().SetProhibition( CHANNEL_GROUP_UI_SOUND, False )

    if m_pLoadingGui:
        m_pLoadingGui.Destroy()
        NTL_DELETE(m_pLoadingGui)

    GetNtlGuiManager().GetGuiManager().EnableInput(self)

    CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_END_MAIN_THEME)


    # 게임 로딩이 끝났을 때 로딩중 서버와의 연결이 끈겼다면 그에 대한 처리를 한다
    pConnectData = GetDboGlobal().GetConnectData()
    if pConnectData:
        if SConnectAtomic.SOCKET_STATE_DISCONNECT == pConnectData.sGameCon.byConnState:
            CDboEventGenerator.GameServerConnect(SERVER_CONNECT_TYPE_CONNENCT_DISCONNECT)


def SetFirstEnterMode(self, bFirstEnter) -> None:
    m_bFirstEnter = bFirstEnter


def Update(self, fElapsed) -> "RwBool":
    if IsFinish():
        return False

    m_pLoadingGui.Update(fElapsed)

    return True


def Render(self) -> None:
    if m_pLoadingGui:
        m_pLoadingGui.Render()


def IsFinish(self) -> "RwBool":
    return (EGAMELOADSTATE_FINISH == m_eInnerState) ? True : False


def GameLoadingFinished(self) -> None:
    GetNtlGuiManager().GetGuiManager().EnableInput(self)

    pWorldConcept = GetNtlWorldConcept().FindGradeExtController( WORLD_CONCEPT_FIRST_GRADE )

    if pWorldConcept:
        match pWorldConcept.GetConceptType():
            case WORLD_PLAY_TUTORIAL:
                SetInnerState( EGAMELOADSTATE_SECOND_STEP_PREPARE )
            break

            case _:
                SetInnerState( EGAMELOADSTATE_FINISH )
            break
    else:
        if m_bFirstEnter:
            SetInnerState( EGAMELOADSTATE_SECOND_STEP_PREPARE )
        else:
            SetInnerState( EGAMELOADSTATE_FINISH )


def SetInnerState(self, eInnerState) -> None:
    m_eInnerOldState = m_eInnerState
    m_eInnerState = eInnerState

    match eInnerState:
        case EGAMELOADSTATE_NONE:
            break

        case EGAMELOADSTATE_FIRST_STEP_PREPARE:
            for i in range(0, NUM_CHANNEL_GROUP):
                if CHANNEL_GROUP_BGM == i:
                    continue

                GetSoundManager().FadeOut(i, 0., dBGM_FADE_OUT_TIME)

            CInputHandler.GetInstance().SetActive( False )

            if m_pLoadingGui:
                m_pLoadingGui.Load_LoadingPage(LOADING_PAGE_FIRST_STEP)

            SetInnerState( EGAMELOADSTATE_FIRST_STEP )
        break

        case EGAMELOADSTATE_FIRST_STEP:
            pass  # TODO(snake): port the rest of this
        break

        case EGAMELOADSTATE_SECOND_STEP_PREPARE:
            if m_pLoadingGui:
                m_pLoadingGui.Load_LoadingPage(LOADING_PAGE_SECOND_STEP)

            SetInnerState( EGAMELOADSTATE_SECOND_STEP )
        break

        case EGAMELOADSTATE_SECOND_STEP:
            CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_PROLOG_THMEM_BGM_PLAY)
        break

        case EGAMELOADSTATE_THIRD_STEP_PREPARE:
            if m_pLoadingGui:
                m_pLoadingGui.Load_LoadingPage(LOADING_PAGE_THIRD_STEP)

            SetInnerState( EGAMELOADSTATE_THIRD_STEP )
        break

        case EGAMELOADSTATE_THIRD_STEP:
            pass  # TODO(snake): port the rest of this
        break

        case EGAMELOADSTATE_FINISH:
            for i in range(0, NUM_CHANNEL_GROUP):
                if CHANNEL_GROUP_BGM == i:
                    continue

                GetSoundManager().FadeIn(i, 1., dBGM_FADE_OUT_TIME)

            CInputHandler.GetInstance().SetActive( True )

            pWorldConcept = GetNtlWorldConcept().FindGradeExtController( WORLD_CONCEPT_FIRST_GRADE )

            if pWorldConcept:
                match pWorldConcept.GetConceptType():
                    case WORLD_PLAY_TIME_MACHINE:
                        (pWorldConcept).SetTMQState_from_Cleint(WORLD_STATE_TMQ_TERRAIN_READY)
                    break

                    case WORLD_PLAY_TUTORIAL:
                        (pWorldConcept).SetTMQState_from_Cleint(WORLD_STATE_TMQ_TERRAIN_READY)
                    break
        break

def OnLoadingEvent(self, byMessage) -> None:
    if LOADING_EVENT_SECOND_MOVIE_END == byMessage:
        pWorldConcept = GetNtlWorldConcept().FindGradeExtController( WORLD_CONCEPT_FIRST_GRADE )

        if pWorldConcept:
            match pWorldConcept.GetConceptType():
                case WORLD_PLAY_TUTORIAL:
                    SetInnerState( EGAMELOADSTATE_THIRD_STEP_PREPARE )
                break

                case _:
                    SetInnerState( EGAMELOADSTATE_FINISH )
                break
        else:
            SetInnerState( EGAMELOADSTATE_FINISH )
    elif LOADING_EVENT_THIRD_MOVIE_END == byMessage:
        SetInnerState( EGAMELOADSTATE_FINISH )

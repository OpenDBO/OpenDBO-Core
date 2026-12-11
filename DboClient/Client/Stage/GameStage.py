# -*- coding: utf-8 -*-
"""
DboClient/Client/Stage/GameStage.py

Python module, lovingly hand-ported from `DboClient/Client/Stage/GameStage.cpp` (1264 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from GameStage import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# shared
from WorldTable import *  # noqa: F403 (it is fine)

# sound
from NtlSoundManager import *  # noqa: F403 (it is fine)
from NtlSoundEventGenerator import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlPLPlayerName import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLDamageBox import *  # noqa: F403 (it is fine)
from NtlPostEffectCamera import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)
from NtlPLResource import *  # noqa: F403 (it is fine)
from NtlPLResourcePack import *  # noqa: F403 (it is fine)
from NtlPLSkySphere import *  # noqa: F403 (it is fine)
from NtlPLResourceScheduling import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobActorCtrlData import *  # noqa: F403 (it is fine)
from InputActionMap import *  # noqa: F403 (it is fine)
from NtlSLLuaGlue import *  # noqa: F403 (it is fine)
from NtlSLVisualDeclear import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlWorldConcept import *  # noqa: F403 (it is fine)
from DboTSCMain import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlDTCinematicManager import *  # noqa: F403 (it is fine)
from NtlSoundMoodManager import *  # noqa: F403 (it is fine)
from NtlStorageGroupScouter import *  # noqa: F403 (it is fine)
from NtlStorageGroupQuest import *  # noqa: F403 (it is fine)
from NtlStorageManager import *  # noqa: F403 (it is fine)

# Storage
from NtlStorageManager import *  # noqa: F403 (it is fine)

# dbo
from DboDef import *  # noqa: F403 (it is fine)
from GameGuiGroup import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboApplication import *  # noqa: F403 (it is fine)
from CursorManager import *  # noqa: F403 (it is fine)
from PacketProc import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from GameLoadingScene import *  # noqa: F403 (it is fine)
from GameLoadingThread import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from MiniMapGui import *  # noqa: F403 (it is fine)
from GameStageState import *  # noqa: F403 (it is fine)
from PetitionManager import *  # noqa: F403 (it is fine)
from MsgBoxManager import *  # noqa: F403 (it is fine)
from LobbyManager import *  # noqa: F403 (it is fine)

# discord
# #ifdef USE_DISCORD  (preprocessor? i barely know her)
from Discord import *  # noqa: F403 (it is fine)
from NtlDynamicShadows import *  # noqa: F403 (it is fine)
# #endif


def CallbackGuiInputBoxFocus(bGotFocus) -> None:
    if bGotFocus:
        GetInputActionMap().Reset()
        GetInputActionMap().SetActive(False)
    else:
        GetInputActionMap().SetActive(True)

def __init__(self, pStageName):
    super().__init__()  # was a C++ initializer list: CNtlStage(pStageName)
    m_pTSCMain = None
    m_pGuiGroup = None
    m_pWorldEntity = None
    m_pAvatar = None
    m_bWorldReady = False
    m_bAvatarReady = False
    m_bCharReadyCommunityServer = False
    m_bWorldChange = False

    m_pLoadingThread = None
    m_pLoadingScene = None
    m_pTeleportScene = None

    m_eUpdageType = EGUT_GAME_ENTER_LOADING
    m_bCheckResourceScheduling = True

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "bool":
    NTL_FUNCTION("CGameStage::Create" )

    # Dynamic sun shadows only run in the game world (never at login, lobby or character select).
    NtlDynamicShadowsSetInGame(True)

    Logic_LoadScouterOption()
    Logic_LoadQuestOption()
    Logic_LoadCharacterOption()

    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
        NTL_RETURN(False)

    pLOBBY_CHARACTER = pLobby.GetCharacter( pLobby.GetSelectedCharacterIndex() )
    if not pLOBBY_CHARACTER:
        DBO_FAIL("Not exist character of index : " << pLobby.GetSelectedCharacterIndex())
        NTL_RETURN(False)

    byRace = pLOBBY_CHARACTER.tSummary.byRace

    GetCursorManager().SetRace( byRace )
    GetCursorManager().InitGameCursor()

    PreMutiThreadLoading()


    # #ifdef USE_DISCORD

    charname = Ntl_WC2MB(pLOBBY_CHARACTER.tSummary.awchName)
    className = Ntl_WC2MB(Logic_GetClassName(pLOBBY_CHARACTER.tSummary.byClass))

    GetDiscordManager().SetHideName(GetNtlStorageManager().GetBoolData(dSTORAGE_CHARACTER_ETC_DISCORD_HIDE_NAME), False)
    GetDiscordManager().LoginChannel(pLobby.GetSelectedChannelIndex(), charname, pLOBBY_CHARACTER.tSummary.byLevel, className, pLOBBY_CHARACTER.tSummary.byClass)

    Ntl_CleanUpHeapString(charname)
    Ntl_CleanUpHeapString(className)

    # #endif


    NTL_RETURN(True)

def Destroy(self) -> None:
    GetSceneManager().SetSoundListener(None)

    CNtlPostEffectCamera.SetPostEffectFilters(POST_EFFECT_FILTER_NONE)

    NTL_FUNCTION("CGameStage::Destroy" )

    NtlDynamicShadowsSetInGame(False)

    if m_pStageState:
        NTL_DELETE(m_pStageState)

    GetPetitionManager().EndGMChatting()

    GetNtlWorldConcept().DeleteGradeWorldPlayConcept(WORLD_CONCEPT_FIRST_GRADE)
    GetNtlWorldConcept().DeleteGradeWorldPlayConcept(WORLD_CONCEPT_SECOND_GRADE)

    #GetNtlGuiManager()->RemoveAllUpdateFunc();
    #GetNtlGuiManager()->RemoveAllUpdateBeforeFunc();
    GetMsgBoxManager().DeleteAllMsgBoxExceptNetConnectBox()

    GetNtlResourceManager().SetLoadScheduling(False)
    GetNtlResourceManager().SetDeleteScheduling(False)
    SetLoadObjectSeamlessScheduling(False)

    # loading scene
    if m_pLoadingScene:
        NTL_DELETE(m_pLoadingScene)

    # teleport direct
    if m_pTeleportScene:
        NTL_DELETE(m_pTeleportScene)

    # 세이브 방식 변경 ( 저장 후 메모리 삭제 )
    Logic_SaveScouterOption()
    Logic_SaveQuestOption()
    Logic_SaveCharacterOption()

    pScouterGroup = GetNtlStorageManager().GetStorageGroup( eNTL_STORAGE_GROUP_SCOUTER )
    pScouterGroup.Clear()

    pQuestGroup = GetNtlStorageManager().GetStorageGroup( eNTL_STORAGE_GROUP_QUEST )
    pQuestGroup.Clear()

    # event unlink
    UnLinkMsg(g_EventUpdateTick)
    UnLinkMsg(g_EventWorldChange)
    UnLinkMsg(g_EventGameServerConnect)
    UnLinkMsg(g_EventDebug_for_Developer)
    UnLinkMsg(g_EventEndterWorld)
    UnLinkMsg(g_EventLoading)

    # charset release
    CNtlCharsetPrint.GetInstance().Release(m_hCharsetAvatarPos)
    CNtlCharsetPrint.GetInstance().Release(m_hCharsetAvatarDir)
    CNtlCharsetPrint.GetInstance().Release(m_hCharsetAvatarFightingMode)
    CNtlCharsetPrint.GetInstance().Release(m_hCharsetAvatarAirMode)
    CNtlCharsetPrint.GetInstance().Release(m_hCharsetAvatarMoveSpeed)
    CNtlCharsetPrint.GetInstance().Release(m_hCharsetAvatarAttackSpeed)
    CNtlCharsetPrint.GetInstance().Release(m_hCharsetAvatarState)

    CNtlCharsetPrint.GetInstance().Release(m_hCharsetFieldIdx)
    CNtlCharsetPrint.GetInstance().Release(m_hCharsetSectorIdx)
    CNtlCharsetPrint.GetInstance().Release(m_hCharsetAvatarAngle)
    CNtlCharsetPrint.GetInstance().Release(m_hCharsetPlayerCount)
    CNtlCharsetPrint.GetInstance().Release(m_hCharsetMonsterCount)

    CNtlCharsetPrint.GetInstance().Release(m_hCharsetTargetLoc)
    CNtlCharsetPrint.GetInstance().Release(m_hCharsetTargetDir)
    CNtlCharsetPrint.GetInstance().Release(m_hCharsetTargetMoveSpeed)
    CNtlCharsetPrint.GetInstance().Release(m_hCharsetTargetAttackSpeed)
    CNtlCharsetPrint.GetInstance().Release(m_hCharsetTargetState)
    CNtlCharsetPrint.GetInstance().Release(m_hCharsetFightingMode)
    CNtlCharsetPrint.GetInstance().Release(m_hCharsetAirMode)

    # unlink keyboard/mouse down
    CInputHandler.GetInstance().UnLinkKeyDown(m_hKeyboardDown)

    # 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쌕곤옙 占싯몌옙.
    pGameNetSender = CDboGlobal.GetInstance().GetGamePacketGenerator()
    pGameNetSender.SendGameLeaveReq()


    # trigger system main destory
    if m_pTSCMain:
        m_pTSCMain.Delete()
        NTL_DELETE(m_pTSCMain)

    # avatar controller
    m_AvatarController.Destroy()

    API_SLReset()

    API_SLResourceTerminate()


    # Destroy TextureCamera
    CMapItem.DestroyCamera()

    # world占쏙옙占쏙옙 camera remove
    if CNtlPLGlobal.m_pRpWorld:
        RpWorldRemoveCamera(CNtlPLGlobal.m_pRpWorld, CNtlPLGlobal.m_RwCamera)

    # woody1019;
    DeleteWorld()

    # gui destroy
    if m_pGuiGroup:
        m_pGuiGroup.Destroy()
        NTL_DELETE(m_pGuiGroup)

    UnLinkGuiInputBoxFocus()

    GetDboGlobal().Reset()

    GetCursorManager().InitLobbyCursor()

    NTL_RETURNVOID()

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventUpdateTick:
        fElapsed = *float(pMsg.pData)
        EventProcUpdateTick(fElapsed)
    elif pMsg.Id == g_EventWorldChange:
        pWorldChange = SNtlEventWorldChange( pMsg.pData )
        EventProcWorldChange(pWorldChange.bWorldChange)
    elif pMsg.Id == g_EventGameServerConnect:
        pConnect = SDboEventServerConnect( pMsg.pData )
        if pConnect.byConnectType == SERVER_CONNECT_TYPE_CONNENCT_DISCONNECT:
            GetAlarmManager().AlarmMessage( "DST_SERVER_DISCONNECT" )
    elif pMsg.Id == g_EventDebug_for_Developer:
        pEvent = sDboDeveloperData(pMsg.pData)

        if pEvent.uiType == DEVELOPER_RESET_GUI:
            ResetGui()
    elif pMsg.Id == g_EventEndterWorld:
        pWorldTable = API_GetTableContainer().GetWorldTable()
        pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
        pWorldTblData = sWORLD_TBLDAT( pWorldTable.FindData(pAvatarInfo.sWorldInfo.tblidx) )
        if None == pWorldTblData:
            DBO_FAIL("g_EventEndterWorld, invalid world table index : " << pAvatarInfo.sWorldInfo.tblidx )
            return

        GetNtlSoundMoodManager().Condition_EnterWorld(pWorldTblData)
    elif pMsg.Id == g_EventLoading:
        pEvent = SDboEventLoading(pMsg.pData)

        if m_pTeleportScene:
            m_pTeleportScene.OnLoadingEvent(pEvent.byMessage)

        if m_pLoadingScene:
            m_pLoadingScene.OnLoadingEvent(pEvent.byMessage)

def UpdateLoadingScene(self, fElapsed) -> None:
    if m_pLoadingScene:
        if not m_pLoadingScene.Update(fElapsed):
            NTL_DELETE(m_pLoadingScene)
            GetNtlGameCameraManager().EnableUpdateData(False)
            m_eUpdageType = EGUT_GAME_IDLE

def UpdateLoadingThread(self, fElapsed) -> "RwBool":
    # Multi-thread占쏙옙 占쏙옙占쏙옙占싹곤옙 占쏙옙占쏙옙 占십댐옙 占쏙옙占쏙옙
    if m_pLoadingThread == None:
        return False

    # Multi-thread loading 占싹뤄옙
    if m_pLoadingThread.GetLoadState() == CGameLoadingThread.eGAME_LOAD_STATE_LOADED:
        PostMutiThreadLoading()
        return True

    # Multi-thread loading 占쏙옙...

    GetSoundManager().Update(fElapsed)

    return False


def GetUpdateWorldPosition(self) -> "RwV3d":
    bAvatarCreate = IsAvatarCreate()
    vWorldUpdatePos: "RwV3d" = None

    if GetNtlSLGlobal().IsWorldUpdateAvaterPosition():
        pGameData = GetDboGlobal().GetGameData()
        if pGameData.bAvatarReCreate or not bAvatarCreate:
            pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
            CNtlMath.MathRwV3dAssign(vWorldUpdatePos, pAvatarInfo.sCharState.sCharStateBase.vCurLoc.x, pAvatarInfo.sCharState.sCharStateBase.vCurLoc.y, pAvatarInfo.sCharState.sCharStateBase.vCurLoc.z)
        else:
            vWorldUpdatePos = m_pAvatar.GetPosition()
    else:
        RwV3dAssign(vWorldUpdatePos, GetNtlGameCameraManager().GetCameraPos())

    return vWorldUpdatePos

def LoadingEndProc(self) -> None:
    # In case of not being able to position automatically, we will arrange the initial position once at the start of the game
    GetDialogManager().Locate_MovableDefaultPosition()

    # Place Gui at the specified location
    GetDialogManager().LocationDialogs(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())


    GetNtlResourceManager().SetLoadScheduling(True)

    SetLoadObjectSeamlessScheduling(True)
    SetLoadObjectSeamlessSchedulingOneTickTime(0.001)

    GetSceneManager().SetThreadLoad( False )
    GetSceneManager().SetWorldPVSActivation(True)

    CDboEventGenerator.EnterWorld()

    m_bAvatarReady = True

    # Apply options that will be applied after loading
    # GetNtlSLSerializeManager()->GetGameOpt()->ApplyGameAfterLoading();
    GetNtlStorageManager().ApplyStorageType( eNTL_STORAGE_ETC, eNTL_STORAGE_APPLY_ALL )
    GetNtlStorageManager().ApplyStorageType( eNTL_STORAGE_CHAT, eNTL_STORAGE_APPLY_ALL )
    GetNtlStorageManager().ApplyStorageType( eNTL_STORAGE_CHARACTER, eNTL_STORAGE_APPLY_ALL )
    GetNtlStorageManager().ApplyStorageType(eNTL_STORAGE_CHARACTER_SCOUTER, eNTL_STORAGE_APPLY_ALL)

def UpdateGameEnterLoadingSchedulingWorld(self, fElapsed) -> None:
    vWorldUpdatePos = GetUpdateWorldPosition()

    # woody1019
    UpdateWorld(vWorldUpdatePos)

    # The world and thread loading have not finished yet.
    if m_pLoadingThread or m_pWorldEntity == None:
        return

    # Was the world loaded?
    if not m_bWorldReady:
        if not m_pWorldEntity.GetWorldReady():
            return

        m_bWorldReady = True

    #If it is the first entry into the game, or if it is a teleport, it should be read after all the resources have been read.
    if m_bCheckResourceScheduling:
        if GetNtlResourceManager().IsEmptyLoadScheduling():
            m_bCheckResourceScheduling = False
            if not IsAvatarCreate():
                GetSceneManager().SetThreadLoad( False )
                AvatarCreate()

            # Accept network data.
            pGameNetSender = CDboGlobal.GetInstance().GetGamePacketGenerator()
            pGameNetSender.SendCharReadyForCommunityServerNfy()
            API_GetSLPacketGenerator().SendLoadingCompleteNfy()
            API_GetSLPacketGenerator().SendCharSpawnReady()

            CPacketProc.GetInstance().ActivePop(True)
            CNtlSLEventGenerator.CharReady()

    # avatar占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占십억옙占쏙옙占쏙옙?
    if not IsAvatarCreate():
        return

    # avatar占쏙옙 ready 占실억옙占승곤옙?
    if not m_bAvatarReady:
        if m_pAvatar.IsAvatarReady():
            if not m_bCheckResourceScheduling:
                if m_pLoadingScene:
                    m_pLoadingScene.GameLoadingFinished()

                LoadingEndProc()

def UpdateTeleportLoadingNoneScene(self, fElapsed) -> None:
    m_pTeleportScene.SetState(CHAR_TELEPORT_READY)

def UpdateTeleportLoadingReadyScene(self, fElapsed) -> None:
    vAvatarPos = m_pAvatar.GetPosition()

    # 占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙 占쌕쏙옙 占쏙옙占쏙옙.(update 占싼댐옙.)
    if m_bWorldChange:
        RwFrameListSetAutoUpdate(False)

        RpWorldRemoveCamera(CNtlPLGlobal.m_pRpWorld, CNtlPLGlobal.m_RwCamera)

        CNtlSLEventGenerator.CreateWorld(False)  # 占싱븝옙트 占쌩삼옙

        DeleteWorld()

        RwV3d vPos, vDir

        vPos.x = GetNtlSLGlobal().GetAvatarInfo().sCharState.sCharStateBase.vCurLoc.x
        vPos.y = GetNtlSLGlobal().GetAvatarInfo().sCharState.sCharStateBase.vCurLoc.y
        vPos.z = GetNtlSLGlobal().GetAvatarInfo().sCharState.sCharStateBase.vCurLoc.z

        vDir.x = GetNtlSLGlobal().GetAvatarInfo().sCharState.sCharStateBase.vCurDir.x
        vDir.y = GetNtlSLGlobal().GetAvatarInfo().sCharState.sCharStateBase.vCurDir.y
        vDir.z = GetNtlSLGlobal().GetAvatarInfo().sCharState.sCharStateBase.vCurDir.z

        if RwV3dNormalize( vDir, vDir ) < 0.0001:
            vDir = m_pAvatar.GetDirection()

        m_pAvatar.SetPosition( vPos )
        m_pAvatar.SetDirection( vDir )

        vAvatarPos = vPos

        CreateWorld(vAvatarPos)

        GetNtlGameCameraManager().ResetCamera()

        RpWorldAddCamera(CNtlPLGlobal.m_pRpWorld, CNtlPLGlobal.m_RwCamera)

        CNtlSLEventGenerator.CreateWorld(True)  # 占싱븝옙트 占쌩삼옙

        RwFrameListSetAutoUpdate(True)

        # world占쏙옙 占싼뱄옙 占쏙옙占쏙옙占쏙옙트 占싼댐옙.
        if m_pWorldEntity:
            #RwBool bEnable = GetLoadObjectSeamlessScheduling();

            #SetLoadObjectSeamlessScheduling( FALSE );

            m_pWorldEntity.SetPlayerPosition(vAvatarPos)
            m_pWorldEntity.Update(0.01)

            #SetLoadObjectSeamlessScheduling( bEnable );
    else:
        RwV3d vPos, vDir

        vPos.x = GetNtlSLGlobal().GetAvatarInfo().sCharState.sCharStateBase.vCurLoc.x
        vPos.y = GetNtlSLGlobal().GetAvatarInfo().sCharState.sCharStateBase.vCurLoc.y
        vPos.z = GetNtlSLGlobal().GetAvatarInfo().sCharState.sCharStateBase.vCurLoc.z

        vDir.x = GetNtlSLGlobal().GetAvatarInfo().sCharState.sCharStateBase.vCurDir.x
        vDir.y = GetNtlSLGlobal().GetAvatarInfo().sCharState.sCharStateBase.vCurDir.y
        vDir.z = GetNtlSLGlobal().GetAvatarInfo().sCharState.sCharStateBase.vCurDir.z

        if RwV3dNormalize( vDir, vDir ) < 0.0001:
            vDir = m_pAvatar.GetDirection()

        m_pAvatar.SetPosition( vPos )
        m_pAvatar.SetDirection( vDir )

        vAvatarPos = vPos

        GetNtlGameCameraManager().ResetCamera()

        # 占쏙옙占쏙옙 占쏙옙占쏙옙 teleport 占싼댐옙.
        if m_pWorldEntity:
            m_pWorldEntity.SetPortalPosition(vAvatarPos)

        # world占쏙옙 占싼뱄옙 占쏙옙占쏙옙占쏙옙트 占싼댐옙.
        if m_pWorldEntity:
            m_pWorldEntity.SetPlayerPosition(vAvatarPos)
            m_pWorldEntity.Update(0.01)

    m_pTeleportScene.SetState(CHAR_TELEPORT)

    vWorldUpdatePos = GetUpdateWorldPosition()
    UpdateWorld(vWorldUpdatePos)

def UpdateTeleportLoadingTeleportScene(self, fElapsed) -> None:
    vWorldUpdatePos = GetUpdateWorldPosition()
    UpdateWorld(vWorldUpdatePos)

    # world占쏙옙 loading 占실억옙占승곤옙?
    if not m_bWorldReady:
        if not m_pWorldEntity.GetWorldReady():
            return

        m_bWorldReady = True

    # ���ӿ� ó�� �����ϰų�, teleport�� ��쿡�� resource�� �� ���� ������ ó���Ѵ�.
    if m_bCheckResourceScheduling:
        if GetNtlResourceManager().IsEmptyLoadScheduling():
            m_bCheckResourceScheduling = False
            if not IsAvatarCreate():
                AvatarCreate()

            # avatar를 재생성해야 하는가?
            if IsAvatarReCreate():
                AvatarReCreate()

            # 占쏙옙트占쏙옙 占쏙옙占쏙옙占싶몌옙 占쌨아듸옙占싸댐옙.
            #			GetSceneManager()->SetThreadLoad( FALSE );
            m_pTeleportScene.SetState(CHAR_TELEPORT_LOAD_END)
            CPacketProc.GetInstance().ActivePop(True)
            CNtlSLEventGenerator.CharReady()

def UpdateTeleportLoadingLoadEndScene(self, fElapsed) -> None:
    vWorldUpdatePos = GetUpdateWorldPosition()
    UpdateWorld(vWorldUpdatePos)

    if m_pTeleportScene.IsAvatarReadySend():
        if m_bCharReadyCommunityServer:
            pGameNetSender = CDboGlobal.GetInstance().GetGamePacketGenerator()
            pGameNetSender.SendCharReadyForCommunityServerNfy()
            m_bCharReadyCommunityServer = False

        API_GetSLPacketGenerator().SendLoadingCompleteNfy()
        API_GetSLPacketGenerator().SendCharSpawnReady()
        m_pTeleportScene.SetState(CHAR_TELEPORT_SPAWN_READY)

def UpdateTeleportLoadingSpawnReadyScene(self, fElapsed) -> None:
    vWorldUpdatePos = GetUpdateWorldPosition()
    UpdateWorld(vWorldUpdatePos)

    # avatar占쏙옙 ready 占실억옙占승곤옙?
    if not m_bAvatarReady:
        if m_pAvatar.IsAvatarReady():
            if not m_bCheckResourceScheduling:
                LoadingEndProc()
                m_pTeleportScene.SetState(CHAR_TELEPORT_FINISH)

def UpdateTeleportLoadingLoadFinishScene(self, fElapsed) -> None:
    vWorldUpdatePos = GetUpdateWorldPosition()
    UpdateWorld(vWorldUpdatePos)

    m_pTeleportScene.Update(fElapsed)
    if m_pTeleportScene.IsFinish():
        SetLoadObjectSeamlessScheduling(True)
        SetLoadObjectSeamlessSchedulingOneTickTime(0.001)
        NTL_DELETE(m_pTeleportScene)
        GetNtlGameCameraManager().EnableUpdateData(False)
        m_eUpdageType = EGUT_GAME_IDLE

def UpdateDebugDisplay(self, fElapsed) -> None:
    if not IsAvatarCreate():
        return

    # debug infomation update
    if GetDboGlobal().IsDebugDisplay():
        byServerState = 0, byClientState = 0
        chClientState = ""
        vAvatarPos = m_pAvatar.GetPosition()
        vAvatarDir = m_pAvatar.GetDirection()
        bFightingMode = m_pAvatar.IsFightingMode()
        bAirMode = m_pAvatar.IsAirMode()
        fAvatarMoveSpeed = Logic_GetFrontRunSpeed(CNtlSobActor( m_pAvatar ))
        fAvatarAttackSpeed = Logic_GetAttackAnimSpeed(CNtlSobActor( m_pAvatar ))

        CNtlCharsetPrint.GetInstance().Format(m_hCharsetAvatarPos, "Avatar Pos : (%3.3f, %3.3f, %3.3f)", vAvatarPos.x, vAvatarPos.y, vAvatarPos.z)
        CNtlCharsetPrint.GetInstance().Format(m_hCharsetAvatarDir, "Avatar Dir : (%3.3f, %3.3f, %3.3f)", vAvatarDir.x, vAvatarDir.y, vAvatarDir.z)
        CNtlCharsetPrint.GetInstance().Format(m_hCharsetAvatarFightingMode, "Avatar Fighting Mode : (%d)", bFightingMode)
        CNtlCharsetPrint.GetInstance().Format(m_hCharsetAvatarAirMode, "Avatar Air Mode : (%d)", bAirMode)
        CNtlCharsetPrint.GetInstance().Format(m_hCharsetAvatarMoveSpeed, "Avatar Move Speed : (%f)", fAvatarMoveSpeed)
        CNtlCharsetPrint.GetInstance().Format(m_hCharsetAvatarAttackSpeed, "Avatar Attck Speed : (%f)", fAvatarAttackSpeed)
        CNtlSLEventGenerator.SobGetState(m_pAvatar.GetSerialID(), byServerState, byClientState, chClientState)

        pStateString = NtlGetCharStateString(byServerState)
        if pStateString:
            CNtlCharsetPrint.GetInstance().Format(m_hCharsetAvatarState, "Avatar Server State : (%d, %s), Avatar Client State : (%d, %s)", byServerState, pStateString, byClientState, chClientState)
        else:
            CNtlCharsetPrint.GetInstance().Format(m_hCharsetAvatarState, "Avatar Server State : (%d, NONE)", byServerState)

        CNtlCharsetPrint.GetInstance().Format(m_hCharsetFieldIdx, "Field Idx : (%d)", GetSceneManager().GetWorld().GetWorldFieldMgr().GetFieldIdx(vAvatarPos))
        CNtlCharsetPrint.GetInstance().Format(m_hCharsetSectorIdx, "Sector Idx : (%d)", GetSceneManager().GetWorld().GetWorldFieldMgr().GetSectorIdx(vAvatarPos))
        CNtlCharsetPrint.GetInstance().Format(m_hCharsetPlayerCount, "Player Count : (%u)", GetNtlSobManager().GetSobObjectCount(SLCLASS_PLAYER))
        CNtlCharsetPrint.GetInstance().Format(m_hCharsetMonsterCount, "Monster Count : (%u)", GetNtlSobManager().GetSobObjectCount(SLCLASS_MONSTER))

        hTargetSerial = Logic_GetAvatarTargetHandle()
        if hTargetSerial != INVALID_SERIAL_ID:
            pSobObj = GetNtlSobManager().GetSobObject(hTargetSerial)
            if pSobObj:
                chClientState = ""
                vTarPos = pSobObj.GetPosition()
                vTarDir = pSobObj.GetDirection()
                fTargetMoveSpeed = Logic_GetFrontRunSpeed(CNtlSobActor( pSobObj ))
                fTargetAttackSpeed = Logic_GetAttackAnimSpeed(CNtlSobActor( pSobObj ))

                vAvatar2DPos = m_pAvatar.GetPosition()
                vTar2DPos = pSobObj.GetPosition()
                CNtlMath.MathRwV3dAssign( vAvatar2DPos, vAvatar2DPos.x, 0.0, vAvatar2DPos.z )
                CNtlMath.MathRwV3dAssign( vTar2DPos, vTar2DPos.x, 0.0, vTar2DPos.z )

                v3DDist = vAvatarPos - vTarPos
                v2DDist = vAvatar2DPos - vTar2DPos

                CNtlCharsetPrint.GetInstance().Format(m_hCharsetTargetLoc, "Target Pos : (%3.3f, %3.3f, %3.3f), Target Range : (%3.1fm, 2D), (%3.1fm, 3D)", vTarPos.x, vTarPos.y, vTarPos.z, RwV3dLength(v2DDist), RwV3dLength(v3DDist))
                CNtlCharsetPrint.GetInstance().Format(m_hCharsetTargetDir, "Target Dir : (%3.3f, %3.3f, %3.3f)", vTarDir.x, vTarDir.y, vTarDir.z)
                CNtlCharsetPrint.GetInstance().Format(m_hCharsetTargetMoveSpeed, "Target Move Speed : %f", fTargetMoveSpeed)
                CNtlCharsetPrint.GetInstance().Format(m_hCharsetTargetAttackSpeed, "Target Attack Speed : %f", fTargetAttackSpeed)

                CNtlSLEventGenerator.SobGetState(pSobObj.GetSerialID(), byServerState, byClientState, chClientState)
                pStateString = NtlGetCharStateString(byServerState)
                if pStateString:
                    CNtlCharsetPrint.GetInstance().Format(m_hCharsetTargetState, "Target Server State : (%d, %s), Target Client State : (%d, %s)", byServerState, pStateString, byClientState, chClientState)
                else:
                    CNtlCharsetPrint.GetInstance().Format(m_hCharsetTargetState, "Target Server State : (%d, NONE)", byServerState)

                bFightingMode = False
                CNtlSLEventGenerator.SobGetFightingMode(pSobObj.GetSerialID(), bFightingMode)
                CNtlCharsetPrint.GetInstance().Format(m_hCharsetFightingMode, "Target FightingMode : (%d)", bFightingMode)

                bAirMode = False
                CNtlSLEventGenerator.SobGetAirMode(pSobObj.GetSerialID(), bAirMode)
                CNtlCharsetPrint.GetInstance().Format(m_hCharsetAirMode, "Target Air Mode : (%d)", bAirMode)

def UpdateGameEnterLoading(self, fElapsed) -> None:
    UpdateLoadingScene(fElapsed)

    if UpdateLoadingThread(fElapsed):
        return

    UpdateGameEnterLoadingSchedulingWorld(fElapsed)

def UpdateGameIdle(self, fElapsed) -> None:
    vWorldUpdatePos = GetUpdateWorldPosition()
    UpdateWorld(vWorldUpdatePos)

def UpdateGameTeleportLoading(self, fElapsed) -> None:
    if m_pTeleportScene == None:
        return

    m_pTeleportScene.Update(fElapsed)

    eState = m_pTeleportScene.GetState()

    if eState == CHAR_TELEPORT_NONE:
        UpdateTeleportLoadingNoneScene(fElapsed)
    elif eState == CHAR_TELEPORT_READY:
        UpdateTeleportLoadingReadyScene(fElapsed)
    elif eState == CHAR_TELEPORT:
        UpdateTeleportLoadingTeleportScene(fElapsed)
    elif eState == CHAR_TELEPORT_LOAD_END:
        UpdateTeleportLoadingLoadEndScene(fElapsed)
    elif eState == CHAR_TELEPORT_SPAWN_READY:
        UpdateTeleportLoadingSpawnReadyScene(fElapsed)
    else:
        UpdateTeleportLoadingLoadFinishScene(fElapsed)

def EventProcUpdateTick(self, fElapsed) -> None:
    m_pStageState.Update(fElapsed)

    if m_eUpdageType == EGUT_GAME_ENTER_LOADING:
        UpdateGameEnterLoading(fElapsed)
    elif m_eUpdageType == EGUT_GAME_TELEPORT_LOADING:
        UpdateGameTeleportLoading(fElapsed)
    else:
        UpdateGameIdle(fElapsed)

    # 占쏙옙황占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占십몌옙 占쏙옙占쏙옙占싼댐옙.
    UpdateSoundListener()

    # avatar占쏙옙 占쏙옙占쏙옙占실억옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙?
    if not IsAvatarCreate():
        return

    # avatar controller update
    m_AvatarController.Update(fElapsed)

    # world concept update
    GetNtlWorldConcept().Update(fElapsed)

    # Dialog Update
    GetDialogManager().Update(fElapsed)

    UpdateDebugDisplay(fElapsed)

def EventProcWorldChange(self, bWorldChange) -> None:
    # loading占쏙옙 占쏙옙占쏙옙占싼댐옙.

    m_pTeleportScene = NTL_NEW CGameTeleportScene(bWorldChange)

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

    RwV3d vPos, vDir
    CNtlMath.MathRwV3dAssign(vPos, pAvatarInfo.sCharState.sCharStateBase.vCurLoc.x, pAvatarInfo.sCharState.sCharStateBase.vCurLoc.y, pAvatarInfo.sCharState.sCharStateBase.vCurLoc.z)
    CNtlMath.MathRwV3dAssign(vDir, pAvatarInfo.sCharState.sCharStateBase.vCurDir.x, pAvatarInfo.sCharState.sCharStateBase.vCurDir.y, pAvatarInfo.sCharState.sCharStateBase.vCurDir.z)

    m_bWorldReady = False
    m_bAvatarReady = False
    m_bWorldChange = bWorldChange
    m_bCheckResourceScheduling = True
    m_eUpdageType = EGUT_GAME_TELEPORT_LOADING

    #---------------------------------------------------
    # teleport 할 world 가 다를 경우.
    # avatar resource�� ���忡�� ����.
    if m_bWorldChange:
        pass  # TODO(snake): port the rest of this

    #---------------------------------------------------
    SetLoadObjectSeamlessScheduling(False)
    GetNtlResourceManager().SetDeleteScheduling(True)
    #	GetSceneManager()->SetThreadLoad( TRUE );
    GetSceneManager().SetWorldPVSActivation(False)
    CPacketProc.GetInstance().ActivePop(False)

def PreMutiThreadLoading(self) -> None:
    m_pStageState = NTL_NEW CGameStageState

    GetNtlWorldConcept().EnableAction(True)
    GetSceneManager().SetThreadLoad( True )
    GetNtlSobManager().SetActive( False )

    # Create TextureCamera
    CMapItem.CreateCamera()

    # event link
    LinkMsg(g_EventWorldChange, 0)
    LinkMsg(g_EventUpdateTick, 0, SLUPDATE_PRIORITY_STAGE)
    LinkMsg(g_EventDebug_for_Developer)
    LinkMsg(g_EventEndterWorld)
    LinkMsg(g_EventLoading)

    # because of thread loading
    RwFrameListSetAutoUpdate(False)

    # Start loading thread
    m_pLoadingScene = NTL_NEW CGameLoadingScene

    if GetDboGlobal().IsDirectionFirstConnect():
        m_pLoadingScene.SetFirstEnterMode( True )

    m_pLoadingThread = NTL_NEW CGameLoadingThread( self )

    m_pStageState.SetNPCheck( False )

    GetNtlResourceManager().SetLoadScheduling(True)
    GetNtlResourceManager().SetDeleteScheduling(True)
    SetLoadObjectSeamlessScheduling(False)

    # gui link
    LinkGuiInputBoxFocus(CallbackGuiInputBoxFocus)

def MutiThreadLoading(self) -> None:
    # gui create
    # Always be created before avatar creation.
    # The event is called when the avatar is created.

    m_pGuiGroup = NTL_NEW CGameGuiGroup
    if not m_pGuiGroup.Create():
        NTL_DELETE(m_pGuiGroup)

    # height field world占쏙옙 占쏙옙占쏙옙占싼댐옙.
    # avatar 占쏙옙표 占쏙옙占쏙옙占쏙옙.
    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    vAvatarPos: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vAvatarPos, pAvatarInfo.sCharState.sCharStateBase.vCurLoc.x, pAvatarInfo.sCharState.sCharStateBase.vCurLoc.y, pAvatarInfo.sCharState.sCharStateBase.vCurLoc.z)

    CreateWorld(vAvatarPos)

    # trigger system setting

    m_pTSCMain = NTL_NEW CDboTSCMain
    m_pTSCMain.Create()

    # simulation layer resource initial
    API_SLResourceInit()

    # charset print
    m_hCharsetAvatarPos = CNtlCharsetPrint.GetInstance().Acquire()
    m_hCharsetAvatarDir = CNtlCharsetPrint.GetInstance().Acquire()
    m_hCharsetAvatarFightingMode = CNtlCharsetPrint.GetInstance().Acquire()
    m_hCharsetAvatarAirMode = CNtlCharsetPrint.GetInstance().Acquire()
    m_hCharsetAvatarMoveSpeed = CNtlCharsetPrint.GetInstance().Acquire()
    m_hCharsetAvatarAttackSpeed = CNtlCharsetPrint.GetInstance().Acquire()
    m_hCharsetAvatarState = CNtlCharsetPrint.GetInstance().Acquire()

    m_hCharsetFieldIdx = CNtlCharsetPrint.GetInstance().Acquire()
    m_hCharsetSectorIdx = CNtlCharsetPrint.GetInstance().Acquire()
    m_hCharsetAvatarAngle = CNtlCharsetPrint.GetInstance().Acquire()
    m_hCharsetPlayerCount = CNtlCharsetPrint.GetInstance().Acquire()
    m_hCharsetMonsterCount = CNtlCharsetPrint.GetInstance().Acquire()

    m_hCharsetTargetLoc = CNtlCharsetPrint.GetInstance().Acquire()
    m_hCharsetTargetDir = CNtlCharsetPrint.GetInstance().Acquire()
    m_hCharsetTargetMoveSpeed = CNtlCharsetPrint.GetInstance().Acquire()
    m_hCharsetTargetAttackSpeed = CNtlCharsetPrint.GetInstance().Acquire()
    m_hCharsetTargetState = CNtlCharsetPrint.GetInstance().Acquire()
    m_hCharsetFightingMode = CNtlCharsetPrint.GetInstance().Acquire()
    m_hCharsetAirMode = CNtlCharsetPrint.GetInstance().Acquire()

def PostMutiThreadLoading(self) -> None:
    # 占싸듸옙 Thread占쏙옙 占쏙옙占쏙옙占싼댐옙
    if m_pLoadingThread:
        NTL_DELETE(m_pLoadingThread)

        m_pStageState.SetNPCheck( True )

    # because of thread loading
    # render game graphics data at the time of loading
    # to recover
    RwFrameListSetAutoUpdate(True)
    RpWorldAddCamera(CNtlPLGlobal.m_pRpWorld, CNtlPLGlobal.m_RwCamera)

    GetNtlSobManager().SetActive( True )

    # Effect 占쏙옙占쏙옙
    if GetNtlStorageManager().GetBoolData( dSTORAGE_GRAPHIC_SHADER_HDR ):
        CNtlPostEffectCamera.SetPostEffectFilters(POST_EFFECT_FILTER_HDR)
    else:
        CNtlPostEffectCamera.SetPostEffectFilters(POST_EFFECT_FILTER_NONE)


    # Update world once.
    m_pWorldEntity.Update(0.01)

    # event link
    LinkMsg(g_EventGameServerConnect, 0)

def PostRender(self) -> None:
    BeginGuiRenderState()

    if m_pLoadingScene:
        m_pLoadingScene.Render()

    if m_pTeleportScene:
        m_pTeleportScene.Render()

    EndGuiRenderState()

# woody1019
def CreateWorld(self, vAvatarPos) -> None:
    # set texture folder path
    _getcwd(dGET_WORLD_PARAM().CurWorkingFolderName, 256)
    strcpy(dGET_WORLD_PARAM().CurDefaultTexPath, dGET_WORLD_PARAM().CurWorkingFolderName)
    strcat(dGET_WORLD_PARAM().CurDefaultTexPath, "\\texture\\ntlwe\\")

    # set mesh folder path
    str = "\\world\\"
    pWorldName = Logic_GetActiveWorldName()
    str += pWorldName

    strcpy(dGET_WORLD_PARAM().WorldProjectFolderName, dGET_WORLD_PARAM().CurWorkingFolderName)
    strcat(dGET_WORLD_PARAM().WorldProjectFolderName, str.c_str())

    str += "\\"
    str += "#######.gwp"

    pFile = None
    sPackFileData: "SPackResFileData" = None
    bPack = GetNtlResourcePackManager().LoadTerrain(str.c_str(), sPackFileData)

    if bPack:
        pFile = GetNtlResourcePackManager().OpenEntryFile(sPackFileData)
    else:
        strWorldFileName = "."
        strWorldFileName += str
        pFile = fopen(strWorldFileName.c_str(), "rb")

    # create a global world param
    if pFile:
        LoadFileWorldState(dGET_WORLD_PARAM(), pFile)
        fclose(pFile)

    DBO_ASSERT(dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION), "invalid world resource version. world(" << dGET_WORLD_PARAM().WorldProjectFolderName << ") support_version(" << dNTL_WORLD_VERSION << ") resource_version(" << dGET_WORLD_PARAM().WorldVer << ")")

    m_pWorldEntity = CNtlPLWorldEntity(GetSceneManager().CreateEntity(PLENTITY_WORLD, "NtlWorld"))
    m_pWorldEntity.CreateWorld(vAvatarPos)

def UpdateWorld(self, vAvatarPos) -> None:
    if m_pWorldEntity == None:
        return

    m_pWorldEntity.SetPlayerPosition(vAvatarPos)

def DeleteWorld(self) -> None:
    # delete world entity
    if m_pWorldEntity:
        GetSceneManager().DeleteEntity(m_pWorldEntity)
        m_pWorldEntity = None

def AvatarCreate(self) -> None:
    # avatar create
    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    m_pAvatar = CNtlSobAvatar(CNtlSLEventGenerator.SobAvatarCreate(SLCLASS_AVATAR, pAvatarInfo.uiSerialId, pAvatarInfo.sCharState, True))
    CDboEventGenerator.QuickSlotInfo()

    # camera
    GetNtlGameCameraManager().SetActiveActor(m_pAvatar)

    # avatar controller create
    m_AvatarController.Create()

    # link keyboard down
    m_hKeyboardDown = CInputHandler.GetInstance().LinkKeyDown(self, CGameStage.KeyboardDownHandler)

def AvatarReCreate(self) -> None:
    if m_pAvatar:
        Logic_SobTarget(INVALID_SERIAL_ID, INVALID_BYTE)
        CNtlSLEventGenerator.GameServerChangeOut()
        CNtlSLEventGenerator.SobDelete(m_pAvatar.GetSerialID())
        GetNtlSLGlobal().SetSobAvatar(None)
        m_pAvatar = None

    # avatar create
    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    m_pAvatar = CNtlSobAvatar(CNtlSLEventGenerator.SobAvatarCreate(SLCLASS_AVATAR, pAvatarInfo.uiSerialId, pAvatarInfo.sCharState, True))
    CDboEventGenerator.QuickSlotInfo()

    # camera
    GetNtlGameCameraManager().SetActiveActor(m_pAvatar)

    pGameData = GetDboGlobal().GetGameData()
    pGameData.bAvatarReCreate = False

    m_bCharReadyCommunityServer = True

def IsAvatarCreate(self) -> "RwBool":
    if m_pAvatar:
        return True

    return False

def IsAvatarReCreate(self) -> "RwBool":
    pGameData = GetDboGlobal().GetGameData()
    return pGameData.bAvatarReCreate

def IsActiveLoadingScene(self) -> "RwBool":
    if m_pLoadingThread:
        return True

    return False

def KeyboardDownHandler(self, uiKeyData) -> "int":
    NTL_FUNCTION("CGameStage::KeyboardDownHandler")

    pData = uiKeyData

    if pData.uiChar == VK_RETURN and pData.uiRepCount == 1 and GetDboGlobal().GetGameData().bChatMode == False:
        CDboEventGenerator.ChatGuiMode(True)

    NTL_RETURN(1)

def ResetGui(self) -> None:
    if m_pGuiGroup:
        m_pGuiGroup.Destroy()
        NTL_DELETE(m_pGuiGroup)

    if not m_pGuiGroup:
        m_pGuiGroup = NTL_NEW CGameGuiGroup
        if not m_pGuiGroup.Create():
            NTL_DELETE(m_pGuiGroup)
        else:
            GetDialogManager().LocationDialogs(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())

def UpdateSoundListener(self) -> None:
    if IsAvatarCreate():
        if m_eUpdageType == EGUT_GAME_ENTER_LOADING or m_eUpdageType == EGUT_GAME_TELEPORT_LOADING:
            GetSceneManager().SetSoundListener(None)
            return

        # �ó׸�ƽ���̸� ī�޶�� �����Ѵ�.
        if GetNtlDTCinematicManager().IsRunning():
            GetSceneManager().SetSoundListener(None)
            return

        GetSceneManager().SetSoundListener(m_pAvatar.GetSobProxy().GetPLMainEntity())
    else:
        GetSceneManager().SetSoundListener(None)

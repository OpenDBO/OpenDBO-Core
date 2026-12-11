# -*- coding: utf-8 -*-
"""
DboClient/Client/Stage/LobbyStage.py

Python module, lovingly hand-ported from `DboClient/Client/Stage/LobbyStage.cpp` (1109 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from LobbyStage import *  # noqa: F403 (it is fine)

# shared
from TableContainer import *  # noqa: F403 (it is fine)
from PCTable import *  # noqa: F403 (it is fine)
from NewbieTable import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)


# network
from NtlClientNet import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlEventQueue import *  # noqa: F403 (it is fine)
from NtlNetSender import *  # noqa: F403 (it is fine)

# sound
from NtlSoundEventGenerator import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLApi import *  # noqa: F403 (it is fine)
from NtlWorldCommon import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)
from NtlPLResourcePack import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlStorageManager import *  # noqa: F403 (it is fine)

# dbo
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboPacketGenerator import *  # noqa: F403 (it is fine)
from CharSelectGui import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)
from CharStageState import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from LinkItemTrasformList import *  # noqa: F403 (it is fine)
from LobbyManager import *  # noqa: F403 (it is fine)

# discord
# #ifdef USE_DISCORD  (preprocessor? i barely know her)
from Discord import *  # noqa: F403 (it is fine)
# #endif


class Anonymous:  # namespace (namespaces are just classes if you squint)
    dRACE_NONE = RACE_COUNT

    # zoom mode
    dZOOM_NONE = 0
    dZOOM_IN = 1
    dZOOM_OUT = 2

def __init__(self, pStageName):
    super().__init__()  # was a C++ initializer list: CNtlStage(pStageName)
    ,m_pWorldEntity(None)
,m_pAvatar(None)
,m_pGuiGroup(None)
,m_bWorldAddCamera(False)
,m_byCharHeightType(CHT_CHILD)
,m_fReservatedZoomStep(0.)
,m_fTotalZoomStep(0.)
,m_fTotalDistance(0.)
,m_fTotalDirDistance(0.)
,m_bOptionApply(False)
    m_listZoomMode.clear()

    # human child
    m_CameraData[RACE_HUMAN][CHT_CHILD][ZL_ZOOM_OUT].v3Pos.x = -347.356
    m_CameraData[RACE_HUMAN][CHT_CHILD][ZL_ZOOM_OUT].v3Pos.y = 52.825
    m_CameraData[RACE_HUMAN][CHT_CHILD][ZL_ZOOM_OUT].v3Pos.z = 325.413

    m_CameraData[RACE_HUMAN][CHT_CHILD][ZL_ZOOM_IN].v3Pos.x = -348.561
    m_CameraData[RACE_HUMAN][CHT_CHILD][ZL_ZOOM_IN].v3Pos.y = 52.54
    m_CameraData[RACE_HUMAN][CHT_CHILD][ZL_ZOOM_IN].v3Pos.z = 326.744

    m_v3Dir[RACE_HUMAN][CHT_CHILD][ZL_ZOOM_OUT].x = -348.027
    m_v3Dir[RACE_HUMAN][CHT_CHILD][ZL_ZOOM_OUT].y = 52.895
    m_v3Dir[RACE_HUMAN][CHT_CHILD][ZL_ZOOM_OUT].z = 326.154

    m_v3Dir[RACE_HUMAN][CHT_CHILD][ZL_ZOOM_IN].x = -349.232
    m_v3Dir[RACE_HUMAN][CHT_CHILD][ZL_ZOOM_IN].y = 52.61
    m_v3Dir[RACE_HUMAN][CHT_CHILD][ZL_ZOOM_IN].z = 327.485

    # human adult
    m_CameraData[RACE_HUMAN][CHT_ADULT][ZL_ZOOM_OUT]
    = m_CameraData[RACE_HUMAN][CHT_CHILD][ZL_ZOOM_OUT]

    m_CameraData[RACE_HUMAN][CHT_ADULT][ZL_ZOOM_IN].v3Pos.x = -348.71
    m_CameraData[RACE_HUMAN][CHT_ADULT][ZL_ZOOM_IN].v3Pos.y = 53.17
    m_CameraData[RACE_HUMAN][CHT_ADULT][ZL_ZOOM_IN].v3Pos.z = 326.908

    m_v3Dir[RACE_HUMAN][CHT_ADULT][ZL_ZOOM_OUT]
    = m_v3Dir[RACE_HUMAN][CHT_CHILD][ZL_ZOOM_OUT]

    m_v3Dir[RACE_HUMAN][CHT_ADULT][ZL_ZOOM_IN].x = -349.381
    m_v3Dir[RACE_HUMAN][CHT_ADULT][ZL_ZOOM_IN].y = 53.24
    m_v3Dir[RACE_HUMAN][CHT_ADULT][ZL_ZOOM_IN].z = 327.649

    # namek child
    m_CameraData[RACE_NAMEK][CHT_CHILD][ZL_ZOOM_OUT].v3Pos.x = 474.044
    m_CameraData[RACE_NAMEK][CHT_CHILD][ZL_ZOOM_OUT].v3Pos.y = 52.802
    m_CameraData[RACE_NAMEK][CHT_CHILD][ZL_ZOOM_OUT].v3Pos.z = 297.184

    m_CameraData[RACE_NAMEK][CHT_CHILD][ZL_ZOOM_IN].v3Pos.x = 473.084
    m_CameraData[RACE_NAMEK][CHT_CHILD][ZL_ZOOM_IN].v3Pos.y = 52.45
    m_CameraData[RACE_NAMEK][CHT_CHILD][ZL_ZOOM_IN].v3Pos.z = 298.589

    m_v3Dir[RACE_NAMEK][CHT_CHILD][ZL_ZOOM_OUT].x = 473.484
    m_v3Dir[RACE_NAMEK][CHT_CHILD][ZL_ZOOM_OUT].y = 52.872
    m_v3Dir[RACE_NAMEK][CHT_CHILD][ZL_ZOOM_OUT].z = 298.004

    m_v3Dir[RACE_NAMEK][CHT_CHILD][ZL_ZOOM_IN].x = 472.524
    m_v3Dir[RACE_NAMEK][CHT_CHILD][ZL_ZOOM_IN].y = 52.52
    m_v3Dir[RACE_NAMEK][CHT_CHILD][ZL_ZOOM_IN].z = 299.409

    # namek adult
    m_CameraData[RACE_NAMEK][CHT_ADULT][ZL_ZOOM_OUT]
    = m_CameraData[RACE_NAMEK][CHT_CHILD][ZL_ZOOM_OUT]

    m_CameraData[RACE_NAMEK][CHT_ADULT][ZL_ZOOM_IN].v3Pos.x = 472.856
    m_CameraData[RACE_NAMEK][CHT_ADULT][ZL_ZOOM_IN].v3Pos.y = 53.422
    m_CameraData[RACE_NAMEK][CHT_ADULT][ZL_ZOOM_IN].v3Pos.z = 298.924

    m_v3Dir[RACE_NAMEK][CHT_ADULT][ZL_ZOOM_OUT]
    = m_v3Dir[RACE_NAMEK][CHT_CHILD][ZL_ZOOM_OUT]

    m_v3Dir[RACE_NAMEK][CHT_ADULT][ZL_ZOOM_IN].x = 472.296
    m_v3Dir[RACE_NAMEK][CHT_ADULT][ZL_ZOOM_IN].y = 53.492
    m_v3Dir[RACE_NAMEK][CHT_ADULT][ZL_ZOOM_IN].z = 299.744


    # majin child
    m_CameraData[RACE_MAJIN][CHT_CHILD][ZL_ZOOM_OUT].v3Pos.x = 368.662
    m_CameraData[RACE_MAJIN][CHT_CHILD][ZL_ZOOM_OUT].v3Pos.y = 52.966
    m_CameraData[RACE_MAJIN][CHT_CHILD][ZL_ZOOM_OUT].v3Pos.z = -368.846

    m_CameraData[RACE_MAJIN][CHT_CHILD][ZL_ZOOM_IN].v3Pos.x = 367.596
    m_CameraData[RACE_MAJIN][CHT_CHILD][ZL_ZOOM_IN].v3Pos.y = 52.71
    m_CameraData[RACE_MAJIN][CHT_CHILD][ZL_ZOOM_IN].v3Pos.z = -367.788

    m_v3Dir[RACE_MAJIN][CHT_CHILD][ZL_ZOOM_OUT].x = 367.953
    m_v3Dir[RACE_MAJIN][CHT_CHILD][ZL_ZOOM_OUT].y = 53.001
    m_v3Dir[RACE_MAJIN][CHT_CHILD][ZL_ZOOM_OUT].z = -368.142

    m_v3Dir[RACE_MAJIN][CHT_CHILD][ZL_ZOOM_IN].x = 366.887
    m_v3Dir[RACE_MAJIN][CHT_CHILD][ZL_ZOOM_IN].y = 52.745
    m_v3Dir[RACE_MAJIN][CHT_CHILD][ZL_ZOOM_IN].z = -367.084

    # majin adult
    m_CameraData[RACE_MAJIN][CHT_ADULT][ZL_ZOOM_OUT]
    = m_CameraData[RACE_MAJIN][CHT_CHILD][ZL_ZOOM_OUT]

    m_CameraData[RACE_MAJIN][CHT_ADULT][ZL_ZOOM_IN].v3Pos.x = 367.859
    m_CameraData[RACE_MAJIN][CHT_ADULT][ZL_ZOOM_IN].v3Pos.y = 53.423
    m_CameraData[RACE_MAJIN][CHT_ADULT][ZL_ZOOM_IN].v3Pos.z = -368.049

    m_v3Dir[RACE_MAJIN][CHT_ADULT][ZL_ZOOM_OUT]
    = m_v3Dir[RACE_MAJIN][CHT_CHILD][ZL_ZOOM_OUT]

    m_v3Dir[RACE_MAJIN][CHT_ADULT][ZL_ZOOM_IN].x = 367.15
    m_v3Dir[RACE_MAJIN][CHT_ADULT][ZL_ZOOM_IN].y = 53.458
    m_v3Dir[RACE_MAJIN][CHT_ADULT][ZL_ZOOM_IN].z = -367.345

    # None character
    m_CameraData[dRACE_NONE][CHT_CHILD][ZL_ZOOM_OUT].v3Pos.x = -293.45
    m_CameraData[dRACE_NONE][CHT_CHILD][ZL_ZOOM_OUT].v3Pos.y = 53.12
    m_CameraData[dRACE_NONE][CHT_CHILD][ZL_ZOOM_OUT].v3Pos.z = -279.074

    m_CameraData[dRACE_NONE][CHT_CHILD][ZL_ZOOM_IN].v3Pos.x = -294.509
    m_CameraData[dRACE_NONE][CHT_CHILD][ZL_ZOOM_IN].v3Pos.y = 53.188
    m_CameraData[dRACE_NONE][CHT_CHILD][ZL_ZOOM_IN].v3Pos.z = -279.966

    m_v3Dir[dRACE_NONE][CHT_CHILD][ZL_ZOOM_OUT].x = -294.21
    m_v3Dir[dRACE_NONE][CHT_CHILD][ZL_ZOOM_OUT].y = 53.189
    m_v3Dir[dRACE_NONE][CHT_CHILD][ZL_ZOOM_OUT].z = -279.714

    m_v3Dir[dRACE_NONE][CHT_CHILD][ZL_ZOOM_IN].x = -295.269
    m_v3Dir[dRACE_NONE][CHT_CHILD][ZL_ZOOM_IN].y = 53.258
    m_v3Dir[dRACE_NONE][CHT_CHILD][ZL_ZOOM_IN].z = -280.606

def __del__(self):
    pass  # TODO(snake): port the rest of this

def CheckDeletedCharacter(self) -> None:
    GetLobbyManager().CleanUp_Deleted_Character()


    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        return

    bySelectedCharacterIndex = pLobby.GetSelectedCharacterIndex()

    if INVALID_BYTE != bySelectedCharacterIndex:
        if pLobby.GetCharacter(bySelectedCharacterIndex):
            return

    # ������ ĳ���Ͱ� ���õǾ� ���� ��� ���ο� ĳ���͸� �����Ѵ�
    if pLobby.GetCharacterCount() > 0:
        pLobby.SetSelectedCharacterIndex(0)
        CDboEventGenerator.LobbyEvent(LMT_SELECT_CHARACTER, 0)
    else:
        pLobby.SetSelectedCharacterIndex(INVALID_BYTE)
        CDboEventGenerator.LobbyEvent(LMT_SELECT_CHARACTER, INVALID_BYTE)

def KeyboardDownHandler(self, uiKeyData) -> "int":
    pData = uiKeyData

    if pData.uiChar == VK_F5 and pData.uiRepCount == 1:
        # refresh specific part of script
        #CNtlDefaultItemTable::GetInstance().Refresh();
        CLinkItemTrasformList.GetInstance().Refresh()

    return True

def Create(self) -> "bool":
    NTL_FUNCTION("CLobbyStage::Create" )

    if Logic_IsDevUser():
        m_hKeyDown = CInputHandler.GetInstance().LinkKeyDown(self, CLobbyStage.KeyboardDownHandler)

    CheckDeletedCharacter()

    # event link
    LinkMsg(g_EventUpdateTick)
    LinkMsg(g_EventCharMake)
    LinkMsg(g_EventLobbyMessage)
    LinkMsg(g_EventCharStageStateEnter)
    LinkMsg(g_EventLobbyServerConnect)

    GetSceneManager().SetDistanceFilter(False)

    # Avatar Option
    m_iAvatarRotState = LMT_ROTATION_STOP
    m_fRotSpeedPerSec = 20.

    # Gui Group
    m_pGuiGroup = NTL_NEW CCharGuiGroup
    if not m_pGuiGroup.Create():
        NTL_DELETE(m_pGuiGroup)
        NTL_RETURN(False)

    # Lobby stage state
    CCharStageState.CreateInstance()

    GetCharStageState().RegisterGUI(m_pGuiGroup)
    GetCharStageState().ChangeState(CHAR_STATE_NONE)


    CEventTimer.RemoveAll()

    # Request the lobby-related data from the server
    RequestLobbyInfo()

    # option load
    Logic_LoadAccountOption()
    Logic_LoadGameOption()
    Logic_LoadExtraOption()  # New EXTRA tab for filters

    # #ifdef USE_DISCORD
    GetDiscordManager().LoginCharServer()
    # #endif

    CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_START_MAIN_THEME)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CLobbyStage::Destroy" )

    CNtlPostEffectCamera.SetPostEffectFilters( POST_EFFECT_FILTER_NONE )

    if Logic_IsDevUser():
        CInputHandler.GetInstance().UnLinkKeyDown(m_hKeyDown)

    GetSceneManager().SetDistanceFilter(True)

    # event unlink
    UnLinkMsg(g_EventUpdateTick)
    UnLinkMsg(g_EventCharMake)
    UnLinkMsg(g_EventLobbyMessage)
    UnLinkMsg(g_EventCharStageStateEnter)
    UnLinkMsg(g_EventLobbyServerConnect)

    DestroyAvatar()

    if m_bWorldAddCamera:
        RpWorldRemoveCamera(CNtlPLGlobal.m_pRpWorld, CNtlPLGlobal.m_RwCamera)
        m_bWorldAddCamera = False

    if m_pWorldEntity:
        GetSceneManager().DeleteEntity(m_pWorldEntity)
        m_pWorldEntity = None

    if m_pGuiGroup:
        m_pGuiGroup.Destroy()

        NTL_DELETE( m_pGuiGroup )

    CCharStageState.DestroyInstance()

    NTL_RETURNVOID()

def RequestLobbyInfo(self) -> None:
    pConData = GetDboGlobal().GetConnectData()

    # request character & channel info
    if pConData.byLastServerFarmID == INVALID_SERVERFARMID:
        # ���������� ������ ���� ������ ���ٸ� ��� ������ ����� ��û�Ѵ�
        GetDboGlobal().GetLobbyPacketGenerator().SendCharServerListReq()

        GetCharStageState().ChangeState(CHAR_STATE_SELECT_INFOMATION)

        # 占썩본 占쏙옙占쏙옙 占쏙옙占쏙옙
        SetupDefaultCamerabyRace(dRACE_NONE)
        CreateBackGroundStage(INVALID_INDEX)
        TeleportStage()
    else:
        # 占쏙옙占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙청占싼댐옙
        GetDboGlobal().GetLobbyPacketGenerator().SendCharServerListOneReq()

        # 캐占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙청占싼댐옙. 占쏙옙占쏙옙占쏙옙 3占쏙옙占쏙옙 占쏙옙킷占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占승댐옙
        # CU_SERVER_CHANNEL_INFO, CU_CHARACTER_INFO_RES, CU_CHARACTER_LOAD_RES
        GetDboGlobal().GetLobbyPacketGenerator().SendCharLoadReq(pConData.uiAccountId, pConData.byLastServerFarmID)

        # 占쏙옙占쏙옙 占쏙옙占시듸옙 占쏙옙占쏙옙
        GetLobbyManager().SetSelectedServerHandle(pConData.byLastServerFarmID)

        GetCharStageState().ChangeState(CHAR_STATE_SELECT_INFOMATION)

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventUpdateTick:
        fElapsed = *float(pMsg.pData)
        EventProcUpdateTick(fElapsed)
    elif pMsg.Id == g_EventCharMake:
        pCharMake = SNtlEventCharMake(pMsg.pData)

        if pCharMake.bSetDefaultCamera:
            SetupDefaultCamerabyRace(dRACE_NONE)

        CreateDummyAvatar( pCharMake.byRace, pCharMake.byClass, pCharMake.byGender, pCharMake.byFace, pCharMake.byHair, pCharMake.bySkinColor, pCharMake.byHairColor)
        TeleportStage()
    elif pMsg.Id == g_EventLobbyMessage:
        pLobbyMessage = SDboEventLobbyMessage(pMsg.pData)
        if pLobbyMessage.byMessage == LMT_SELECT_CHARACTER:
            hServer = GetLobbyManager().GetSelectedServerHandle()
            pLobby = GetLobbyManager().GetLobby(hServer)
            if not pLobby:
                DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
                NTL_RETURNVOID()

            uiCharIndex = pLobbyMessage.fValue
            if uiCharIndex == INVALID_INDEX or uiCharIndex >= NTL_MAX_COUNT_USER_CHAR_SLOT or pLobby.GetCharacterCount() == 0:
                SetupDefaultCamerabyRace(dRACE_NONE)
                CreateBackGroundStage(INVALID_INDEX)
                TeleportStage()

                DestroyAvatar()
            else:
                pLOBBY_CHARACTER = pLobby.GetCharacter(uiCharIndex)
                if not pLOBBY_CHARACTER:
                    DBO_FAIL("Not exist character of index : " << uiCharIndex)
                    NTL_RETURNVOID()

                charInfo = pLOBBY_CHARACTER.tSummary

                # CreateDownLoadAvatar함수에서 사용하기 위한 아바타의 위치 지정을 위해 호출
                SetupDefaultCamerabyRace(charInfo.byRace)

                CreateBackGroundStage(charInfo.byRace)
                CreateDownLoadAvatar(charInfo)

                # 占쏙옙占쏙옙占쏙옙 占싣뱄옙타占쏙옙 키占쏙옙 占쏙옙占쏙옙 占쏘른, 占쏙옙占싱븝옙 카占쌨띰옙 占쏙옙표 占쏙옙占쏙옙
                SetupDefaultCamerabyRace(charInfo.byRace)
                TeleportStage()

                # 카占쌨띰옙 占썩본 占쏙옙치占쏙옙
                API_PL_CameraLookAt(CNtlPLGlobal.m_RwCamera, m_vCameraPos, m_vCameraPosAt)
        elif pLobbyMessage.byMessage == LMT_ROTATION_LEFT or pLobbyMessage.byMessage == LMT_ROTATION_RIGHT or pLobbyMessage.byMessage == LMT_ROTATION_STOP:
            m_iAvatarRotState = pLobbyMessage.byMessage
            m_fRotSpeedPerSec = pLobbyMessage.fValue
        elif pLobbyMessage.byMessage == LMT_ROTATION:
            if m_pAvatar:
                pSobProxy = m_pAvatar.GetSobProxy()
                pCharacter = pSobProxy.GetPLMainEntity()
                pCharacter.SetAngleY(pCharacter.GetAngleY() + pLobbyMessage.fValue)
        elif pLobbyMessage.byMessage == LMT_ROTATION_FOREWARD:
            m_iAvatarRotState = pLobbyMessage.byMessage
            if m_pAvatar:
                pSobProxy = m_pAvatar.GetSobProxy()
                if pSobProxy:
                    pCharacter = pSobProxy.GetPLMainEntity()
                    if pCharacter:
                        pCharacter.SetAngleY(m_fAvatarAngleY)
        elif pLobbyMessage.byMessage == LMT_ZOOM_IN:
            if m_fReservatedZoomStep >= m_fTotalZoomStep - 1:
                return

            cameraZoom: "sCameraZoom" = None
            RwV3d v3Pos, v3Dir

            # 카占쌨띰옙 占쏙옙치
            RwV3dSubMacro(v3Pos, m_CameraData[m_byRace][m_byCharHeightType][ZL_ZOOM_IN].v3Pos, m_CameraData[m_byRace][m_byCharHeightType][ZL_ZOOM_OUT].v3Pos)

            RwV3dSubMacro(v3Dir, m_v3Dir[m_byRace][m_byCharHeightType][ZL_ZOOM_IN], m_v3Dir[m_byRace][m_byCharHeightType][ZL_ZOOM_OUT])

            RwV3dNormalize(v3Pos, v3Pos)
            RwV3dNormalize(v3Dir, v3Dir)

            # Src
            cameraZoom.v3CameraSrcPos = m_CameraData[m_byRace][m_byCharHeightType][ZL_ZOOM_OUT].v3Pos
            + ( v3Pos * (m_fTotalDistance*m_fReservatedZoomStep/m_fTotalZoomStep) )

            cameraZoom.v3CameraSrcDir = m_v3Dir[m_byRace][m_byCharHeightType][ZL_ZOOM_OUT]
            + ( v3Dir * (m_fTotalDirDistance*m_fReservatedZoomStep/m_fTotalZoomStep) )

            # Dest

            m_fReservatedZoomStep += 1.

            cameraZoom.v3CameraDestPos = m_CameraData[m_byRace][m_byCharHeightType][ZL_ZOOM_OUT].v3Pos
            + ( v3Pos * (m_fTotalDistance*m_fReservatedZoomStep/m_fTotalZoomStep) )

            cameraZoom.v3CameraDestDir = m_v3Dir[m_byRace][m_byCharHeightType][ZL_ZOOM_OUT]
            + ( v3Dir * (m_fTotalDirDistance*m_fReservatedZoomStep/m_fTotalZoomStep) )

            m_listZoomMode.push_back(cameraZoom)
        elif pLobbyMessage.byMessage == LMT_ZOOM_OUT:
            if m_fReservatedZoomStep <= 0:
                return

            cameraZoom: "sCameraZoom" = None
            RwV3d v3Pos, v3Dir

            # 카占쌨띰옙 占쏙옙치
            RwV3dSubMacro(v3Pos, m_CameraData[m_byRace][m_byCharHeightType][ZL_ZOOM_IN].v3Pos, m_CameraData[m_byRace][m_byCharHeightType][ZL_ZOOM_OUT].v3Pos)

            RwV3dSubMacro(v3Dir, m_v3Dir[m_byRace][m_byCharHeightType][ZL_ZOOM_IN], m_v3Dir[m_byRace][m_byCharHeightType][ZL_ZOOM_OUT])

            RwV3dNormalize(v3Pos, v3Pos)
            RwV3dNormalize(v3Dir, v3Dir)

            # Src
            cameraZoom.v3CameraSrcPos = m_CameraData[m_byRace][m_byCharHeightType][ZL_ZOOM_OUT].v3Pos
            + ( v3Pos * (m_fTotalDistance*m_fReservatedZoomStep/m_fTotalZoomStep) )

            cameraZoom.v3CameraSrcDir = m_v3Dir[m_byRace][m_byCharHeightType][ZL_ZOOM_OUT]
            + ( v3Dir * (m_fTotalDirDistance*m_fReservatedZoomStep/m_fTotalZoomStep) )

            # Dest

            m_fReservatedZoomStep -= 1.

            cameraZoom.v3CameraDestPos = m_CameraData[m_byRace][m_byCharHeightType][ZL_ZOOM_OUT].v3Pos
            + ( v3Pos * (m_fTotalDistance*m_fReservatedZoomStep/m_fTotalZoomStep) )

            cameraZoom.v3CameraDestDir = m_v3Dir[m_byRace][m_byCharHeightType][ZL_ZOOM_OUT]
            + ( v3Dir * (m_fTotalDirDistance*m_fReservatedZoomStep/m_fTotalZoomStep) )

            m_listZoomMode.push_back(cameraZoom)
        elif pLobbyMessage.byMessage == LMT_ZOOM_FAR:
            pass  # TODO(snake): port the rest of this
        elif pLobbyMessage.byMessage == LMT_ZOOM_DEFUALT:
            hServer = GetLobbyManager().GetSelectedServerHandle()

            if hServer == INVALID_SERVERFARMID:
                # ������ ó�� ������ ������ ���
                SetupDefaultCamerabyRace(dRACE_NONE)
                TeleportStage()
            else:
                pLobby = GetLobbyManager().GetLobby(hServer)
                if not pLobby:
                    DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
                    NTL_RETURNVOID()

                bySelectedCharacterIndex = pLobby.GetSelectedCharacterIndex()
                pLOBBY_CHARACTER = pLobby.GetCharacter(bySelectedCharacterIndex)
                if not pLOBBY_CHARACTER:
                    NTL_RETURNVOID()

                SetupDefaultCamerabyRace(pLOBBY_CHARACTER.tSummary.byRace)
                TeleportStage()

            API_PL_CameraLookAt(CNtlPLGlobal.m_RwCamera, m_vCameraPos, m_vCameraPosAt)
        elif pLobbyMessage.byMessage == LMT_ZOOM_FROM_FAR_TO_DEFUALUT:
            pass  # TODO(snake): port the rest of this
        elif pLobbyMessage.byMessage == LMT_DESTORY_LOBBY_AVATAR:
            DestroyAvatar()
        elif pLobbyMessage.byMessage == LMT_DESTORY_LOBBY_WORLD:
            DestroyAvatar()
            DestroyBackGroundStage()
    elif pMsg.Id == g_EventCharStageStateEnter:
        pStageStateEnter = SDboEventCharStageStateEnter(pMsg.pData)

        if pStageStateEnter.byState == CHAR_STATE_MAKE_ENTER:
            SetupDefaultCamerabyRace(dRACE_NONE)
            CreateBackGroundStage(INVALID_INDEX)
            TeleportStage()
        elif pStageStateEnter.byState == CHAR_STATE_MAKE_EXIT:
            hServer = GetLobbyManager().GetSelectedServerHandle()

            if hServer == INVALID_SERVERFARMID:
                # ������ ó�� ������ ������ ���
                SetupDefaultCamerabyRace(dRACE_NONE)
                TeleportStage()
    elif pMsg.Id == g_EventLobbyServerConnect:
        pConnect = SDboEventServerConnect( pMsg.pData )

        if pConnect.byConnectType == SERVER_CONNECT_TYPE_CONNENCT_DISCONNECT:
            GetAlarmManager().AlarmMessage( "DST_SERVER_DISCONNECT" )

def EventProcUpdateTick(self, fElapsed) -> None:
    #Player Position을 제대로 Update를 해주어야 하늘이 제대로 나온다.
    if m_pWorldEntity != None:
        m_pWorldEntity.SetPlayerPosition(m_vAvatarPos)

        # World 占쏙옙 Ready 占쏙옙占쏙옙占쏙옙 占쏙옙 占싼뱄옙占쏙옙 占쏙옙占쏙옙.
        if m_pWorldEntity.GetWorldReady():
            # 占싸븝옙 占심쇽옙 占쏙옙占쏙옙
            if not m_bOptionApply:
                if GetNtlStorageManager().GetBoolData( dSTORAGE_GRAPHIC_SHADER_HDR ):
                    CNtlPostEffectCamera.SetPostEffectFilters(POST_EFFECT_FILTER_HDR)
                else:
                    CNtlPostEffectCamera.SetPostEffectFilters(POST_EFFECT_FILTER_NONE)

                m_bOptionApply = True

    GetCharStageState().Update(fElapsed)

    # 카占쌨띰옙 Zoom in/out
    if m_listZoomMode.size() > 0:
        it = m_listZoomMode.begin()
        cameraZoom = *it

        # 占쏙옙占쏙옙占쏙옙트 타占쏙옙
        cameraZoom.fElapsed += fElapsed

        if cameraZoom.fElapsed > dCAMERA_MOVE_TIME:
            cameraZoom.fElapsed = dCAMERA_MOVE_TIME

        v3CameraCurPos = CNtlMath.Interpolation(cameraZoom.v3CameraSrcPos, cameraZoom.v3CameraDestPos, cameraZoom.fElapsed / dCAMERA_MOVE_TIME)
        v3CameraCurDir = CNtlMath.Interpolation(cameraZoom.v3CameraSrcDir, cameraZoom.v3CameraDestDir, cameraZoom.fElapsed / dCAMERA_MOVE_TIME)

        API_PL_CameraLookAt(CNtlPLGlobal.m_RwCamera, v3CameraCurPos, v3CameraCurDir)

        # 占십깍옙화
        if cameraZoom.fElapsed >= dCAMERA_MOVE_TIME:
            m_listZoomMode.erase(it)

    if m_pAvatar != None and m_iAvatarRotState != LMT_ROTATION_STOP:
        pSobProxy = m_pAvatar.GetSobProxy()
        pCharacter = pSobProxy.GetPLMainEntity()

        if pCharacter:
            if m_iAvatarRotState == LMT_ROTATION_LEFT:
                pCharacter.SetAngleY(pCharacter.GetAngleY() - m_fRotSpeedPerSec * fElapsed)
            elif m_iAvatarRotState == LMT_ROTATION_RIGHT:
                pCharacter.SetAngleY(pCharacter.GetAngleY() + m_fRotSpeedPerSec * fElapsed)

def OnTimer(self) -> None:
    pass  # TODO(snake): port the rest of this


def DestroyBackGroundStage(self) -> None:
    if m_bWorldAddCamera:
        RpWorldRemoveCamera(CNtlPLGlobal.m_pRpWorld, CNtlPLGlobal.m_RwCamera)
        m_bWorldAddCamera = False

    if m_pWorldEntity:
        GetSceneManager().DeleteEntity(m_pWorldEntity)
        m_pWorldEntity = None

def SetupDefaultCamerabyRace(self, byRace) -> None:
    # ���� ����Ʈ ȭ��� ĳ���Ͱ� ���� ���� �ִ�
    if m_pAvatar:
        # ��� ���̿� ���� ī�޶� ĳ���� ������ �ִ��� ����� �� ī�޶��� ��ġ��
        # 占쌨몌옙占싼댐옙
        if Logic_IsChild(m_pAvatar):
            m_byCharHeightType = CHT_CHILD
        else:
            m_byCharHeightType = CHT_ADULT


    if byRace == RACE_HUMAN:
        m_vAvatarPos.x = -350.37
        m_vAvatarPos.y = 52.0
        m_vAvatarPos.z = 328.73

        m_vCameraPos = m_CameraData[RACE_HUMAN][m_byCharHeightType][ZL_ZOOM_OUT].v3Pos
        m_vCameraPosAt = m_v3Dir[RACE_HUMAN][m_byCharHeightType][ZL_ZOOM_OUT]

        m_fAvatarAngleY = 138.  # 145.f;
    elif byRace == RACE_NAMEK:
        m_vAvatarPos.x = 471.69
        m_vAvatarPos.y = 52.0
        m_vAvatarPos.z = 300.63

        m_vCameraPos = m_CameraData[RACE_NAMEK][m_byCharHeightType][ZL_ZOOM_OUT].v3Pos
        m_vCameraPosAt = m_v3Dir[RACE_NAMEK][m_byCharHeightType][ZL_ZOOM_OUT]

        m_fAvatarAngleY = 143.  # 150.f;
    elif byRace == RACE_MAJIN:
        m_vAvatarPos.x = 365.617
        m_vAvatarPos.y = 52.0
        m_vAvatarPos.z = -365.843

        m_vCameraPos = m_CameraData[RACE_MAJIN][m_byCharHeightType][ZL_ZOOM_OUT].v3Pos
        m_vCameraPosAt = m_v3Dir[RACE_MAJIN][m_byCharHeightType][ZL_ZOOM_OUT]

        m_fAvatarAngleY = 135.  # 137.f;
    else:
        # If the character does not exist, or if you are making a character
        m_byCharHeightType = CHT_CHILD

        m_vAvatarPos.x = -296.22
        m_vAvatarPos.y = 52.577
        m_vAvatarPos.z = -281.39

        m_vCameraPos = m_CameraData[dRACE_NONE][m_byCharHeightType][ZL_ZOOM_OUT].v3Pos
        m_vCameraPosAt = m_v3Dir[dRACE_NONE][m_byCharHeightType][ZL_ZOOM_OUT]

        m_fAvatarAngleY = 50.  # 55.f;

    m_byRace = byRace
    m_listZoomMode.clear()
    m_fReservatedZoomStep = 0.


    # RACE_COUNT == dRACE_NONE
    if RACE_COUNT >= m_byRace:
        v3Temp: "RwV3d" = None

        # 카占쌨띰옙 占쏙옙占쏙옙占쏙옙 占쌍댐옙 占신몌옙
        RwV3dSubMacro(v3Temp, m_CameraData[m_byRace][m_byCharHeightType][ZL_ZOOM_OUT].v3Pos, m_CameraData[m_byRace][m_byCharHeightType][ZL_ZOOM_IN].v3Pos)

        m_fTotalDistance = RwV3dLength(v3Temp)
        m_fTotalZoomStep = (m_fTotalDistance / dCAMERA_STEP_DISTANCE)

        # 카占쌨띰옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쌍댐옙 占신몌옙
        RwV3dSubMacro(v3Temp, m_v3Dir[m_byRace][m_byCharHeightType][ZL_ZOOM_OUT], m_v3Dir[m_byRace][m_byCharHeightType][ZL_ZOOM_IN])

        m_fTotalDirDistance = RwV3dLength(v3Temp)

def CreateBackGroundStage(self, uiRace, bForce=False */) -> None:
    if m_pAvatar and bForce == False:
        pAvatarAttr = CNtlSobAvatarAttr(m_pAvatar.GetSobAttr())
        if pAvatarAttr.GetRace() == uiRace:
            GetCharStageState().SetReadyWorld(True)
            return

    if m_pWorldEntity == None:
        _getcwd(dGET_WORLD_PARAM().CurWorkingFolderName, 256)
        strcpy(dGET_WORLD_PARAM().CurDefaultTexPath, dGET_WORLD_PARAM().CurWorkingFolderName)
        strcat(dGET_WORLD_PARAM().CurDefaultTexPath, "\\texture\\ntlwe\\")

        str = "\\world\\"
        str += "DBO_Select_Character"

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
        m_pWorldEntity.CreateWorld(m_vAvatarPos)

        RpWorldAddCamera(CNtlPLGlobal.m_pRpWorld, CNtlPLGlobal.m_RwCamera)
        m_bWorldAddCamera = True

        GetNtlGameCameraManager().SetFov(60.)  # 80 in tw

    GetCharStageState().SetReadyWorld(True)

def CreateDummyAvatar(self, byRace, byClass, byGender, byFace, byHair, bySkinColor, byHairColor) -> None:
    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    fCurAnimTime = 0.
    if m_pAvatar:
        pSobProxy = m_pAvatar.GetSobProxy()
        pCharacter = pSobProxy.GetPLMainEntity()
        fCurAnimTime = pCharacter.GetBaseCurrentAnimTime()
        DestroyAvatar()

    hSerialId = 1
    pAvatarInfo.uiSerialId = hSerialId += 1

    pPcTable = API_GetTableContainer().GetPcTable()
    pTblData = pPcTable.GetPcTbldat(byRace, byClass, byGender)
    pAvatarInfo.sCharPf.tblidx = pTblData.tblidx

    pAvatarInfo.sCharPf.sPcShape.byFace = byFace
    pAvatarInfo.sCharPf.sPcShape.byHair = byHair
    pAvatarInfo.sCharPf.sPcShape.byHairColor = byHairColor
    pAvatarInfo.sCharPf.sPcShape.bySkinColor = bySkinColor
    pAvatarInfo.sCharPf.bIsAdult = False


    pAvatarInfo.sCharPf.curLp = 100

    pAvatarInfo.sCharPf.wCurEP = 100

    pAvatarInfo.sCharPf.curAP = 450000

    pAvatarInfo.sCharPf.wCurRP = 100

    pAvatarInfo.sCharPf.byLevel = 1
    pAvatarInfo.sCharPf.dwCurExp = 1

    pAvatarInfo.bySkillCount = 0
    pAvatarInfo.byHTBCount = 0
    pAvatarInfo.sCharState.sCharStateBase.vCurLoc.x = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurLoc.y = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurLoc.z = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurDir.x = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurDir.y = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurDir.z = 1.0
    pAvatarInfo.sCharState.sCharStateBase.byStateID = CHARSTATE_STANDING

    pAvatarInfo.sOldWorldInfo.tblidx = 0
    pAvatarInfo.sOldWorldInfo.worldID = 0

    pAvatarInfo.sWorldInfo.tblidx = 0
    pAvatarInfo.sWorldInfo.worldID = 0

    # Newbie Item Create
    pNewbieTable = API_GetTableContainer().GetNewbieTable()
    pNewbieTblData = sNEWBIE_TBLDAT( pNewbieTable.GetNewbieTbldat(byRace, byClass) )
    NTL_ASSERT(pNewbieTblData, "CLobbyStage::CreateDummyAvatar, Not exist Newbie table data of race : " << byRace << " and class : " << byClass)

    pAvatarInfo.wItemCount = 0
    for i in range(0, NTL_MAX_NEWBIE_ITEM):
        if pNewbieTblData.aitem_Tblidx[i] == INVALID_TBLIDX:
            continue

        if pNewbieTblData.abyPos[i] == EQUIP_SLOT_TYPE_UNKNOWN:
            continue

        pItemTbl = API_GetTableContainer().GetItemTable().FindData(pNewbieTblData.aitem_Tblidx[i])
        NTL_ASSERT(pItemTbl, "CLobbyStage::CreateDummyAvatar, item tblidx : " << pNewbieTblData.aitem_Tblidx[i] << " does not exist")

        if pItemTbl.byEquip_Type == EQUIP_SLOT_TYPE_UNKNOWN:  # do not create items that can not be equiped
            continue

        pAvatarInfo.sItemPf[pAvatarInfo.wItemCount].handle = hSerialId += 1
        pAvatarInfo.sItemPf[pAvatarInfo.wItemCount].tblidx = pNewbieTblData.aitem_Tblidx[i]
        pAvatarInfo.sItemPf[pAvatarInfo.wItemCount].byPlace = CONTAINER_TYPE_EQUIP
        pAvatarInfo.sItemPf[pAvatarInfo.wItemCount].byPos = pNewbieTblData.abyPos[i]
        pAvatarInfo.sItemPf[pAvatarInfo.wItemCount].byStackcount = 1
        pAvatarInfo.sItemPf[pAvatarInfo.wItemCount].byRank = pItemTbl.byRank
        pAvatarInfo.sItemPf[pAvatarInfo.wItemCount].byCurDur = pItemTbl.byDurability
        pAvatarInfo.sItemPf[pAvatarInfo.wItemCount].sOptionSet.Init()
        pAvatarInfo.sItemPf[pAvatarInfo.wItemCount].byRestrictState = ITEM_RESTRICT_STATE_TYPE_NONE
        pAvatarInfo.sItemPf[pAvatarInfo.wItemCount].bNeedToIdentify = False
        pAvatarInfo.sItemPf[pAvatarInfo.wItemCount].byGrade = 0
        pAvatarInfo.wItemCount += 1

    m_pAvatar = CNtlSobAvatar(CNtlSLEventGenerator.SobAvatarCreate(SLCLASS_AVATAR, pAvatarInfo.uiSerialId, pAvatarInfo.sCharState))

    if m_pAvatar:
        m_pAvatar.SetPosition(m_vAvatarPos)
        m_pAvatar.SetAngleY(m_fAvatarAngleY)
        pCharacterEntity = m_pAvatar.GetSobProxy().GetPLMainEntity()
        pCharacterEntity.SetBaseCurrentAnimTime(fCurAnimTime)
        m_pAvatar.GetSobProxy().AddWorld()

    GetCharStageState().SetReadyModel(True)

def CreateDownLoadAvatar(self, pCharInfo) -> None:
    pPcTable = API_GetTableContainer().GetPcTable()
    pTblData = pPcTable.GetPcTbldat(pCharInfo.byRace, pCharInfo.byClass, pCharInfo.byGender)

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    fCurAnimTime = 0.
    uiAnimKey = NML_IDLE_LOOP

    if m_pAvatar:
        pSobProxy = m_pAvatar.GetSobProxy()
        pCharacter = pSobProxy.GetPLMainEntity()
        fCurAnimTime = pCharacter.GetBaseCurrentAnimTime()
        uiAnimKey = pCharacter.GetCurBaseAnimKey()

        DestroyAvatar()

    pAvatarInfo.sCharPf.tblidx = pTblData.tblidx
    pAvatarInfo.uiSerialId = pCharInfo.charId

    hSerialId = pAvatarInfo.uiSerialId
    hSerialId = hSerialId += 1

    pAvatarInfo.sCharPf.sPcShape.byFace = pCharInfo.byFace
    pAvatarInfo.sCharPf.sPcShape.byHair = pCharInfo.byHair
    pAvatarInfo.sCharPf.sPcShape.byHairColor = pCharInfo.byHairColor
    pAvatarInfo.sCharPf.sPcShape.bySkinColor = pCharInfo.bySkinColor
    pAvatarInfo.sCharPf.bIsAdult = pCharInfo.bIsAdult


    pAvatarInfo.sCharPf.curLp = 100
    pAvatarInfo.sCharPf.wCurEP = 100
    pAvatarInfo.sCharPf.wCurRP = 100

    pAvatarInfo.sCharPf.byLevel = 1
    pAvatarInfo.sCharPf.dwCurExp = 1

    pAvatarInfo.sCharState.sCharStateBase.vCurLoc.x = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurLoc.y = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurLoc.z = 0.0

    pAvatarInfo.sCharState.sCharStateBase.vCurDir.x = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurDir.y = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurDir.z = 1.0

    pAvatarInfo.wItemCount = 0
    pAvatarInfo.bySkillCount = 0
    pAvatarInfo.byHTBCount = 0

    pAvatarInfo.sCharState.sCharStateBase.vCurLoc.x = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurLoc.y = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurLoc.z = 0.0

    pAvatarInfo.sCharState.sCharStateBase.vCurDir.x = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurDir.y = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurDir.z = 1.0
    pAvatarInfo.sCharState.sCharStateBase.byStateID = CHARSTATE_STANDING

    pAvatarInfo.sOldWorldInfo.tblidx = 0
    pAvatarInfo.sOldWorldInfo.worldID = 0

    pAvatarInfo.sWorldInfo.tblidx = 0
    pAvatarInfo.sWorldInfo.worldID = 0

    pAvatarInfo.wItemCount = 0
    for i in range(0, EQUIP_SLOT_TYPE_COUNT):
        if pCharInfo.sItem[i].tblidx == INVALID_TBLIDX:
            continue

        pItemTblData = API_GetTableContainer().GetItemTable().FindData(pCharInfo.sItem[i].tblidx)
        if pItemTblData == None or EQUIP_TYPE_FIRST > pItemTblData.byEquip_Type or EQUIP_TYPE_LAST < pItemTblData.byEquip_Type:
            continue

        pAvatarInfo.sItemPf[pAvatarInfo.wItemCount].handle = hSerialId += 1
        pAvatarInfo.sItemPf[pAvatarInfo.wItemCount].tblidx = pCharInfo.sItem[i].tblidx
        pAvatarInfo.sItemPf[pAvatarInfo.wItemCount].byPlace = CONTAINER_TYPE_EQUIP
        pAvatarInfo.sItemPf[pAvatarInfo.wItemCount].byPos = i
        pAvatarInfo.sItemPf[pAvatarInfo.wItemCount].byStackcount = (BYTE)1
        pAvatarInfo.sItemPf[pAvatarInfo.wItemCount].byRank = pCharInfo.sItem[i].byRank
        pAvatarInfo.sItemPf[pAvatarInfo.wItemCount].byCurDur = 100  # 여기는 채워 넣으시면 됩니다.
        pAvatarInfo.sItemPf[pAvatarInfo.wItemCount].sOptionSet.Init()
        pAvatarInfo.sItemPf[pAvatarInfo.wItemCount].byRestrictState = ITEM_RESTRICT_STATE_TYPE_NONE
        pAvatarInfo.sItemPf[pAvatarInfo.wItemCount].bNeedToIdentify = False
        pAvatarInfo.sItemPf[pAvatarInfo.wItemCount].byGrade = pCharInfo.sItem[i].byGrade
        pAvatarInfo.wItemCount += 1

    m_pAvatar = CNtlSobAvatar(CNtlSLEventGenerator.SobAvatarCreate(SLCLASS_AVATAR, pAvatarInfo.uiSerialId, pAvatarInfo.sCharState))

    if m_pAvatar:
        m_pAvatar.SetPosition(m_vAvatarPos)
        m_pAvatar.SetAngleY(m_fAvatarAngleY)
        pCharacterEntity = m_pAvatar.GetSobProxy().GetPLMainEntity()
        pCharacterEntity.SetBaseCurrentAnimTime(fCurAnimTime)
        #		m_pAvatar->GetSobProxy()->AddWorld();

        m_pAvatar.SetGuildDogiColorIndex( pCharInfo.sDogi.byGuildColor )
        m_pAvatar.SetDojoDogiColorIndex( pCharInfo.sDogi.byDojoColor )

        Logic_SetDogiItemColor(m_pAvatar, m_pAvatar.GetRealDogiColorIndex(), False, True)

    GetCharStageState().SetReadyModel(True)

def TeleportStage(self) -> None:
    # World占쏙옙 Positon 占쏙옙占쏙옙占쏙옙 占싼뱄옙占쏙옙 2占쏙옙 占쏙옙占쏙옙占쏙옙 占실몌옙
    # World의 Entity에 문제가 생기므로 Avatar를 기준으로
    # ��� Avatar�� ��ġ�� ������ ���� ��츸 ��ġ ������ �Ѵ�( by HoDong )
    if m_vAvatarPos.x != m_vAvatarUpdatePos.x or m_vAvatarPos.y != m_vAvatarUpdatePos.y or m_vAvatarPos.z != m_vAvatarUpdatePos.z:
        m_pWorldEntity.SetPortalPosition(m_vAvatarPos)
        m_pWorldEntity.SetPlayerPosition(m_vAvatarPos)
        m_pWorldEntity.Update(0.8)
        API_PL_CameraLookAt(CNtlPLGlobal.m_RwCamera, m_vCameraPos, m_vCameraPosAt)

        m_vAvatarUpdatePos = m_vAvatarPos

def DestroyAvatar(self) -> None:
    if m_pAvatar:
        pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
        CNtlSLEventGenerator.SobDelete(pAvatarInfo.uiSerialId)
        m_pAvatar = None
        GetNtlSLGlobal().SetSobAvatar(None)

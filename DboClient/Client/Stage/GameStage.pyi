# -*- coding: utf-8 -*-
"""
DboClient/Client/Stage/GameStage.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Stage/GameStage.h` (169 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: GameStage.h
# Author		: HyungSuk, Jang
# Copyright	: (占쏙옙)NTL
# Date			: 2005. 8. 17
# Abstract		: Game stage class
#
# Desc         :
#


# #ifndef __GAME_STAGE_H__  (preprocessor? i barely know her)
__GAME_STAGE_H__ = True

from NtlStage import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from InputHandler import *  # noqa: F403 (it is fine)
from eventtimer import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlCharsetPrint import *  # noqa: F403 (it is fine)

from AvatarController import *  # noqa: F403 (it is fine)

CNtlPLWorldEntity = object  # forward declaration (python: "what is a forward declaration")
CGameGuiGroup = object  # forward declaration (python: "what is a forward declaration")
CNtlGameCameraManager = object  # forward declaration (python: "what is a forward declaration")
CDboTSCMain = object  # forward declaration (python: "what is a forward declaration")
CGameStageState = object  # forward declaration (python: "what is a forward declaration")
CGameLoadingThread = object  # forward declaration (python: "what is a forward declaration")
CGameLoadingScene = object  # forward declaration (python: "what is a forward declaration")
CGameTeleportScene = object  # forward declaration (python: "what is a forward declaration")

class CGameStage(CNtlStage, RWS.CEventHandler):
    # public:  (we are all consenting adults here)

    class EGameUpdateType(IntEnum):
        EGUT_GAME_ENTER_LOADING = auto()
        EGUT_GAME_TELEPORT_LOADING = auto()
        EGUT_GAME_IDLE = auto()

    # private:  (we are all consenting adults here)

    self.m_pTSCMain: "CDboTSCMain" = None
    self.m_pAvatar: "CNtlSobAvatar" = None
    self.m_AvatarController: "CAvatarController" = None
    self.m_pGuiGroup: "CGameGuiGroup" = None
    self.m_pStageState: "CGameStageState" = None

    self.m_pLoadingThread: "CGameLoadingThread" = None  # thread loading
    self.m_pLoadingScene: "CGameLoadingScene" = None
    self.m_pTeleportScene: "CGameTeleportScene" = None

    self.m_hKeyboardDown: "INPUT_HANDLE" = None

    # charset print
    self.m_hCharsetAvatarPos: "CHARSET_HANDLE" = None
    self.m_hCharsetAvatarDir: "CHARSET_HANDLE" = None
    self.m_hCharsetAvatarFightingMode: "CHARSET_HANDLE" = None
    self.m_hCharsetAvatarAirMode: "CHARSET_HANDLE" = None
    self.m_hCharsetAvatarMoveSpeed: "CHARSET_HANDLE" = None
    self.m_hCharsetAvatarAttackSpeed: "CHARSET_HANDLE" = None
    self.m_hCharsetAvatarState: "CHARSET_HANDLE" = None

    self.m_hCharsetFieldIdx: "CHARSET_HANDLE" = None
    self.m_hCharsetSectorIdx: "CHARSET_HANDLE" = None
    self.m_hCharsetAvatarAngle: "CHARSET_HANDLE" = None
    self.m_hCharsetPlayerCount: "CHARSET_HANDLE" = None
    self.m_hCharsetMonsterCount: "CHARSET_HANDLE" = None

    self.m_hCharsetTargetLoc: "CHARSET_HANDLE" = None
    self.m_hCharsetTargetDir: "CHARSET_HANDLE" = None
    self.m_hCharsetTargetMoveSpeed: "CHARSET_HANDLE" = None
    self.m_hCharsetTargetAttackSpeed: "CHARSET_HANDLE" = None
    self.m_hCharsetTargetState: "CHARSET_HANDLE" = None
    self.m_hCharsetFightingMode: "CHARSET_HANDLE" = None
    self.m_hCharsetAirMode: "CHARSET_HANDLE" = None

    # woody1019
    self.m_pWorldEntity: "CNtlPLWorldEntity" = None

    self.m_eUpdageType: "EGameUpdateType" = None
    self.m_bCheckResourceScheduling: "RwBool" = None
    self.m_bWorldReady: "RwBool" = None
    self.m_bAvatarReady: "RwBool" = None
    self.m_bCharReadyCommunityServer: "RwBool" = None
    self.m_bWorldChange: "RwBool" = None

    # public:  (we are all consenting adults here)
    # Multi thread loading
    # ���� �����尡 ȣ���ϴ� �Լ�
    # �뵵 : ������ ������ �ε��� �����ϱ� �� ���� �۾��� �����Ѵ�
    def PreMutiThreadLoading(self) -> None: ...
    # ������ �ε� �����尡 ȣ���ϴ� �Լ�
    # �뵵 : �����带 �̿��� ������ �ε��� �����Ѵ�
    def MutiThreadLoading(self) -> None: ...
    # ���� �����尡 ȣ���ϴ� �Լ�
    # �뵵 : ������ ������ �ε� �� ���� �۾��� �����Ѵ�
    def PostMutiThreadLoading(self) -> None: ...

    def PostRender(self) -> None: ...

    # protected:  (we are all consenting adults here)

    # woody1019
    def CreateWorld(self, vAvatarPos) -> None: ...
    def UpdateWorld(self, vAvatarPos) -> None: ...
    def DeleteWorld(self) -> None: ...

    def AvatarCreate(self) -> None: ...
    def AvatarReCreate(self) -> None: ...
    def IsAvatarCreate(self) -> "RwBool": ...
    def IsAvatarReCreate(self) -> "RwBool": ...
    def GetUpdateWorldPosition(self) -> "RwV3d": ...
    def LoadingEndProc(self) -> None: ...

    #----------------------------
    # update

    def UpdateGameEnterLoading(self, fElapsed) -> None: ...
    def UpdateGameIdle(self, fElapsed) -> None: ...
    def UpdateGameTeleportLoading(self, fElapsed) -> None: ...

    def UpdateLoadingScene(self, fElapsed) -> None: ...
    def UpdateLoadingThread(self, fElapsed) -> "RwBool": ...
    def UpdateGameEnterLoadingSchedulingWorld(self, fElapsed) -> None: ...

    def UpdateTeleportLoadingNoneScene(self, fElapsed) -> None: ...
    def UpdateTeleportLoadingReadyScene(self, fElapsed) -> None: ...
    def UpdateTeleportLoadingTeleportScene(self, fElapsed) -> None: ...
    def UpdateTeleportLoadingLoadEndScene(self, fElapsed) -> None: ...
    def UpdateTeleportLoadingSpawnReadyScene(self, fElapsed) -> None: ...
    def UpdateTeleportLoadingLoadFinishScene(self, fElapsed) -> None: ...

    def UpdateSoundListener(self) -> None: ...  #/< 占쏙옙황占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占십몌옙 占쏙옙占쏙옙占싼댐옙.

    def UpdateDebugDisplay(self, fElapsed) -> None: ...

    # event handler
    def EventProcUpdateTick(self, fElapsed) -> None: ...
    def EventProcWorldChange(self, bWorldChange) -> None: ...

    def ResetGui(self) -> None: ...

    # public:  (we are all consenting adults here)

    # avooo
    def IsActiveLoadingScene(self) -> "RwBool": ...

    # public:  (we are all consenting adults here)

    def __init__(self, pStageName): ...
    def __del__(self): ...

    def Create(self) -> "bool": ...
    def Destroy(self) -> None: ...

    def HandleEvents(self, pMsg) -> None: ...

    # input
    def KeyboardDownHandler(self, uiKeyData) -> "int": ...

# #endif

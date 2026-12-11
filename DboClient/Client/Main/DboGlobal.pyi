# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboGlobal.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Main/DboGlobal.h` (339 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: Global.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 9. 14
# Abstract		: DBO global.h
#
# Desc         :
#

# #ifndef __DBO_GLOBAL_H__  (preprocessor? i barely know her)
__DBO_GLOBAL_H__ = True

from set import *  # noqa: F403 (it is fine)
from NtlClientNet import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)
from NtlService import *  # noqa: F403 (it is fine)
from NtlPacketCU import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from DboPacketHandler import *  # noqa: F403 (it is fine)
from DboPacketGenerator import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSlEvent import *  # noqa: F403 (it is fine)
from DBOUIConfig import *  # noqa: F403 (it is fine)

# ChattingFilter
from SayFilter import *  # noqa: F403 (it is fine)

sm_cameraMoveCount = 0

# typedef void (*CallbackLoadContract)(const RwChar* pFileName, void** pData, int* iSize)
g_fnCallback_LoadContract: "CallbackLoadContract" = None

def LinkLoadContract(fn) -> None: ...
def UnLinkLoadContract() -> None: ...


CNtlClientNet = object  # forward declaration (python: "what is a forward declaration")
CNtlSobAvatar = object  # forward declaration (python: "what is a forward declaration")

dMAX_SIZE_DEV_FUNC_ARRAY = (DBO_ALLOWED_FUNC_FOR_DEV_COUNT/8 + 1)

# config data
@dataclass  # was a struct
class SConfigData:
    self.strAddr: "str" = None  # account server ip address(해킹의 문제로 하드코딩을 고려한다?)
    self.dwPort: "DWORD" = None  # account server ip port(해킹의 문제로 하드코딩을 고려한다?)
    self.strBugTrapServerIP: "str" = None
    self.dwBugTrapServerPort: "DWORD" = None
    self.strBugTrapFolder: "str" = None
    self.strLocalize: "str" = None

    def __init__(self):
        strBugTrapFolder = "DBOG Client"

@dataclass  # was a struct
class _SConnectAtomic:
    class AnonymousEnum9921(IntEnum):
        SOCKET_STATE_DISCONNECT = auto()
        SOCKET_STATE_CONNECT = auto()
        SOCKET_STATE_DISCONNECT_REQ = auto()

    self.hSocket: "HSERVER" = None
    self.byConnState: "RwUInt8" = None
    self.chServerIP = [None] * NTL_MAX_LENGTH_OF_IP+1  # was RwChar[NTL_MAX_LENGTH_OF_IP+1]
    self.wServerPort: "RwUInt16" = None
    self.chAuthKey = [None] * NTL_MAX_SIZE_AUTH_KEY+1  # was RwChar[NTL_MAX_SIZE_AUTH_KEY+1]
    self.bBanishment: "RwBool" = None  #/< 운영상의 제재를 당했는지 여부

    def Init(self) -> None:
        hSocket = INVALID_HSERVER
        byConnState = SOCKET_STATE_DISCONNECT
        memset(chServerIP, 0, len(RwChar)*(NTL_MAX_LENGTH_OF_IP+1))
        wServerPort = 0
        memset(chAuthKey, 0, len(RwChar)*(NTL_MAX_SIZE_AUTH_KEY+1))
        bBanishment = False



@dataclass  # was a struct
class _SCharServerInfo:
    self.chServerIP = [None] * NTL_MAX_LENGTH_OF_IP + 1  # was RwChar[NTL_MAX_LENGTH_OF_IP + 1]
    self.wServerPort: "RwUInt16" = None
    self.uiLoad: "RwUInt32" = None

# network connect info
@dataclass  # was a struct
class _SConnectData:
    self.sAuthCon: "SConnectAtomic" = None
    self.sCharCon: "SConnectAtomic" = None
    self.sGameCon: "SConnectAtomic" = None
    self.sChatCon: "SConnectAtomic" = None

    # character server 종류.
    ListCharServer = list
    self.listCharServer: "ListCharServer" = None

    #uuid
    self.uiAccountId: "RwUInt32" = None
    self.byLastServerFarmID: "RwUInt8" = None

    self.bChangingGameServer: "RwBool" = None

    # Dev func 정보
    self.m_acAllowFuncForDev = [None] * dMAX_SIZE_DEV_FUNC_ARRAY  # was RwChar[dMAX_SIZE_DEV_FUNC_ARRAY]

    def Init(self) -> None: ...
    def Destroy(self) -> None: ...

    def ResetCharacterServer(self) -> None: ...
    def AddCharacterServer(self, pServerIP, wServerPort, uiLoad) -> None: ...
    def PopCharacterServer(self, pInfo) -> "RwBool": ...



# user info
@dataclass  # was a struct
class _SUserData:
    self.wchUserID = [None] * NTL_MAX_SIZE_USERID+1  # was WCHAR[NTL_MAX_SIZE_USERID+1]  # user id
    self.wchPassword = [None] * NTL_MAX_SIZE_USERPW+1  # was WCHAR[NTL_MAX_SIZE_USERPW+1]  # user password

    def Init(self) -> None:
        Clear()

    def Clear(self) -> None:
        memset(wchUserID, 0, len(WCHAR)*(NTL_MAX_SIZE_USERID+1))
        memset(wchPassword, 0, len(WCHAR)*(NTL_MAX_SIZE_USERPW+1))


# game data
@dataclass  # was a struct
class _SGameData:
    self.bChatMode: "RwBool" = None
    self.bFirstWorldEnter: "RwBool" = None  #/< 처음으로 world에 진입하는가?
    self.bInputActive: "RwBool" = None
    self.bDebugDisplay: "RwBool" = None
    self.hAskedPCSerial: "SERIAL_HANDLE" = None  #/< 뭔가를 질문해온 PC의 핸들
    self.hCommunityTargetSerial: "SERIAL_HANDLE" = None  #/< 커뮤니티 단계에서 선택(타겟팅)한 PC의 핸들
    self.bAvatarReCreate: "RwBool" = None  #/< 다른 물리적 game server로 진입할 때 avatar를 삭제하고 다시 생성한다.

    def Init(self) -> None:
        bChatMode = False
        bFirstWorldEnter = True
        bInputActive = True
        bDebugDisplay = True  # FALSE;
        hAskedPCSerial = INVALID_SERIAL_ID
        hCommunityTargetSerial = INVALID_SERIAL_ID
        bAvatarReCreate = False


# Dragonball scramble state of the current game server
@dataclass  # was a struct
class sDBSCRAMBLE_INFO:
    self.bSeason: "RwBool" = None  #/< scramble is running on this channel
    self.bBallLocation: "RwBool" = None  #/< avBallLoc is valid
    self.avBallLoc = [None] * NTL_ITEM_MAX_DRAGONBALL  # was RwV3d[NTL_ITEM_MAX_DRAGONBALL]  #/< ball on the ground or its carrier. index 0 = 1 star ball

    def Reset(self) -> None:
        ZeroMemory(self, len(sDBSCRAMBLE_INFO))

@dataclass  # was a struct
class sContractInfo:
    self.pcContract: "char" = None
    self.pwcContract: "WCHAR" = None
    self.pwcRealContract: "WCHAR" = None
    self.uiContractVersion: "RwInt32" = None
    self.bAcceptGameContract: "RwBool" = None  #/< 약관 수락 여부


#//////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////

class CDboGlobal:
    # private:  (we are all consenting adults here)

    self.m_pInstance: "CDboGlobal" = None

    # private:  (we are all consenting adults here)

    #
    # screen size 변수.
    self.m_uiScreenWidth: "RwUInt32" = None
    /** screen width */
    self.m_uiScreenHeight: "RwUInt32" = None
    /** screen height */

    #
    # game lobby 간략 정보
    self.m_byPostSelectedServerHandle: "RwUInt8" = None
    /** 이전에 선택된 서버의 핸들 */
    self.m_bySelectedServerHandle: "RwUInt8" = None
    /** 현재 선택된 서버의 핸들 */
    self.m_bySelectedCharIndex: "RwUInt8" = None
    /** 선택된 캐릭터 인덱스 */

    #
    # game data  처리 변수.
    self.m_sUser: "SUserData" = None
    /** dbo user data */
    self.m_sConfig: "SConfigData" = None
    /** dbo config data */
    self.m_sConnect: "SConnectData" = None
    /** dbo network connect data */
    self.m_sGame: "SGameData" = None
    /** dbo game data */

    # 드래곤볼 컬렉션 기간 정보 구조체
    self.m_sDBCSheduleInfo: "SNtlEventDBCSchedule_Info" = None

    self.m_sDBScrambleInfo: "sDBSCRAMBLE_INFO" = None

    #
    # network lib 변수.
    self.m_pNetwork: "CNtlClientNet" = None
    /** network lib */

    #
    # packet 처리 변수.

    self.m_pLoginNetSender: "CNtlNetSender" = None
    /** login network sender */
    self.m_pLobbyNetSender: "CNtlNetSender" = None
    /** lobby network sender */
    self.m_pGameNetSender: "CNtlNetSender" = None
    /** game network sender */
    self.m_pChatNetSender: "CNtlNetSender" = None
    /** chatting network sender */

    self.m_pLoginPacketGenerator: "CLoginPacketGenerator" = None
    /** login packet generator */
    self.m_pLobbyPacketGenerator: "CLobbyPacketGenerator" = None
    /** lobby packet generator */
    self.m_pGamePacketGenerator: "CGamePacketGenerator" = None
    /** game packet generator */
    self.m_pChatPacketGenerator: "CChatPacketGenerator" = None
    /** chatting packet generator */

    self.m_pDBOUIConfig: "CDBOUIConfig" = None  #/< DBO UI Config 정보 객체 (2007.11.15 by agebreak)

    self.m_pContractInfo: "sContractInfo" = None
    self.m_bEnterTutorial: "RwBool" = None
    /** 튜토리얼 진입 인터페이스에서 취소 버튼을 눌러 게임에 진입시 */
    self.m_bDirectionFirstConnect: "RwBool" = None
    /** 처음 접속해서 연출을 보여줄 것인지 여부 */

    # private:  (we are all consenting adults here)

    def LoadConfigOptions(self, pFileName) -> "RwBool": ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CDboGlobal": ...

    def Create(self, hWnd) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Reset(self) -> None: ...

    # public:  (we are all consenting adults here)

    def SetScreenSize(self, uiWidth, uiHeight) -> None:
        m_uiScreenWidth = uiWidth, m_uiScreenHeight = uiHeight
    def GetScreenWidth(self) -> "RwUInt32":
        return m_uiScreenWidth
    def GetScreenHeight(self) -> "RwUInt32":
        return m_uiScreenHeight

    def LoadingContractInfo(self) -> None: ...

    #
    # game data  처리 함수.
    def GetUserData(self) -> "SUserData":
        return &m_sUser
    def GetConfigData(self) -> "SConfigData":
        return &m_sConfig
    def GetConnectData(self) -> "SConnectData":
        return &m_sConnect
    def GetGameData(self) -> "SGameData":
        return &m_sGame

    # 드래곤볼 컬렉션 정보 처리 함수
    def SetDBCScheduleInfo(self, sDBCScheduleInfo) -> None:
        m_sDBCSheduleInfo = sDBCScheduleInfo
    def GetDBCScheduleInfo(self) -> "SNtlEventDBCSchedule_Info":
        return &m_sDBCSheduleInfo

    def GetDBScrambleInfo(self) -> "sDBSCRAMBLE_INFO":
        return &m_sDBScrambleInfo

    #
    # packet 처리 함수.
    def GetNetwork(self) -> "CNtlClientNet":
        return m_pNetwork
    def GetLoginPacketGenerator(self) -> "CLoginPacketGenerator":
        return m_pLoginPacketGenerator
    def GetLobbyPacketGenerator(self) -> "CLobbyPacketGenerator":
        return m_pLobbyPacketGenerator
    def GetGamePacketGenerator(self) -> "CGamePacketGenerator":
        return m_pGamePacketGenerator
    def GetChatPacketGenerator(self) -> "CChatPacketGenerator":
        return m_pChatPacketGenerator

    #
    #

    def SetCommunityTarget(self, hSerial) -> None:
        m_sGame.hCommunityTargetSerial = hSerial
    def GetCommunityTarget(self) -> "SERIAL_HANDLE":
        return m_sGame.hCommunityTargetSerial

    def SetAskedPCSerial(self, hSerial) -> None:
        m_sGame.hAskedPCSerial = hSerial
    def GetAskedPCSerial(self) -> "SERIAL_HANDLE":
        return m_sGame.hAskedPCSerial

    #
    # debug display
    def ToggleDebugDisplay(self) -> None:
        m_sGame.bDebugDisplay = not m_sGame.bDebugDisplay
    def IsDebugDisplay(self) -> "RwBool":
        return m_sGame.bDebugDisplay

    def GetDBOUIConfig(self) -> "CDBOUIConfig":  #/< DBO UI Config 객체를 반환한다.
        return m_pDBOUIConfig

    def SetEnterTutorial(self, bEnter) -> None:
        m_bEnterTutorial = bEnter
    def IsEnterTutorial(self) -> "RwBool":
        return m_bEnterTutorial

    def SetDirectionFirstConnect(self, bDirection) -> None:
        m_bDirectionFirstConnect = bDirection
    def IsDirectionFirstConnect(self) -> "RwBool":
        return m_bDirectionFirstConnect

    def SetGameContract(self, bAccept) -> None: ...
    def IsAcceptGameContract(self) -> "RwBool": ...
    def GetContractVersion(self) -> "RwUInt32": ...
    def GetContract(self) -> "WCHAR": ...

    def HaveFunction(self, eAllowFunc) -> "RwBool": ...

def GetDboGlobal() -> "CDboGlobal":
    return CDboGlobal.GetInstance()

# #endif

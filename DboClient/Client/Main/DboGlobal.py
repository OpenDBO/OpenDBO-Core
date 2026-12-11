# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboGlobal.py

Python module, lovingly hand-ported from `DboClient/Client/Main/DboGlobal.cpp` (453 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)

# shared
from NtlClientNet import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# simulation
from NtlNetSender import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobStatusAnimSyncManager import *  # noqa: F403 (it is fine)
from NtlNetSender import *  # noqa: F403 (it is fine)

# dbo
from DboDef import *  # noqa: F403 (it is fine)
from DboVirtualServer import *  # noqa: F403 (it is fine)
from DumpCommand import *  # noqa: F403 (it is fine)
from PacketProc import *  # noqa: F403 (it is fine)

CDboGlobal* CDboGlobal.m_pInstance = 0

dCONTRACT_FILE = "script\\Contract.htm"


g_fnCallback_LoadContract = None

def LinkLoadContract(fn) -> None:
    g_fnCallback_LoadContract = fn

def UnLinkLoadContract() -> None:
    g_fnCallback_LoadContract = None


def Init(self) -> None:
    bChangingGameServer = False

    sAuthCon.Init()
    sCharCon.Init()
    sGameCon.Init()
    sChatCon.Init()

    listCharServer.clear()

def Destroy(self) -> None:
    ResetCharacterServer()

def ResetCharacterServer(self) -> None:
    pInfo: "SCharServerInfo" = None
    it: "ListCharServer.iterator" = None

    for it in range(listCharServer.begin(), listCharServer.end()):
        pInfo = (*it)
        NTL_DELETE(pInfo)

    listCharServer.clear()

def AddCharacterServer(self, pServerIP, wServerPort, uiLoad) -> None:
    pAddInfo = NTL_NEW SCharServerInfo

    strcpy_s(pAddInfo.chServerIP, pServerIP)
    pAddInfo.wServerPort = wServerPort
    pAddInfo.uiLoad = uiLoad

    listCharServer.push_back(pAddInfo)

def PopCharacterServer(self, pInfo) -> "RwBool":
    if listCharServer.size() == 0:
        return False

    pBestInfo = None

    uiLoad = 1000000000
    it: "ListCharServer.iterator" = None
    itbest: "ListCharServer.iterator" = None
    for it in range(listCharServer.begin(), listCharServer.end()):
        if (*it).uiLoad < uiLoad:
            itbest = it
            pBestInfo = (*it)

    listCharServer.erase(itbest)
    memcpy(pInfo, pBestInfo, len(SCharServerInfo))

    NTL_DELETE(pBestInfo)

    return True

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_bySelectedServerHandle(INVALID_SERVERFARMID)
    ,m_byPostSelectedServerHandle(INVALID_SERVERFARMID)
,m_pNetwork(None)
,m_pLoginNetSender(None)
,m_pLobbyNetSender(None)
,m_pGameNetSender(None)
,m_pChatNetSender(None)
,m_pLoginPacketGenerator(None)
,m_pLobbyPacketGenerator(None)
,m_pGamePacketGenerator(None)
,m_pChatPacketGenerator(None)
,m_bySelectedCharIndex(INVALID_BYTE)
,m_bEnterTutorial(False)
,m_bDirectionFirstConnect(False)
,m_pDBOUIConfig(None)
,m_pContractInfo(None)
    NTL_PRE(m_pInstance == 0)
    m_pInstance = self

    m_sUser.Init()
    memset(m_sConfig, 0, len(SConfigData))
    ZeroMemory(m_sDBCSheduleInfo, len(SNtlEventDBCSchedule_Info))
    m_sDBScrambleInfo.Reset()
    m_sConnect.Init()
    m_sGame.Init()

def __del__(self):
    if m_pContractInfo:
        NTL_ARRAY_DELETE(m_pContractInfo.pcContract)
        NTL_ARRAY_DELETE(m_pContractInfo.pwcContract)
        NTL_DELETE(m_pContractInfo)

    m_sConnect.Destroy()

def GetInstance(self) -> "CDboGlobal":
    return m_pInstance

def Create(self, hWnd) -> "RwBool":
    NTL_FUNCTION("CDboGlobal::Create")

    m_pNetwork = NTL_NEW CNtlClientNet
    if not m_pNetwork.Create(None, NetworkEventHander, NetworkLogCallback):
        DBO_FAIL("Fail create client network")
        NTL_RETURN(False)

    if not LoadConfigOptions("ConfigOptions.xml"):
        DBO_FAIL("Fail load ConfigOptions.xml")
        NTL_RETURN(False)

    # #ifdef NET_SERVER_SYNC  (preprocessor? i barely know her)

    m_pLoginNetSender = NTL_NEW CNtlNetSender
    m_pLobbyNetSender = NTL_NEW CNtlNetSender
    m_pGameNetSender = NTL_NEW CNtlNetSender
    m_pChatNetSender = NTL_NEW CNtlNetSender

    # #else

    m_pLoginNetSender = NTL_NEW CNtlVirtualNetSender
    m_pLobbyNetSender = NTL_NEW CNtlVirtualNetSender
    m_pGameNetSender = NTL_NEW CNtlVirtualNetSender
    m_pChatNetSender = NTL_NEW CNtlVirtualNetSender

    CNtlVirtualNetSender.SetVirtualNetSenderFunction(DboVirtualNetSenderFunc)

    # #endif

    # net sender callback  등록.
    CNtlNetSender.LinkNotifySendPacketFunc(CallbackNetSendPacket)

    # packet generator 생성.
    m_pLoginPacketGenerator = NTL_NEW CLoginPacketGenerator(m_pLoginNetSender)
    m_pLobbyPacketGenerator = NTL_NEW CLobbyPacketGenerator(m_pLobbyNetSender)
    m_pGamePacketGenerator = NTL_NEW CGamePacketGenerator(m_pGameNetSender)
    m_pChatPacketGenerator = NTL_NEW CChatPacketGenerator(m_pChatNetSender)

    # packet handler register
    RegisterPacketHandler()

    # DBO UI Config
    m_pDBOUIConfig = NTL_NEW CDBOUIConfig()

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CDboGlobal::Create")

    NTL_DELETE(m_pDBOUIConfig)

    if m_pNetwork:
        NTL_DELETE(m_pNetwork)

    # network destroy
    UnRegisterPacketHandler()
    CNtlNetSender.UnLinkNotifySendPacket()

    if m_pLoginNetSender:
        NTL_DELETE(m_pLoginNetSender)

    if m_pLobbyNetSender:
        NTL_DELETE(m_pLobbyNetSender)

    if m_pGameNetSender:
        NTL_DELETE(m_pGameNetSender)

    if m_pChatNetSender:
        NTL_DELETE(m_pChatNetSender)

    # packet handler destroy

    if m_pLoginPacketGenerator:
        NTL_DELETE(m_pLoginPacketGenerator)

    if m_pLobbyPacketGenerator:
        NTL_DELETE(m_pLobbyPacketGenerator)

    if m_pGamePacketGenerator:
        NTL_DELETE(m_pGamePacketGenerator)

    if m_pChatPacketGenerator:
        NTL_DELETE(m_pChatPacketGenerator)

    NTL_RETURNVOID()

def Reset(self) -> None:
    m_sGame.Init()
    m_sDBScrambleInfo.Reset()


def LoadConfigOptions(self, pFileName) -> "RwBool":
    NTL_FUNCTION("CDboGlobal::LoadConfigOptions")

    doc: "CNtlXMLDoc" = None
    doc.Create()

    # xml doc load
    if doc.Load( pFileName ) == False:
        NTL_RETURN(False)

    chBuffer = [0,]

    # config operation을 얻어온다.
    pNode = doc.SelectSingleNode((char*)"/config_options/op")

    if not doc.GetTextWithAttributeName(pNode, "ver", chBuffer, 1024):
        NTL_RETURN(False)

    if not doc.GetTextWithAttributeName(pNode, "ip", chBuffer, 1024):
        NTL_RETURN(False)

    m_sConfig.strAddr.reserve(256)
    m_sConfig.strAddr = chBuffer

    if not doc.GetTextWithAttributeName(pNode, "port", chBuffer, 1024):
        NTL_RETURN(False)

    m_sConfig.dwPort = atoi(chBuffer)

    pNode.Release()

    # Bug Trap
    pNode = doc.SelectSingleNode("/config_options/BUGTRAP")
    if doc.GetTextWithAttributeName(pNode, "ip", chBuffer, 1024):
        m_sConfig.strBugTrapServerIP.reserve(256)
        m_sConfig.strBugTrapServerIP = chBuffer

    if doc.GetTextWithAttributeName(pNode, "port", chBuffer, 1024):
        m_sConfig.dwBugTrapServerPort = atoi(chBuffer)

    if doc.GetTextWithAttributeName(pNode, "folder", chBuffer, 1024):
        m_sConfig.strBugTrapFolder.reserve(256)
        m_sConfig.strBugTrapFolder = chBuffer

    pNode.Release()

    # localize

    pNode = doc.SelectSingleNode((char*)"/config_options/localize")

    if not doc.GetTextWithAttributeName(pNode, "folder", chBuffer, 1024):
        m_sConfig.strLocalize = "english"  # default english

    m_sConfig.strLocalize = chBuffer

    pNode.Release()

    NTL_RETURN(True)


def HaveFunction(self, eAllowFunc) -> "RwBool":
    return Logic_IsExistFlag(m_sConnect.m_acAllowFuncForDev, eAllowFunc, DBO_ALLOWED_FUNC_FOR_DEV_COUNT)

def LoadingContractInfo(self) -> None:
    if m_pContractInfo:
        return

    iSize = 0

    m_pContractInfo = NTL_NEW sContractInfo
    ZeroMemory(m_pContractInfo, len(m_pContractInfo))

    # The file must be saved as ANSI
    if g_fnCallback_LoadContract:
        pcData = None

        (*g_fnCallback_LoadContract)(dCONTRACT_FILE, (void**)&pcData, iSize)

        if not pcData:
            DBO_FAIL("Can not contract file of name : " << dCONTRACT_FILE)
            return

        m_pContractInfo.pcContract = NTL_NEW RwChar[iSize + 1]
        memcpy(m_pContractInfo.pcContract, pcData, len(RwChar)*iSize)
        m_pContractInfo.pcContract[iSize] = '\0'

        NTL_ARRAY_DELETE(pcData)
    else:
        fp: "FILE" = None
        fopen_s(fp, dCONTRACT_FILE, "rb")
        if not fp:
            DBO_FAIL("Can not contract file of name : " << dCONTRACT_FILE)
            return


        fseek(fp, 0, SEEK_END)
        iSize = ftell(fp)
        fseek(fp, 0, SEEK_SET)

        m_pContractInfo.pcContract = NTL_NEW char[iSize + 1]
        ZeroMemory(m_pContractInfo.pcContract, iSize + 1)
        fread(m_pContractInfo.pcContract, iSize, 1, fp )

        fclose(fp)

    m_pContractInfo.pwcContract = NTL_NEW wchar_t[iSize + 1]
    ZeroMemory(m_pContractInfo.pwcContract, len(wchar_t) * (iSize + 1))
    .MultiByteToWideChar(GetACP(), 0, m_pContractInfo.pcContract, -1, m_pContractInfo.pwcContract, iSize)

    # The version information is a 4-digit number
    awcVersionBuffer = [None] * 4  # was WCHAR[4]
    ZeroMemory(awcVersionBuffer, len(awcVersionBuffer))
    memcpy(awcVersionBuffer, m_pContractInfo.pwcContract, 4 * len(wchar_t))

    m_pContractInfo.uiContractVersion = _wtoi(awcVersionBuffer)
    m_pContractInfo.pwcRealContract = m_pContractInfo.pwcContract + 4

def SetGameContract(self, bAccept) -> None:
    if m_pContractInfo:
        m_pContractInfo.bAcceptGameContract = bAccept

def IsAcceptGameContract(self) -> "RwBool":
    if not m_pContractInfo:
        return False

    return m_pContractInfo.bAcceptGameContract

def GetContractVersion(self) -> "RwUInt32":
    if not m_pContractInfo:
        return 0

    return m_pContractInfo.uiContractVersion

def GetContract(self) -> "WCHAR":
    if not m_pContractInfo:
        return None

    return m_pContractInfo.pwcRealContract

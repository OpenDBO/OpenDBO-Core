# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/PacketProc.py

Python module, lovingly hand-ported from `DboClient/Client/Main/PacketProc.cpp` (325 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from PacketProc import *  # noqa: F403 (it is fine)

# shared
from NtlClientNet import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# simulation
from NtlNetSender import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)

# dbo
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DumpCommand import *  # noqa: F403 (it is fine)

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def NetworkLogCallback(pNetLog) -> None:
    ##ifndef NDEBUG

    str = "network lib : "
    str += pNetLog

    NtlLogFilePrint(str.c_str())

    ##endif

    # #ifdef  _ENABLE_PACKET_TRACE_  (preprocessor? i barely know her)
    GetDumpCmdManager().RecvNet(pNetLog)
    # #endif

def NetworkEventHander(hServer, nEvent) -> None:
    pConnectData = GetDboGlobal().GetConnectData()
    if hServer == pConnectData.sAuthCon.hSocket:
        match nEvent:
            case NETCLIENT_EVENT_CONNECTED:
                pNet = GetDboGlobal().GetNetwork()
                pLoginPackGenerator = GetDboGlobal().GetLoginPacketGenerator()
                pNetSender = pLoginPackGenerator.GetNetSender()
                pNetSender.SetData(pConnectData.sAuthCon.hSocket, pNet)

                pConnectData.sAuthCon.byConnState = SConnectAtomic.SOCKET_STATE_CONNECT

                CDboEventGenerator.LogInServerConnect(SERVER_CONNECT_TYPE_CONNENCT_SUCCESS)

                break
            case NETCLIENT_EVENT_CONNECT_FAIL:
                pConnectData.sAuthCon.byConnState = SConnectAtomic.SOCKET_STATE_DISCONNECT
                CDboEventGenerator.LogInServerConnect(SERVER_CONNECT_TYPE_CONNENCT_FAIL)
                break
            case NETCLIENT_EVENT_DISCONNECTED:
                if pConnectData.sAuthCon.byConnState == SConnectAtomic.SOCKET_STATE_CONNECT:
                    CDboEventGenerator.LogInServerConnect(SERVER_CONNECT_TYPE_CONNENCT_DISCONNECT)

                pConnectData.sAuthCon.byConnState = SConnectAtomic.SOCKET_STATE_DISCONNECT
                pConnectData.sAuthCon.hSocket = INVALID_HSERVER

                break
    elif hServer == pConnectData.sCharCon.hSocket:
        match nEvent:
            case NETCLIENT_EVENT_CONNECTED:
                pNet = GetDboGlobal().GetNetwork()
                pLobbyPackGenerator = GetDboGlobal().GetLobbyPacketGenerator()
                pNetSender = pLobbyPackGenerator.GetNetSender()
                pNetSender.SetData(pConnectData.sCharCon.hSocket, pNet)

                pConnectData.sCharCon.byConnState = SConnectAtomic.SOCKET_STATE_CONNECT

                CDboEventGenerator.LobbyServerConnect(SERVER_CONNECT_TYPE_CONNENCT_SUCCESS)

                break
            case NETCLIENT_EVENT_CONNECT_FAIL:
                pConnectData.sCharCon.byConnState = SConnectAtomic.SOCKET_STATE_CONNECT
                CDboEventGenerator.LobbyServerConnect(SERVER_CONNECT_TYPE_CONNENCT_FAIL)
                break
            case NETCLIENT_EVENT_DISCONNECTED:
                if pConnectData.sCharCon.byConnState == SConnectAtomic.SOCKET_STATE_CONNECT:
                    CDboEventGenerator.LobbyServerConnect(SERVER_CONNECT_TYPE_CONNENCT_DISCONNECT)

                pConnectData.sCharCon.byConnState = SConnectAtomic.SOCKET_STATE_DISCONNECT
                pConnectData.sCharCon.hSocket = INVALID_HSERVER

                break
    elif hServer == pConnectData.sGameCon.hSocket:
        match nEvent:
            case NETCLIENT_EVENT_CONNECTED:
                CDboEventGenerator.GameServerConnect(SERVER_CONNECT_TYPE_CONNENCT_SUCCESS)
                break
            case NETCLIENT_EVENT_CONNECT_FAIL:
                CDboEventGenerator.GameServerConnect(SERVER_CONNECT_TYPE_CONNENCT_FAIL)
                break
            case NETCLIENT_EVENT_DISCONNECTED:
                if pConnectData.sGameCon.byConnState == SConnectAtomic.SOCKET_STATE_CONNECT:
                    CDboEventGenerator.GameServerConnect(SERVER_CONNECT_TYPE_CONNENCT_DISCONNECT)

                pConnectData.sGameCon.byConnState = SConnectAtomic.SOCKET_STATE_DISCONNECT
                pConnectData.sGameCon.hSocket = INVALID_HSERVER

                break
    elif hServer == pConnectData.sChatCon.hSocket:
        bChatServerReconnect = False
        match nEvent:
            case NETCLIENT_EVENT_CONNECTED:
                if bChatServerReconnect:
                    GetDboGlobal().GetGamePacketGenerator().SendAuthKeyCommunityServerReq()
                    pConnectData.sChatCon.byConnState = SConnectAtomic.SOCKET_STATE_CONNECT
                    pNet = GetDboGlobal().GetNetwork()
                    # chatting packet generator 占쏙옙 CNtlNetSender data setting.
                    pChatPacketGenerator = GetDboGlobal().GetChatPacketGenerator()
                    pChatNetSender = pChatPacketGenerator.GetNetSender()
                    pChatNetSender.SetData(pConnectData.sChatCon.hSocket, pNet)
                    bChatServerReconnect = False

                    CNtlSLEventGenerator.PopoNotify(GetDisplayStringManager().GetString("DST_CHAT_SERVER_TITLE"), GetDisplayStringManager().GetString("DST_CHAT_SERVER_RECONNECT"), True, 5.0)
            break
            case NETCLIENT_EVENT_DISCONNECTED:
                pConnectData.sChatCon.byConnState = SConnectAtomic.SOCKET_STATE_DISCONNECT
            pConnectData.sChatCon.hSocket = INVALID_HSERVER
            if pConnectData.sGameCon.hSocket != INVALID_HSERVER:
                bChatServerReconnect = True
                CNtlSLEventGenerator.PopoNotify(GetDisplayStringManager().GetString("DST_CHAT_SERVER_TITLE"), GetDisplayStringManager().GetString("DST_CHAT_SERVER_DISCONNECT"), True, 5.0)
            #break;  // NOTE: break占쏙옙 占쏙옙占쏙옙 占싣뤄옙 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙청占싼댐옙. (by agebreak)
            case NETCLIENT_EVENT_CONNECT_FAIL:
                if pConnectData.sGameCon.hSocket != INVALID_HSERVER:
                    # 占쏙옙占쏙옙占쏙옙 占쏙옙청 (占쏟동깍옙)
                    pNet = GetDboGlobal().GetNetwork()
                    pNet.Connect(pConnectData.sChatCon.chServerIP, pConnectData.sChatCon.wServerPort, pConnectData.sChatCon.hSocket, True, NETCLIENT_ENCODE_NONE)

            break
    else:
        pass  # TODO(snake): port the rest of this

#/////////////////////////////////////////////////////////////////////////////////////////////////////////
#/
def __init__(self, hServer):
    super().__init__()  # was a C++ initializer list: CRecvPacketProcess( hServer )

def RecvPacketProcess(self, pData) -> "bool":
    GetDumpCmdManager().RecvPacket(pData)
    CNtlPacketHandler.DetectPacketHeader(pData)

    return True

def IsActivePop(self) -> "bool":
    return B2b(CPacketProc.GetInstance().IsActivePop())

#/////////////////////////////////////////////////////////////////////////////////////////////////////////
#/

def __init__(self):
    m_bPop = True

def __del__(self):
    it: "ListVirtualPacket.iterator" = None
    for it in range(m_listPacket.begin(), m_listPacket.end()):
        pData = (*it)
        NTL_ARRAY_DELETE(pData)

    m_listPacket.clear()

def GetInstance(self) -> "CPacketProc":
    Instance: "CPacketProc" = None
    return &Instance

def PopPacket(self, hSocketId) -> None:
    pNet = CDboGlobal.GetInstance().GetNetwork()

    pNet.RecvPacketProcess( CClientRecvPacketProc( hSocketId ) )

    #void *pData;
    #do
    #{
    #	if(!IsActivePop())
    #		break;
    #
    #pData = pNet->PeekPacket(hSocketId);
    #	if(pData)
    #	{
    #		GetDumpCmdManager()->RecvPacket(pData);
    #		CNtlPacketHandler::DetectPacketHeader(pData);
    #pNet->PopPacket( hSocketId );
    #	}
    #} while (pData);

def PopVirutalPacket(self) -> None:
    if m_listPacket.size() == 0:
        return

    it: "ListVirtualPacket.iterator" = None
    for it in range(m_listPacket.begin(), m_listPacket.end()):
        pData = (*it)
        GetDumpCmdManager().RecvPacket(pData)
        CNtlPacketHandler.DetectPacketHeader(pData)
        NTL_ARRAY_DELETE(pData)

    m_listPacket.clear()

def RecvPacketProc(self) -> None:
    if not IsActivePop():
        return

    pConnectData = GetDboGlobal().GetConnectData()
    if pConnectData.sAuthCon.hSocket != INVALID_SOCKET:
        PopPacket(pConnectData.sAuthCon.hSocket)
    if pConnectData.sCharCon.hSocket != INVALID_SOCKET:
        PopPacket(pConnectData.sCharCon.hSocket)
    if pConnectData.sChatCon.hSocket != INVALID_SOCKET:
        PopPacket(pConnectData.sChatCon.hSocket)
    if pConnectData.sGameCon.hSocket != INVALID_SOCKET:
        PopPacket(pConnectData.sGameCon.hSocket)

def RecvVirualPackProc(self, pPacket) -> None:
    pVirtualPacket = SDboEventVirtualServerPacket(pPacket)

    if not IsActivePop():
        pPushData = NTL_NEW RwChar [pVirtualPacket.iDataLen]
        memcpy(pPushData, pVirtualPacket.chPacket, pVirtualPacket.iDataLen)
        m_listPacket.push_back(pPushData)
        return

    # 占쏙옙占쏙옙占쏙옙 queue占쏙옙 占쌓울옙 占쌍댐옙 packet占쏙옙 占쏙옙占쏙옙占쏙옙 처占쏙옙占싼댐옙.
    PopVirutalPacket()

    CNtlPacketHandler.DetectPacketHeader(pVirtualPacket.chPacket)

def ActivePop(self, bPop) -> None:
    m_bPop = bPop

    if IsActivePop():
        # 占쏙옙占쏙옙占쏙옙 queue占쏙옙 占쌓울옙 占쌍댐옙 packet占쏙옙 占쏙옙占쏙옙占쏙옙 처占쏙옙占싼댐옙.
        PopVirutalPacket()

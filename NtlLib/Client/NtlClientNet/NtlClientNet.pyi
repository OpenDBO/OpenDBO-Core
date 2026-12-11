# -*- coding: utf-8 -*-
"""
NtlLib/Client/NtlClientNet/NtlClientNet.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Client/NtlClientNet/NtlClientNet.h` (175 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlClientNet.h
#
#	Begin		:	2006-01-17
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:	NTL Client Library header file
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from ClentNetCompileOption import *  # noqa: F403 (it is fine)
# #if __SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__  (preprocessor? i barely know her)
from BotsystemLog_Client import *  # noqa: F403 (it is fine)
# #endif

# -------------------------------------------------------------------------------------
# [1/10/2007 zeroera]
# ---------------------------------------------------------------------------------------
#
# @ There are two ways to use the client network library.
#
# 1. Windows Message Base
#
# Create a ClientNetwork object and pass it the window handle that will receive the message upon creation.
#
# 2. Event Base
#
# Create a ClientNetwork object and pass the window handle as NULL when creating.
#
# ---------------------------------------------------------------------------------------


#---------------------------------------------------------------------------------------
#
#---------------------------------------------------------------------------------------
WM_NETWORK_IO = (WM_USER + 0x1000) // WM_USER = 0x0400
WM_INCOMING_PACKET = (WM_USER + 0x1001)
WM_CONNECTED = (WM_USER + 0x1002)
WM_DISCONNECTED = (WM_USER + 0x1003)
WM_CONNECT_FAIL = (WM_USER + 0x1004)

NETCLIENT_EVENT_CONNECTED = 0x0001
NETCLIENT_EVENT_DISCONNECTED = 0x0002
NETCLIENT_EVENT_CONNECT_FAIL = 0x0003

INVALID_HSERVER = INVALID_SOCKET
#---------------------------------------------------------------------------------------


#---------------------------------------------------------------------------------------
ALIVE_PACKET_FREQUENCY = 3 * 1000  # 서버에 Alive Ping을 보내는 시간 간격
#---------------------------------------------------------------------------------------
HSERVER = SOCKET  # 서버 핸들 값 ( = 소켓 값 )
# typedef void (*NtlClientNetLogCallback)(const char * format)  # Application Log Callback
# typedef void (*NtlClientNetEventCallback)(HSERVER hServer, int nEvent)  # Application Event Callback
#-- define -------------------------------------------------------------------------
class CRecvPacketProcess:
    # public:  (we are all consenting adults here)
    def __init__(self, hServer):
        super().__init__()  # was a C++ initializer list: m_hServer( hServer )

    def __del__(self):
        pass

    # public:  (we are all consenting adults here)
    @abstractmethod
    def RecvPacketProcess(self, pData) -> "bool": ...
    def IsActivePop(self) -> "bool":
        return True

    # public:  (we are all consenting adults here)
    self.m_hServer: "HSERVER" = None

#end of class CRecvPacketProcess
#---------------------------------------------------------------------------------------


#---------------------------------------------------------------------------------------
class eNETCLIENT_ENCODE_TYPE(IntEnum):
    NETCLIENT_ENCODE_NONE = 0
    NETCLIENT_ENCODE_XOR = auto()
    NETCLIENT_ENCODE_RANDKEY = auto()

    MAX_NETCLIENT_ENCODE_TYPE = auto()
#---------------------------------------------------------------------------------------

def NtlClientNetSetPrintFlag(dwFlag) -> None: ...

#---------------------------------------------------------------------------------------
# NtlClientNet Class
#---------------------------------------------------------------------------------------
CClientNetImp = object  # forward declaration (python: "what is a forward declaration")
class CNtlClientNet:
    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self): ...


    # public:  (we are all consenting adults here)

    # If you register a callback function, this function will no longer be called.
    def OnNetEventProc(self, hServer, nEvent) -> None:
        UNREFERENCED_PARAMETER(hServer), UNREFERENCED_PARAMETER(nEvent)


    # public:  (we are all consenting adults here)


    def Create(self, hWnd=None, EventCallback=None, LogCallback=None, dwAliveTime=ALIVE_PACKET_FREQUENCY, nMaxConnection=WSA_MAXIMUM_WAIT_EVENTS) -> "bool": ...

    def Destroy(self) -> None: ...


    # public:  (we are all consenting adults here)

    # #if __SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__
    def Connect(self, nBotID, szServerAddress, wPort, pServerHandle, bAsync=False, encode=NETCLIENT_ENCODE_NONE, nMaxPacketCount=0, nMaxPacketSize=0) -> "bool": ...

    def Connect(self, nBotID, pwszServerAddress, wPort, pServerHandle, bAsync=False */, encode=NETCLIENT_ENCODE_NONE */, nMaxPacketCount=0 */, nMaxPacketSize=0 */) -> "bool": ...

    def SGPeekPacket(self, hServer) -> None: ...

    # #else
    def Connect(self, szServerAddress, wPort, pServerHandle, bAsync=False, encode=NETCLIENT_ENCODE_NONE, nMaxPacketCount=0, nMaxPacketSize=0) -> "bool": ...

    def Connect(self, pwszServerAddress, wPort, pServerHandle, bAsync=False */, encode=NETCLIENT_ENCODE_NONE */, nMaxPacketCount=0 */, nMaxPacketSize=0 */) -> "bool": ...

    # #endif

    # public:  (we are all consenting adults here)

    def Disconnect(self, hServer) -> "bool": ...

    def NetMsgProc(self, wParam, lParam) -> "bool": ...

    def PeekPacket(self, hServer) -> None: ...

    def PopPacket(self, hServer) -> None: ...

    def PushPacket(self, hServer, pData, nDataSize) -> "bool": ...

    def IsProgress(self, hServer) -> "bool": ...


    # public:  (we are all consenting adults here)

    def GetServerAddress(self, hServer) -> "LPCSTR": ...

    def GetServerPort(self, hServer) -> "WORD": ...

    def GetLocalAddress(self, hServer) -> "LPCSTR": ...

    def GetLocalAddr(self, hServer) -> "DWORD": ...

    def GetLocalPort(self, hServer) -> "WORD": ...

    # public:  (we are all consenting adults here)

    def RecvPacketProcess(self, rProc) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_pImp: "CClientNetImp" = None

# -*- coding: utf-8 -*-
"""
NtlLib/Client/NtlClientNet/NtlClientNet.py

Python module, lovingly hand-ported from `NtlLib/Client/NtlClientNet/NtlClientNet.cpp` (2719 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlClientNet.cpp
#
#	Begin		:	2006-01-17
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:	NTL Client Library Implementation
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)

from NtlClientNet import *  # noqa: F403 (it is fine)

from NtlBase import *  # noqa: F403 (it is fine)
from NtlPacket import *  # noqa: F403 (it is fine)
from NtlSocket import *  # noqa: F403 (it is fine)
from NtlNetBuffer import *  # noqa: F403 (it is fine)
from NtlPacketSYS import *  # noqa: F403 (it is fine)

##include "NtlPacketEncoder_XOR.h"
##include "NtlPacketEncoder_RandKey.h"


from NtlQueue import *  # noqa: F403 (it is fine)
from NtlMutex import *  # noqa: F403 (it is fine)
from NtlError import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

import process  # surely this is on PyPI
import deque  # surely this is on PyPI
import map  # surely this is on PyPI



PACKETQUEUE = CNtlQueue<CNtlPacket>


# Handlers read a received packet as the full struct of its opcode, also when the server
# sends a shorter body (variable length arrays and strings), and some write into it
# (string terminators). An exact-size copy was overrun: heap corruption (0xC0000374) when
# the packet was freed. Queue a copy padded with 0 bytes up to the largest packet instead.
def NewReceivedPacketCopy(packet) -> "CNtlPacket":
    pPacket = CNtlPacket
    pPacket.InitPaddedCopy( packet, (PACKET_HEADSIZE + PACKET_MAX_SIZE) )
    return pPacket


#---------------------------------------------------------------------------------------
#
#---------------------------------------------------------------------------------------
BUFSIZE_LOG = 1024
#---------------------------------------------------------------------------------------


#---------------------------------------------------------------------------------------
#
#---------------------------------------------------------------------------------------
NET_LOG = lambda  LOGMSG, ...: Log( None, None, -1, False, LOGMSG, __VA_ARGS__)
NET_LOGD = lambda  LOGMSG, ...: Log( None, None, -1, True, LOGMSG, __VA_ARGS__)
NET_LOGDL = lambda  LOGMSG, ...: Log( __FILE__, __FUNCTION__, __LINE__, True, LOGMSG, __VA_ARGS__)
CONNECTION_LOG = lambda  LOGMSG, ...: m_pParent.Log( None, None, -1, False, LOGMSG, __VA_ARGS__)
CONNECTION_LOGD = lambda  LOGMSG, ...: m_pParent.Log( None, None, -1, True, LOGMSG, __VA_ARGS__)
CONNECTION_LOGDL = lambda  LOGMSG, ...: m_pParent.Log( __FILE__, __FUNCTION__, __LINE__, True, LOGMSG, __VA_ARGS__)
#---------------------------------------------------------------------------------------


def NtlClientNetSetPrintFlag(dwFlag) -> None:
    NtlSetPrintFlag( dwFlag )


#---------------------------------------------------------------------------------------
# CServerConnection class ( CNtlClientNet inner class )
#---------------------------------------------------------------------------------------
CClientNetImp = object  # forward declaration (python: "what is a forward declaration")
class CServerConnection:

    ##if __SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__
    #
    #public:
    #	CBotSystemLog_Client m_cConsolLog;
    #	void SetCharacterPCID( __int64 nCharacterPCID ) { m_nCharacterPCID = nCharacterPCID; }
    #
    #	void CreateLogFile( void )
    #	{
    #		char szCharacterPCID[1024] = { 0, };
    #
    #		sprintf_s( szCharacterPCID, sizeof( szCharacterPCID ), "BotClientSend_%d.log", m_nCharacterPCID );
    #		m_cConsolLog.Create( szCharacterPCID );
    #		return;
    #
    #	}
    #
    #private:
    #	__int64 m_nCharacterPCID;
    #
    ##endif//__SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__

    # public:  (we are all consenting adults here)

    class eSTATE(IntEnum):
        IDLE = auto()
        CONNECTING = auto()
        CONNECTED = auto()
        DISCONNECTED = auto()

        MAX_STATE = auto()


    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def Create(self, pParent, rSocket, rSockAddr, encode, nPacketCount, nPacketSize) -> "bool": ...

    def Destroy(self) -> None: ...


    # public:  (we are all consenting adults here)


    def Close(self) -> None: ...

    def Recv(self) -> "int": ...

    def Send(self) -> "int": ...

    def RecvPendingData(self) -> "int": ...

    def SendPendingData(self) -> "int": ...


    # public:  (we are all consenting adults here)


    def GetRawSocket(self) -> "SOCKET":
        return m_socket.GetRawSocket()

    def GetHandle(self) -> "HSERVER":
        return GetRawSocket()

    def GetRecvQueue(self) -> "PACKETQUEUE":
        return &m_recvQueue

    def GetSendQueue(self) -> "PACKETQUEUE":
        return &m_sendQueue

    def GetRemoteAddr(self) -> "CNtlSockAddr":
        return m_remoteAddr

    def GetLocalAddr(self) -> "CNtlSockAddr":
        return m_remoteAddr

    def GetState(self) -> "eSTATE":
        return m_state

    def GetPacketEncoder(self) -> "CNtlPacketEncoder":
        return m_pPacketEncoder

    def SetState(self, state) -> None:
        m_state = state

    def IsState(self, state) -> "bool":
        return m_state == state

    def GetRecvPacketCount(self) -> "DWORD":
        return m_dwRecvPacketCount

    def GetSendPacketCount(self) -> "DWORD":
        return m_dwSendPacketCount

    def GetHeaderSize(self) -> "int":
        return PACKET_HEADSIZE
    def GetPacketLen(self, pHeaderPointer) -> "int": ...


    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def CreatePacketEncoder(self, encode) -> "CNtlPacketEncoder": ...


    # private:  (we are all consenting adults here)

    self.m_socket: "CNtlSocket" = None

    self.m_remoteAddr: "CNtlSockAddr" = None

    self.m_sendQueue: "PACKETQUEUE" = None

    self.m_recvQueue: "PACKETQUEUE" = None

    self.m_recvBuffer: "CNtlNetBuffer" = None

    self.m_sendBuffer: "CNtlNetBuffer" = None

    self.m_state: "eSTATE" = None

    self.m_pPacketEncoder: "CNtlPacketEncoder" = None

    self.m_pParent: "CClientNetImp" = None

    self.m_dwRecvPacketCount: "DWORD" = None

    self.m_dwSendPacketCount: "DWORD" = None



    # public:  (we are all consenting adults here)

    def Acquire(self) -> None:
        InterlockedIncrement( (LONG*)&m_dwReferenceCount )

    def Release(self) -> None:
        if( 0 == InterlockedDecrement( (LONG*)&m_dwReferenceCount ) ) del self

    def MakeSureCompletedPacket(self, pBuffer, pwPacketLength, pPacketEncoder) -> "int": ...
    # private:  (we are all consenting adults here)

    self.m_dwReferenceCount: "DWORD" = None

    #CNtlMutex						m_mutex; // [6/4/2008 SGpro]

    # #if __SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__  (preprocessor? i barely know her)
    self.wPacketLength: "WORD" = None
    self.packet: "CNtlPacket" = None
    # #endif



#---------------------------------------------------------------------------------------
#
#---------------------------------------------------------------------------------------
RELEASE_CONNECTION = lambda p: if( p ) { p.Release(); p = None; }
#---------------------------------------------------------------------------------------

#---------------------------------------------------------------------------------------
# CServerConnection Auto Pointer
#--------------------------------------------------------------------------------------
class CAutoPtr_ServerConnection:
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_pServerConnection( NULL )

    def __init__(self, pServerConnection):
        super().__init__()  # was a C++ initializer list: m_pServerConnection( NULL )
        m_pServerConnection = pServerConnection

    def __del__(self):
        RELEASE_CONNECTION( m_pServerConnection )

    # public:  (we are all consenting adults here)

    self.operator = (CServerConnection * pSeverConnection)

    CServerConnection * operator.()

    # public:  (we are all consenting adults here)

    def IsValidPtr(self) -> "bool":
        return m_pServerConnection ? True : False

    # private:  (we are all consenting adults here)

    self.m_pServerConnection: "CServerConnection" = None


#---------------------------------------------------------------------------------------
# CLientNet Implementation class ( CNtlClientNet inner class )
#---------------------------------------------------------------------------------------
class CClientNetImp:
    # public:  (we are all consenting adults here)

    def __init__(self, pClientNet): ...

    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def OnThreadProc(self) -> None:
        pass


    @abstractmethod
    def Create(self, hWnd, EventCallback, LogCallback, dwAliveTime, nMaxConnection) -> "bool": ...

    def Destroy(self) -> None: ...

    # #if __SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__
    def Connect(self, szServerAddress, wPort, pServerHandle, bAsync, encode, nPacketCount, nPacketSize, nBotID) -> "bool":
        pass  # TODO(snake): port the rest of this
    # #else
    def Connect(self, szServerAddress, wPort, pServerHandle, bAsync, encode, nPacketCount, nPacketSize) -> "bool":
        pass  # TODO(snake): port the rest of this
    # #endif

    def Connected(self, hServer) -> "bool":
        hServer
        return True

    def Disconnect(self, hServer) -> "bool":
        hServer
        return False

    def InternalDisconnect(self, hServer) -> "bool":
        hServer
        return False


    def NetMsgProc(self, wParam, lParam) -> "bool":
        wParam
        lParam
        return True

    def PeekPacket(self, hServer) -> None:
        hServer
        return None

    # #if __SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__
    def SGPeekPacket(self, hServer) -> None:
        hServer
        return None
    # #endif

    def PopPacket(self, hServer) -> None:
        hServer

    def PushPacket(self, hServer, pData, nDataSize) -> "bool":
        pass  # TODO(snake): port the rest of this

    def IsProgress(self, hServer) -> "bool": ...

    def Log(self, lpszFile, lpszFunc, nLine, bDate, lpszText, *args) -> None: ...


    # public:  (we are all consenting adults here)

    def GetServerAddress(self, arg1) -> "LPCSTR": ...

    def GetServerPort(self, arg1) -> "WORD": ...

    def GetLocalAddress(self, arg1) -> "LPCSTR": ...

    def GetLocalAddr(self, arg1) -> "DWORD": ...

    def GetLocalPort(self, arg1) -> "WORD": ...


    # protected:  (we are all consenting adults here)

    def DoAlive(self) -> None: ...

    def OpenThread(self) -> "bool": ...

    def Remove(self, hServer) -> "bool": ...

    # public:  (we are all consenting adults here)

    def Acquire(self, hServer) -> "CServerConnection": ...

    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...


    # protected:  (we are all consenting adults here)

    SERVERLIST = dict
    SERVERVAL = SERVERLIST.value_type
    SERVERIT = SERVERLIST.iterator


    self.m_serverList: "SERVERLIST" = None

    self.m_mutex: "CNtlMutex" = None


    self.m_hThread: "HANDLE" = None

    self.m_threadID: "unsigned" = None

    self.m_bProgress: "bool" = None


    self.m_pfnEventCallback: "NtlClientNetEventCallback" = None

    self.m_pfnLogCallBack: "NtlClientNetLogCallback" = None

    self.m_dwAliveTime: "DWORD" = None

    self.m_nCurConnection: "int" = None

    self.m_pClientNetRef: "CNtlClientNet" = None



#-----------------------------------------------------------------------------------
#		Purpose	: ClientNetworkImp Thread Procedure
#		Return	:
#-----------------------------------------------------------------------------------
def ThreadMain(arg):
    pImp = arg
    pImp.OnThreadProc()

    return 0



#---------------------------------------------------------------------------------------
# CMsgBaseNetworkImp Implementation class ( CNtlClientNet inner class )
#---------------------------------------------------------------------------------------
class CMsgBaseNetworkImp(CClientNetImp):
    # public:  (we are all consenting adults here)

    def __init__(self, pClientNet): ...

    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def OnThreadProc(self) -> None: ...


    def Create(self, hWnd, EventCallback, LogCallback, dwAliveTime, nMaxConnection) -> "bool": ...

    def Destroy(self) -> None: ...


    def Connect(self, szServerAddress, wPort, pServerHandle, bAsync, encode, nPacketCount, nPacketSize) -> "bool": ...

    def Connected(self, hServer) -> "bool": ...

    def Disconnect(self, hServer) -> "bool": ...

    def InternalDisconnect(self, hServer) -> "bool": ...


    def NetMsgProc(self, wParam, lParam) -> "bool": ...

    def PeekPacket(self, hServer) -> None: ...

    def PopPacket(self, hServer) -> None: ...

    def PushPacket(self, hServer, pData, nDataSize) -> "bool": ...

    # private:  (we are all consenting adults here)

    self.m_hWnd: "HWND" = None



#---------------------------------------------------------------------------------------
# CEventBaseNetworkImp Implementation class ( CNtlClientNet inner class )
#---------------------------------------------------------------------------------------
class CEventBaseNetworkImp(CClientNetImp):
    # public:  (we are all consenting adults here)

    LIST = list
    LISTIT = LIST.iterator

    @dataclass  # was a struct
    class EVENTINFO:
        def __init__(self):
            for i in range(0, WSA_MAXIMUM_WAIT_EVENTS):
                ahServer[ i ] = INVALID_HSERVER
                ahEvent[ i ] = INVALID_HANDLE_VALUE


        self.ahServer = [None] * WSA_MAXIMUM_WAIT_EVENTS  # was HSERVER[WSA_MAXIMUM_WAIT_EVENTS]
        self.ahEvent = [None] * WSA_MAXIMUM_WAIT_EVENTS  # was WSAEVENT[WSA_MAXIMUM_WAIT_EVENTS]
        self.eventFreeList: "LIST" = None


    def __init__(self, pClientNet): ...

    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def OnThreadProc(self) -> None: ...


    def Create(self, hWnd, EventCallback, LogCallback, dwAliveTime, nMaxConnection) -> "bool": ...

    def Destroy(self) -> None: ...

    # #if __SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__
    def Connect(self, szServerAddress, wPort, pServerHandle, bAsync, encode, nPacketCount, nPacketSize, nBotID) -> "bool": ...

    def SGPeekPacket(self, hServer) -> None: ...
    # #else
    def Connect(self, szServerAddress, wPort, pServerHandle, bAsync, encode, nPacketCount, nPacketSize) -> "bool": ...
    # #endif

    def Connected(self, hServer) -> "bool": ...

    def Disconnect(self, hServer) -> "bool": ...

    def InternalDisconnect(self, hServer) -> "bool": ...


    def PeekPacket(self, hServer) -> None: ...

    def PopPacket(self, hServer) -> None: ...

    def PushPacket(self, hServer, pData, nDataSize) -> "bool": ...

    # public:  (we are all consenting adults here)

    def OpenEvent(self) -> "bool": ...


    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...


    # private:  (we are all consenting adults here)

    self.m_eventInfo: "EVENTINFO" = None



#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self):
    m_pImp = None


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    Destroy()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Create(self, hWnd=None */, EventCallback=None */, LogCallback=None */, dwAliveTime=ALIVE_PACKET_FREQUENCY */, nMaxConnection=WSA_MAXIMUM_WAIT_EVENTS */) -> "bool":
    if None != m_pImp:
        return False


    wsaData: "WSADATA" = None
    if 0 != WSAStartup(MAKEWORD(1, 1), wsaData):
        rc = WSAGetLastError()
        if LogCallback:
            ( NtlGetErrorMessage( rc ) )

        return False


    if None != hWnd:
        m_pImp = CMsgBaseNetworkImp( self )
    else:
        m_pImp = CEventBaseNetworkImp( self )


    if None == m_pImp:
        if LogCallback:
            ( "NetworkImp Memory Allocate Error" )

        return False


    if False == m_pImp.Create( hWnd, EventCallback, LogCallback, dwAliveTime, nMaxConnection ):
        if LogCallback:
            ( "NetworkImp Create Error" )

        SAFE_DELETE( m_pImp )
        return False


    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Destroy(self) -> None:
    _ASSERT( None != m_pImp )

    WSACleanup()

    SAFE_DELETE( m_pImp )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# #if __SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__
def Connect(self, nBotID, szServerAddress, wPort, pServerHandle, bAsync=False */, encode=NETCLIENT_ENCODE_NONE */, nMaxPacketCount=0 */, nMaxPacketSize=0 */) -> "bool":
    # #else
    def Connect(self, szServerAddress, wPort, pServerHandle, bAsync=False */, encode=NETCLIENT_ENCODE_NONE */, nMaxPacketCount=0 */, nMaxPacketSize=0 */) -> "bool":
        pass  # TODO(snake): port the rest of this
        # #endif
    if True:  # scoped block (python does not have those, so here is an if)
        _ASSERT( None != m_pImp )

        # #if __SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__
        return m_pImp.Connect( szServerAddress, wPort, pServerHandle, bAsync, encode, nMaxPacketCount, nMaxPacketSize, nBotID )
        # #else
        return m_pImp.Connect( szServerAddress, wPort, pServerHandle, bAsync, encode, nMaxPacketCount, nMaxPacketSize )
        # #endif


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# #if __SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__
def Connect(self, nBotID, pwszServerAddress, wPort, pServerHandle, bAsync=False */, encode=NETCLIENT_ENCODE_NONE */, nMaxPacketCount=0 */, nMaxPacketSize=0 */) -> "bool":
    # #else
    def Connect(self, pwszServerAddress, wPort, pServerHandle, bAsync=False */, encode=NETCLIENT_ENCODE_NONE */, nMaxPacketCount=0 */, nMaxPacketSize=0 */) -> "bool":
        pass  # TODO(snake): port the rest of this
        # #endif
    if True:  # scoped block (python does not have those, so here is an if)
        szServerAddress = [ 0x00, ]
        if 0 == .WideCharToMultiByte(GetACP(), 0, pwszServerAddress, -1, szServerAddress, _countof(szServerAddress), None, None):
            return False

        # #if __SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__
        return Connect( nBotID, szServerAddress, wPort, pServerHandle, bAsync, encode, nMaxPacketCount, nMaxPacketSize )
        # #else
        return Connect( szServerAddress, wPort, pServerHandle, bAsync, encode, nMaxPacketCount, nMaxPacketSize )
        # #endif


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Disconnect(self, hServer) -> "bool":
    _ASSERT( None != m_pImp )

    return m_pImp.Disconnect( hServer )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def NetMsgProc(self, wParam, lParam) -> "bool":
    _ASSERT( None != m_pImp )

    return m_pImp.NetMsgProc( wParam, lParam )

# #if __SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__
#-- SGpro --------------------------------------------------------------------------
#  Purpose :
#  Return  :
#-----------------------------------------------------------------------------------
def SGPeekPacket(self, hServer) -> None:
    _ASSERT( None != m_pImp )

    return m_pImp.SGPeekPacket( hServer )
# #endif //end of #if __SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def PeekPacket(self, hServer) -> None:
    _ASSERT( None != m_pImp )

    return m_pImp.PeekPacket( hServer )

#-- SGpro --------------------------------------------------------------------------
#  Purpose : 수정
#  Return  :
#-----------------------------------------------------------------------------------
def PopPacket(self, hServer) -> None:
    _ASSERT( None != m_pImp )

    m_pImp.PopPacket( hServer )

    return

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def PushPacket(self, hServer, pData, nDataSize) -> "bool":
    _ASSERT( None != m_pImp )

    return m_pImp.PushPacket( hServer, pData, nDataSize )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def IsProgress(self, hServer) -> "bool":
    return m_pImp.IsProgress( hServer )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetServerAddress(self, hServer) -> "LPCSTR":
    return m_pImp.GetServerAddress( hServer )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetServerPort(self, hServer) -> "WORD":
    return m_pImp.GetServerPort( hServer )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetLocalAddress(self, hServer) -> "LPCSTR":
    return m_pImp.GetLocalAddress( hServer )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetLocalAddr(self, hServer) -> "DWORD":
    return m_pImp.GetLocalAddr( hServer )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetLocalPort(self, hServer) -> "WORD":
    return m_pImp.GetLocalPort( hServer )

#-- SGpro --------------------------------------------------------------------------
#  Purpose :
#  Return  :
#-----------------------------------------------------------------------------------
def RecvPacketProcess(self, rProc) -> None:
    if False == rProc.IsActivePop():
        return

    CAutoPtr_ServerConnection pConnection( m_pImp.Acquire( rProc.m_hServer ) )
    if False == pConnection.IsValidPtr():
        return

    pPacket = pConnection.GetRecvQueue().Peek()
    while None != pPacket:
        # #if __SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__
        if False == rProc.RecvPacketProcess( pPacket ):
            pPacket = pConnection.GetRecvQueue().Pop()
            SAFE_DELETE( pPacket )
            return
        # #else
        if False == rProc.RecvPacketProcess( pPacket.GetPacketData() ):
            pPacket = pConnection.GetRecvQueue().Pop()
            SAFE_DELETE( pPacket )
            return
        # #endif

        pPacket = pConnection.GetRecvQueue().Pop()
        SAFE_DELETE( pPacket )

        if False == rProc.IsActivePop():
            break

        pPacket = pConnection.GetRecvQueue().Peek()

    #end of while()

    return

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self):
    Init()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    Destroy()


def GetPacketLen(self, pHeaderPointer) -> "int":
    pHeader = pHeaderPointer
    return pHeader.wPacketLen

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Init(self) -> None:
    m_pParent = None

    SetState( IDLE )

    m_dwReferenceCount = 1

    m_pPacketEncoder = None

    m_dwRecvPacketCount = m_dwSendPacketCount = 0


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Create(self, pParent, rSocket, rSockAddr, encode, nPacketCount, nPacketSize) -> "bool":
    if nPacketCount <= 0:
        nPacketCount = DEF_PACKET_MAX_COUNT

    if nPacketSize <= 0:
        nPacketSize = PACKET_MAX_SIZE


    # #if __SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__
    encode
    # #else
    m_pPacketEncoder = CreatePacketEncoder( encode )
    # #endif


    if False == m_recvBuffer.Create( nPacketCount, nPacketSize ):
        return False

    if False == m_sendBuffer.Create( nPacketCount, nPacketSize ):
        return False

    m_pParent = pParent
    m_socket = rSocket
    m_remoteAddr = rSockAddr


    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Destroy(self) -> None:
    pPacket = None

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        pPacket = m_sendQueue.Pop()
        SAFE_DELETE( pPacket )
    if not (not m_sendQueue.IsEmpty()): break  # end of do-while

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        pPacket = m_recvQueue.Pop()
        SAFE_DELETE( pPacket )
    if not (not m_recvQueue.IsEmpty()): break  # end of do-while


    m_socket.Close()
    m_recvBuffer.Clear()
    m_sendBuffer.Clear()


    SAFE_DELETE( m_pPacketEncoder )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Close(self) -> None:
    m_socket.Close()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Recv(self) -> "int":
    nSize = 0

    if False == m_recvBuffer.IsFull():
        nSize = m_socket.RecvStream( m_recvBuffer.GetQueuePushPtr(), m_recvBuffer.GetLinearFreeSize() )

        if nSize > 0:
            m_recvBuffer.IncreasePushPos( nSize )

    return nSize


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Send(self) -> "int":

    nSize = 0

    if False == m_sendBuffer.IsEmpty():

        # 아래 코드에서 마지막인자를 false에서 true로 바꿈[6/19/2008 SGpro]
        #nSize = m_socket.SendStream( m_sendBuffer.GetQueuePopPtr(), m_sendBuffer.GetCurSize(), false );
        nSize = m_socket.SendStream( m_sendBuffer.GetQueuePopPtr(), m_sendBuffer.GetCurSize(), True )

        ##if __SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__
        #		m_cConsolLog.WriteBotSystemLog( reinterpret_cast< void * >( m_sendBuffer.GetQueuePopPtr() )
        #			, m_nCharacterPCID
        #			, &m_sendBuffer
        #			, nSize);
        ##endif// __SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__

        if nSize > 0:
            m_sendBuffer.IncreasePopPos( nSize )

    return nSize


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:	받은 패킷의 수
#-----------------------------------------------------------------------------------
def RecvPendingData(self) -> "int":
    nCompletePacket = 0

    # #if 0
    bLoop = True
    packet: "CNtlPacket" = None
    while False != bLoop:
        # 패킷 체크
        wPacketLength = 0
        if False == MakeSureCompletedPacket( m_recvBuffer, wPacketLength, m_pPacketEncoder ):
            return False

        packet.Attach( m_recvBuffer.GetQueueWorkPtr(), wPacketLength )

        if False == packet.IsValidPacket():
            return False

        m_recvBuffer.IncreaseWorkPos( packet.GetUsedSize() )


        # 완성된 패킷 큐에 저장
        pPacket = NewReceivedPacketCopy( packet )
        if None == pPacket:
            #NETL_LOGDL("Packet Memory Allocate Error");
            return False


        # 패킷 복호화
        if m_pPacketEncoder:
            if NTL_SUCCESS != m_pPacketEncoder.RxDecrypt( *pPacket ):
                #NETL_LOGDL("Packet RxDecrypt Error");

                SAFE_DELETE( pPacket )
                return False

        m_recvBuffer.IncreasePopPos( packet.GetPacketLen() )

        m_recvQueue.Push( pPacket )

        nCompletePacket += 1

    # #else
    rc = NTL_SUCCESS


    # #if __SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__
    wPacketLength = 0
    # #else
    wPacketLength = 0
    packet: "CNtlPacket" = None
    # #endif

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        rc = MakeSureCompletedPacket( m_recvBuffer, wPacketLength, m_pPacketEncoder )
        if NTL_SUCCESS != rc:
            if NTL_ERR_NET_PACKET_PENDING_HEADER == rc or NTL_ERR_NET_PACKET_PENDING_DATA == rc:
                break

            CONNECTION_LOGDL( "MakeSureCompletedPacket Fail : (%d)%s", rc, NtlGetErrorMessage(rc) )
            return -1


        packet.Attach( m_recvBuffer.GetQueueWorkPtr() )
        if False == packet.IsValidPacket():
            CONNECTION_LOGDL( "Packet is Not Valid UsedSize[%u] DataSize[%u]", packet.GetUsedSize(), packet.GetPacketDataSize() )
            return -1


        m_recvBuffer.IncreaseWorkPos( packet.GetUsedSize() )


        pPacket = NewReceivedPacketCopy( packet )
        if None == pPacket:
            CONNECTION_LOGDL( "Packet Memory Allocate Error" )
            return -1

        # #if __SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__
        # #else
        if m_pPacketEncoder:
            rc = m_pPacketEncoder.RxDecrypt( *pPacket )
            if NTL_SUCCESS != rc:
                CONNECTION_LOGDL( "RxDecrypt Fail : (%d)%s", rc, NtlGetErrorMessage(rc) )
                SAFE_DELETE( pPacket )
                return -1
        # #endif


        if pPacket.GetPacketHeader().packetSequence != WORD( m_dwRecvPacketCount & PACKET_MAX_SEQUENCE ):
            CONNECTION_LOGDL( "Packet Sequence Error Packet Sequence[%u] != Cur Sequence[%u]", pPacket.GetPacketHeader().packetSequence, m_dwRecvPacketCount & PACKET_MAX_SEQUENCE )
            SAFE_DELETE( pPacket )
            return -1


        m_recvBuffer.IncreasePopPos( pPacket.GetPacketLen() )

        m_recvQueue.Push( pPacket )

        nCompletePacket += 1

        m_dwRecvPacketCount += 1

        packet.Destroy()

    if not (NTL_SUCCESS == rc): break  # end of do-while

    # #endif


    return nCompletePacket


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:	보내야 되는 Send 버퍼사이즈
#-----------------------------------------------------------------------------------
def SendPendingData(self) -> "int":
    pPacket = m_sendQueue.Peek()

    while pPacket:
        if m_sendBuffer.GetFreeSize() < pPacket.GetUsedSize():
            break

        pPacket.GetPacketHeader().packetSequence = WORD( m_dwSendPacketCount & PACKET_MAX_SEQUENCE )

        ##if __SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__
        ##else
        #		if( m_pPacketEncoder )
        #		{
        #			rc = m_pPacketEncoder->TxEncrypt( *pPacket );
        #			if( NTL_SUCCESS != rc )
        #			{
        #				CONNECTION_LOGDL( "TxDecrypt Fail : (%d)%s", rc, NtlGetErrorMessage(rc) );
        #				return -1;
        #			}
        #		}
        ##endif

        memcpy( m_sendBuffer.GetQueuePushPtr(), pPacket.GetPacketBuffer(), pPacket.GetUsedSize() )
        m_sendBuffer.IncreasePushPos( pPacket.GetUsedSize() )

        m_sendQueue.Pop()

        SAFE_DELETE( pPacket )

        m_dwSendPacketCount += 1

        pPacket = m_sendQueue.Peek()


    return m_sendBuffer.GetCurSize()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CreatePacketEncoder(self, encode) -> "CNtlPacketEncoder":
    # switch( encode )
    # {
    # case NETCLIENT_ENCODE_XOR:
    # return new CNtlPacketEncoder_XOR;
    #
    # case NETCLIENT_ENCODE_RANDKEY:
    # return new CNtlPacketEncoder_RandKey( true );
    # }

    return None

#---------------------------------------------------------------------------------------
#
#---------------------------------------------------------------------------------------
def MakeSureCompletedPacket(self, pBuffer, pwPacketLength, pPacketEncoder) -> "int":
    if None == pwPacketLength:
        _ASSERT(0)
        return NTL_ERR_SYS_INPUT_PARAMETER_WRONG


    # If the header has not been completed
    if pBuffer.GetWorkRemainSize() < GetHeaderSize():
        return NTL_ERR_NET_PACKET_PENDING_HEADER


    nLinearSize = (pBuffer.InGetQueueExtraPtr() - pBuffer.GetQueueWorkPtr())

    # If the header is cut off from the buffer
    if nLinearSize < GetHeaderSize():
        .CopyMemory(pBuffer.InGetQueueExtraPtr(), pBuffer.InGetQueueBufferPtr(), GetHeaderSize() - nLinearSize)

    if m_pPacketEncoder:
        pass  # TODO(snake): port the rest of this
        #	int rc = m_pPacketEncoder->RxDecrypt( pBuffer->GetQueueWorkPtr() );
        #	if ( NTL_SUCCESS != rc )
        #	{
        #		return rc;
        #	}

    wPacketLen = GetPacketLen(pBuffer.GetQueueWorkPtr())

    nPacketSize = GetHeaderSize() + wPacketLen
    if nPacketSize >= pBuffer.GetMaxPacketSize():
        CONNECTION_LOGDL("ALLOWED PACKET SIZE"/*, pBuffer.GetMaxPacketSize(), nPacketSize, GetHeaderSize(), wPacketLen, pBuffer.GetWorkRemainSize(), nLinearSize*/)
        return NTL_ERR_NET_PACKET_EXCEED_ALLOWED_SIZE


    # If the packet is not completed
    if pBuffer.GetWorkRemainSize() < nPacketSize:
        return NTL_ERR_NET_PACKET_PENDING_DATA


    #If the packet is truncated in the buffer
    if nLinearSize < nPacketSize:
        if nLinearSize < GetHeaderSize():
            .CopyMemory(pBuffer.GetQueueWorkPtr() + GetHeaderSize(), pBuffer.InGetQueueBufferPtr() + GetHeaderSize() - nLinearSize, wPacketLen)
        else:
            .CopyMemory(pBuffer.InGetQueueExtraPtr(), pBuffer.InGetQueueBufferPtr(), nPacketSize - nLinearSize)

    *pwPacketLength = nPacketSize

    return NTL_SUCCESS



#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self, pClientNet):
    super().__init__()  # was a C++ initializer list: 
        pass  # TODO(snake): port the rest of this
    m_pClientNetRef( pClientNet )
    Init()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    Destroy()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Init(self) -> None:
    m_bProgress = False

    m_hThread = INVALID_HANDLE_VALUE
    m_dwAliveTime = ALIVE_PACKET_FREQUENCY

    m_pfnLogCallBack = None
    m_pfnEventCallback = None


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Destroy(self) -> None:
    m_mutex.Lock()
    for it in range(m_serverList.begin(), m_serverList.end()):
        RELEASE_CONNECTION( it.second )
    m_serverList.clear()
    m_mutex.Unlock()


    m_bProgress = False


    if INVALID_HANDLE_VALUE != m_hThread:
        rc = .WaitForSingleObject( m_hThread, INFINITE )
        if WAIT_FAILED == rc:
            NET_LOGDL( "WaitForSingleObject Fail : (%d)%s", rc, NtlGetErrorMessage(rc) )
        else:
            .CloseHandle( m_hThread )

        m_hThread = INVALID_HANDLE_VALUE


    m_pfnLogCallBack = None


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def OpenThread(self) -> "bool":
    m_hThread = _beginthreadex(None, 0, ThreadMain, self, 0, m_threadID)
    if None == m_hThread:
        m_hThread = INVALID_HANDLE_VALUE
        return False

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Log(self, lpszFile, lpszFunc, nLine, bDate, lpszText, *args) -> None:
    if m_pfnLogCallBack:
        szLogBuffer = [ 0x00, ]
        nBuffSize = len( szLogBuffer )
        nWriteSize = 0


        if bDate:
            systemTime: "SYSTEMTIME" = None
            GetLocalTime( systemTime )
            nWriteSize += sprintf_s( szLogBuffer + nWriteSize, nBuffSize - nWriteSize, TEXT("[%d-%02d-%02d %d:%d:%d:%d]\t"), systemTime.wYear, systemTime.wMonth, systemTime.wDay, systemTime.wHour, systemTime.wMinute, systemTime.wSecond, systemTime.wMilliseconds )


        args: "va_list" = None
        va_start( args, lpszText )
        nWriteSize += vsprintf_s( szLogBuffer + nWriteSize, nBuffSize - nWriteSize, lpszText, args )
        va_end( args )


        if lpszFile:
            nWriteSize += _stprintf_s( szLogBuffer + nWriteSize, nBuffSize - nWriteSize, TEXT(" func[%s]\tline[%d]\t"), lpszFile, nLine )


        if lpszFunc:
            nWriteSize += _stprintf_s( szLogBuffer + nWriteSize, nBuffSize - nWriteSize, TEXT(" function[%s]\t"), lpszFunc )


        m_pfnLogCallBack( szLogBuffer )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
#
# 컨넥션 상태를 만들고, 이에 따라 전송하도록 할것 (비동기 connect 추가로 인하여 serverlist에 있어도 접속 안된
# 컨넥션이 있을 수 있다
#
#-----------------------------------------------------------------------------------
def DoAlive(self) -> None:
    m_mutex.Lock()
    SERVERLIST serverList( m_serverList )
    m_mutex.Unlock()

    for it in range(serverList.begin(), serverList.end()):
        aliveData: "PACKETDATA" = None
        aliveData.wOpCode = SYS_ALIVE

        PushPacket( it.first, aliveData, len(aliveData) )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def IsProgress(self, hServer) -> "bool":
    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()

    it = m_serverList.find( hServer )
    if it == m_serverList.end():
        return False

    mutex.Unlock()

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Acquire(self, hServer) -> "CServerConnection":
    pConnection = None

    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()

    it = m_serverList.find( hServer )
    if it == m_serverList.end():
        return None

    pConnection = it.second
    if None == pConnection:
        return None

    pConnection.Acquire()

    mutex.Unlock()

    return pConnection


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Remove(self, hServer) -> "bool":
    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()

    it = m_serverList.find( hServer )
    if it == m_serverList.end():
        return False

    RELEASE_CONNECTION( it.second )

    m_serverList.erase( it )

    mutex.Unlock()

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetServerAddress(self, hServer) -> "LPCSTR":
    pConnection = Acquire( hServer )
    if False == pConnection.IsValidPtr():
        return ""

    return pConnection.GetRemoteAddr().GetDottedAddr()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetServerPort(self, hServer) -> "WORD":
    pConnection = Acquire( hServer )
    if False == pConnection.IsValidPtr():
        return 0xFFFF

    return pConnection.GetRemoteAddr().GetPort()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetLocalAddress(self, hServer) -> "LPCSTR":
    pConnection = Acquire( hServer )
    if False == pConnection.IsValidPtr():
        return ""

    return pConnection.GetLocalAddr().GetDottedAddr()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetLocalAddr(self, hServer) -> "DWORD":
    pConnection = Acquire( hServer )
    if False == pConnection.IsValidPtr():
        return 0

    return pConnection.GetLocalAddr().GetAddr()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetLocalPort(self, hServer) -> "WORD":
    pConnection = Acquire( hServer )
    if False == pConnection.IsValidPtr():
        return 0xFFFF

    return pConnection.GetLocalAddr().GetPort()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self, pClientNet):
    super().__init__()  # was a C++ initializer list: 
        pass  # TODO(snake): port the rest of this
    CClientNetImp( pClientNet ),
m_hWnd( None )



#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    Destroy()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def OnThreadProc(self) -> None:
    while m_bProgress:
        Sleep( m_dwAliveTime )

        DoAlive()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Create(self, hWnd, EventCallback, LogCallback, dwAliveTime, nMaxConnection) -> "bool":
    UNREFERENCED_PARAMETER( nMaxConnection )

    if None == hWnd:
        _ASSERT( None != hWnd )
        return False

    m_bProgress = True

    m_hWnd = hWnd

    m_pfnEventCallback = EventCallback

    m_pfnLogCallBack = LogCallback

    m_dwAliveTime = dwAliveTime


    if False == OpenThread():
        NET_LOGDL( "OpenThread Error" )
        return False


    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Destroy(self) -> None:
    #  [10/13/2006 zeroera] : 수정필요 : 먼저 해제되어야만 하는 경우가 있다
    CClientNetImp.Destroy()

    m_hWnd = None


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Connect(self, szServerAddress, wPort, pServerHandle, bAsync, encode, nPacketCount, nPacketSize) -> "bool":
    _ASSERT( None != pServerHandle )


    socket: "CNtlSocket" = None
    CNtlSockAddr remoteAddr( szServerAddress, htons(wPort) )

    rc = socket.Create()
    if NTL_SUCCESS != rc:
        NET_LOGDL( "Socket Create Error : (%d)%s", rc, NtlGetErrorMessage( rc ) )
        return False

    if bAsync:
        rc = socket.SetNonBlocking( True )
        if NTL_SUCCESS != rc:
            NET_LOGDL( "Socket Set NonBlocking Error : (%d)%s", rc, NtlGetErrorMessage( rc ) )
            return False


    pConnection = CServerConnection
    if None == pConnection:
        NET_LOGDL( "Connection Memory Allocate Error" )
        return False


    if False == pConnection.Create( self, socket, remoteAddr, encode, nPacketCount, nPacketSize ):
        NET_LOGDL( "Connection Create Error remoteAddr [%s]", remoteAddr.GetDottedAddr() )
        RELEASE_CONNECTION( pConnection )
        return False


    rc = socket.Connect( remoteAddr )
    if NTL_SUCCESS == rc:
        pConnection.SetState( CServerConnection.CONNECTED )
    else:
        if WSAEWOULDBLOCK == rc:
            pConnection.SetState( CServerConnection.CONNECTING )
        else:
            NET_LOGDL( "Socket Connect Error : (%d)%s", rc, NtlGetErrorMessage( rc ) )
            RELEASE_CONNECTION( pConnection )
            return False



    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()
    if False == m_serverList.insert( SERVERVAL(pConnection.GetRawSocket(), pConnection) ).second:
        NET_LOGDL( "Connection List Insert Error" )
        RELEASE_CONNECTION( pConnection )
        return False
    mutex.Unlock()


    # 이미 소켓을 컨넥션에 할당 했으므로 Detach 시켜서 Local Variable 소멸시 SocketClose를 막음
    socket.Detach()

    *pServerHandle = pConnection.GetRawSocket()


    if SOCKET_ERROR == WSAAsyncSelect( pConnection.GetRawSocket(), m_hWnd, WM_NETWORK_IO, FD_READ | FD_WRITE | FD_CLOSE | FD_CONNECT ):
        rc = WSAGetLastError()
        NET_LOGDL( "Socket AsyncSelect Error : (%d)%s", rc, NtlGetErrorMessage( rc ) )
        return False


    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Connected(self, hServer) -> "bool":
    pConnection = Acquire( hServer )
    if False == pConnection.IsValidPtr():
        return False


    pConnection.SetState( CServerConnection.CONNECTED )


    .PostMessage(m_hWnd, WM_CONNECTED, pConnection.GetRawSocket(), hServer)


    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Disconnect(self, hServer) -> "bool":
    pConnection = Acquire( hServer )
    if False == pConnection.IsValidPtr():
        return False

    #왜 있는지 모름.
    #_ASSERT( CServerConnection::CONNECTING == pConnection->GetState() );


    rc = shutdown( pConnection.GetRawSocket(), SD_BOTH )
    if ERROR_SUCCESS != rc:
        NET_LOGDL( "Socket shutdown Error : (%d)%s", rc, NtlGetErrorMessage( rc ) )
        return False


    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def InternalDisconnect(self, hServer) -> "bool":
    pConnection = Acquire( hServer )
    if False == pConnection.IsValidPtr():
        return False


    if pConnection.IsState( CServerConnection.CONNECTING ):
        .PostMessage(m_hWnd, WM_CONNECT_FAIL, pConnection.GetRawSocket(), hServer)
    else:
        .PostMessage(m_hWnd, WM_DISCONNECTED, pConnection.GetRawSocket(), hServer)


    pConnection.SetState( CServerConnection.DISCONNECTED )


    closesocket( pConnection.GetRawSocket() )

    Remove( hServer )


    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def NetMsgProc(self, wParam, lParam) -> "bool":
    pConnection = Acquire( wParam )
    if False == pConnection.IsValidPtr():
        #정상적으로 찾지 못할 경우가 있다.
        #NET_LOGDL( "Socket NetMsgProc Error, Find Error Connection[%u]", wParam );
        return False


    match lParam:
        case FD_CONNECT:
            Connected( wParam )
        break

        case FD_READ:
            dwRecvBytes = pConnection.Recv()

            if SOCKET_ERROR == dwRecvBytes:
                rc = WSAGetLastError()
                NET_LOGDL( "Connection Recv Error (%d)%s", rc, NtlGetErrorMessage( rc ) )

                InternalDisconnect( pConnection.GetHandle() )
            elif dwRecvBytes > 0:
                nResult = pConnection.RecvPendingData()
                if nResult > 0:
                    .PostMessage( m_hWnd, WM_INCOMING_PACKET, pConnection.GetRawSocket(), pConnection.GetRawSocket() )
                elif nResult < 0:
                    InternalDisconnect( pConnection.GetHandle() )
            else:
                pass  # TODO(snake): port the rest of this
        break

        case FD_WRITE:
            if pConnection.SendPendingData() > 0:
                if SOCKET_ERROR == pConnection.Send():
                    rc = WSAGetLastError()
                    if WSAEWOULDBLOCK != rc:
                        #NET_LOGDL( "Connection Send Error (%d)%s", rc, NtlGetErrorMessage( rc ) );
                        InternalDisconnect( pConnection.GetHandle() )
        break

        case FD_CLOSE:
            InternalDisconnect( wParam )
        break

        case _:
            break


    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def PeekPacket(self, hServer) -> None:
    pConnection = Acquire( hServer )
    if False == pConnection.IsValidPtr():
        return None


    pPacket = pConnection.GetRecvQueue().Peek()
    if None == pPacket:
        return None


    return pPacket.GetPacketData()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def PopPacket(self, hServer) -> None:
    pConnection = Acquire( hServer )
    if False == pConnection.IsValidPtr():
        return


    pPacket = pConnection.GetRecvQueue().Pop()
    SAFE_DELETE( pPacket )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def PushPacket(self, hServer, pData, nDataSize) -> "bool":
    pConnection = Acquire( hServer )
    if False == pConnection.IsValidPtr():
        return None


    if False == pConnection.IsState( CServerConnection.CONNECTED ):
        return False


    pPacket = CNtlPacket( pData, nDataSize )
    if False == pPacket.IsValidPacket():
        NET_LOGDL( "PushPacket Error, Packet wrong" )
        SAFE_DELETE( pPacket )
        return False


    pConnection.GetSendQueue().Push( pPacket )

    .PostMessage( m_hWnd, WM_NETWORK_IO, pConnection.GetRawSocket(), FD_WRITE )

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
CEventBaseNetworkImp .CEventBaseNetworkImp(CNtlClientNet * pClientNet)
super().__init__()  # was a C++ initializer list: 
    pass  # TODO(snake): port the rest of this
def CClientNetImp(pClientNet):
    Init()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
CEventBaseNetworkImp .~CEventBaseNetworkImp ()
    Destroy()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
void CEventBaseNetworkImp .Init()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
bool CEventBaseNetworkImp .Create(HWND hWnd, NtlClientNetEventCallback EventCallback, NtlClientNetLogCallback LogCallback, DWORD dwAliveTime, int nMaxConnection)
    UNREFERENCED_PARAMETER( hWnd )
    UNREFERENCED_PARAMETER( nMaxConnection )


    m_bProgress = True

    m_nCurConnection = 0

    m_pfnEventCallback = EventCallback

    m_pfnLogCallBack = LogCallback

    m_dwAliveTime = dwAliveTime



    if False == OpenEvent():
        NET_LOGDL( "OpenEvent Error" )
        return False


    if False == OpenThread():
        NET_LOGDL( "OpenThread Error" )
        return False


    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
#  [5/4/2006 zeroera] : 수정필요 : 디버그실행시에 종료하는 경우 교착상태 발생
void CEventBaseNetworkImp .Destroy()
    #  [10/13/2006 zeroera] : 수정필요 : 먼저 해제되어야만 하는 경우가 있다
    CClientNetImp.Destroy()

    for i in range(0, m_nCurConnection):
        WSACloseEvent( m_eventInfo.ahEvent[i] )
    m_nCurConnection = 0

    for it in range(m_eventInfo.eventFreeList.begin(), m_eventInfo.eventFreeList.end()):
        WSACloseEvent( *it )
    m_eventInfo.eventFreeList.clear()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# #if __SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__
bool CEventBaseNetworkImp .Connect(char* szServerAddress, WORD wPort, HSERVER * pServerHandle, bool bAsync, eNETCLIENT_ENCODE_TYPE encode, int nPacketCount, int nPacketSize, __int64 nBotID )
# #else
bool CEventBaseNetworkImp .Connect(char* szServerAddress, WORD wPort, HSERVER * pServerHandle, bool bAsync, eNETCLIENT_ENCODE_TYPE encode, int nPacketCount, int nPacketSize )
# #endif
if True:  # scoped block (python does not have those, so here is an if)
    _ASSERT( None != pServerHandle )

    if False != m_eventInfo.eventFreeList.empty():
        NET_LOGDL( "There is no more Event Objects" )
        return False


    socket: "CNtlSocket" = None
    CNtlSockAddr remoteAddr( szServerAddress, htons(wPort) )

    rc = socket.Create()
    if NTL_SUCCESS != rc:
        NET_LOGDL( "Socket Create Error : (%d)%s", rc, NtlGetErrorMessage( rc ) )
        return False

    if bAsync:
        rc = socket.SetNonBlocking( True )
        if NTL_SUCCESS != rc:
            NET_LOGDL( "Socket Set NonBlocking Error : (%d)%s", rc, NtlGetErrorMessage( rc ) )
            return False


    pConnection = CServerConnection
    if None == pConnection:
        NET_LOGDL( "Connection Memory Allocate Error" )
        return False


    if False == pConnection.Create( self, socket, remoteAddr, encode, nPacketCount, nPacketSize ):
        NET_LOGDL( "Connection Create Error" )
        RELEASE_CONNECTION( pConnection )
        return False

    ##if __SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__
    #	pConnection->SetCharacterPCID( nBotID );
    #	pConnection->CreateLogFile();
    ##endif//__SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__


    rc = socket.Connect( remoteAddr )
    if NTL_SUCCESS == rc:
        pConnection.SetState( CServerConnection.CONNECTED )
    else:
        if WSAEWOULDBLOCK == rc:
            pConnection.SetState( CServerConnection.CONNECTING )
        else:
            NET_LOGDL( "Socket Connect Error : (%d)%s", rc, NtlGetErrorMessage( rc ) )
            RELEASE_CONNECTION( pConnection )
            return False


    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()
    if False == m_serverList.insert( SERVERVAL(pConnection.GetRawSocket(), pConnection) ).second:
        NET_LOGDL( "Connection List Insert Error" )
        RELEASE_CONNECTION( pConnection )
        return False


    # 이미 소켓을 컨넥션에 할당 했으므로 Detach 시켜서 Local Variable 소멸시 SocketClose를 막음
    socket.Detach()
    *pServerHandle = pConnection.GetRawSocket()


    # 이벤트
    nIndex = m_nCurConnection

    newEvent = m_eventInfo.eventFreeList.front()
    m_eventInfo.eventFreeList.pop_front()

    m_eventInfo.ahServer[ nIndex ] = pConnection.GetHandle()
    m_eventInfo.ahEvent[ nIndex ] = newEvent

    m_nCurConnection += 1

    if SOCKET_ERROR == WSAEventSelect( pConnection.GetRawSocket(), newEvent ,FD_READ | FD_WRITE | FD_CLOSE | FD_CONNECT ):
        rc = WSAGetLastError()
        NET_LOGDL( "Socket AsyncSelect Error : (%d)%s", rc, NtlGetErrorMessage( rc ) )
        return False


    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Connected(self, hServer) -> "bool":
    pConnection = Acquire( hServer )
    if False == pConnection.IsValidPtr():
        return False


    pConnection.SetState( CServerConnection.CONNECTED )


    if m_pfnEventCallback:
        m_pfnEventCallback( hServer, NETCLIENT_EVENT_CONNECTED)
    else:
        m_pClientNetRef.OnNetEventProc( hServer, NETCLIENT_EVENT_CONNECTED )


    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Disconnect(self, hServer) -> "bool":
    pConnection = Acquire( hServer )
    if False == pConnection.IsValidPtr():
        return False


    rc = shutdown( pConnection.GetRawSocket(), SD_BOTH )
    if ERROR_SUCCESS != rc:
        NET_LOGDL( "Socket shutdown Error : (%d)%s", rc, NtlGetErrorMessage( rc ) )
        return False


    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def InternalDisconnect(self, hServer) -> "bool":
    pConnection = Acquire( hServer )
    if False == pConnection.IsValidPtr():
        return False


    if pConnection.IsState( CServerConnection.CONNECTING ):
        if m_pfnEventCallback:
            m_pfnEventCallback( hServer, NETCLIENT_EVENT_CONNECT_FAIL )
        else:
            m_pClientNetRef.OnNetEventProc( hServer, NETCLIENT_EVENT_CONNECT_FAIL )
    else:
        if m_pfnEventCallback:
            m_pfnEventCallback( hServer, NETCLIENT_EVENT_DISCONNECTED )
        else:
            m_pClientNetRef.OnNetEventProc( hServer, NETCLIENT_EVENT_DISCONNECTED )


    pConnection.SetState( CServerConnection.DISCONNECTED )


    # 해당 컨넥션의 이벤트 해제
    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()

    for i in range(0, m_nCurConnection):
        if m_eventInfo.ahServer[ i ] == pConnection.GetHandle():
            # 이벤트 배열 정리
            m_eventInfo.eventFreeList.push_back( m_eventInfo.ahEvent[ i ] )

            m_eventInfo.ahEvent[ i ] = m_eventInfo.ahEvent[ m_nCurConnection - 1 ]
            m_eventInfo.ahServer[ i ] = m_eventInfo.ahServer[ m_nCurConnection - 1 ]

            m_eventInfo.ahEvent[ m_nCurConnection - 1 ] = INVALID_HANDLE_VALUE
            m_eventInfo.ahServer[ m_nCurConnection - 1 ] = INVALID_HSERVER

            m_nCurConnection -= 1

            break
    mutex.Unlock()

    Remove( hServer )


    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def PeekPacket(self, hServer) -> None:
    pConnection = Acquire( hServer )
    if False == pConnection.IsValidPtr():
        return None


    pPacket = pConnection.GetRecvQueue().Peek()
    if None == pPacket:
        return None

    return pPacket.GetPacketData()

# #if __SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__
#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SGPeekPacket(self, hServer) -> None:
    pConnection = Acquire( hServer )
    if False == pConnection.IsValidPtr():
        return None


    pPacket = pConnection.GetRecvQueue().Peek()
    if None == pPacket:
        return None


    return pPacket
# #endif //end of #if __SGPRO_BOTSYSTEM_SENDANDRECVTESTCODE__

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def PopPacket(self, hServer) -> None:
    pConnection = Acquire( hServer )
    if False == pConnection.IsValidPtr():
        return


    pPacket = pConnection.GetRecvQueue().Pop()
    SAFE_DELETE( pPacket )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
def PushPacket(self, hServer, pData, nDataSize) -> "bool":
    # Application Thread와 Event Thread 양쪽에서 접근 가능하므로 동기화
    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()

    pConnection = Acquire( hServer )
    if False == pConnection.IsValidPtr():
        return False


    if False == pConnection.IsState( CServerConnection.CONNECTED ):
        return False

    pPacket = CNtlPacket( pData, nDataSize )
    if False == pPacket.IsValidPacket():
        NET_LOGDL( "PushPacket Error, Packet wrong" )
        SAFE_DELETE( pPacket )
        return False

    pConnection.GetSendQueue().Push( pPacket )

    if pConnection.SendPendingData() > 0:
        if SOCKET_ERROR == pConnection.Send():
            rc = WSAGetLastError()
            if WSAEWOULDBLOCK != rc:
                #NET_LOGDL( "Connection Send Error, (%d)%s", rc, NtlGetErrorMessage( rc ) );
                InternalDisconnect( pConnection.GetHandle() )


    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def OnThreadProc(self) -> None:
    dwIndex = 0
    wsaNetworkEvents: "WSANETWORKEVENTS" = None


    dwTickOld = 0
    dwTickCur = 0
    dwTickOld = dwTickCur = GetTickCount()

    while m_bProgress:
        Sleep(1)

        dwEventTotal = m_nCurConnection

        #  [5/23/2007 zeroera] : EventTotal 0 When I come in, I get an error in Windows 2000
        if 0 == dwEventTotal:
            Sleep( 1000 )
            continue


        dwIndex = WSAWaitForMultipleEvents( dwEventTotal, m_eventInfo.ahEvent, False, 1000, False )



        dwTickCur = GetTickCount()
        if dwTickCur - dwTickOld >= m_dwAliveTime:
            DoAlive()
            dwTickOld = dwTickCur


        if WSA_WAIT_FAILED == dwIndex:
            rc = WSAGetLastError()
            NET_LOGDL( "WSAWaitForMultipleEvents Fail (%d)%s", rc, NtlGetErrorMessage(rc) )
            continue


        if WSA_WAIT_TIMEOUT == dwIndex:
            continue


        #dwIndex = dwIndex - WSA_WAIT_EVENT_0;


        #// 선점순서에 의한 불공평항 event 처리 보정
        #for( DWORD i = dwIndex; i < dwEventTotal; i++ )
        #{
        #	dwIndex = WSAWaitForMultipleEvents( 1, &m_eventInfo.ahEvent[i], FALSE, 0, FALSE );
        #	if( dwIndex == WAIT_FAILED || dwIndex == WSA_WAIT_TIMEOUT )
        #	{
        #		continue;
        #	}

        i = dwIndex

        pConnection = Acquire( m_eventInfo.ahServer[i] )
        if False == pConnection.IsValidPtr():
            #NET_LOGDL( "Connection Find Error" );
            continue

        if SOCKET_ERROR == WSAEnumNetworkEvents( m_eventInfo.ahServer[i], m_eventInfo.ahEvent[i], wsaNetworkEvents ):
            rc = WSAGetLastError()
            #NET_LOGDL( "WSAEnumNetworkEvents Fail (%d)%s", rc, NtlGetErrorMessage(rc) );
            continue


        if wsaNetworkEvents.lNetworkEvents & FD_CONNECT:
            if 0 != wsaNetworkEvents.iErrorCode[FD_CONNECT_BIT]:
                rc = wsaNetworkEvents.iErrorCode[FD_CONNECT_BIT]
                NET_LOGDL( "WSAEnumNetworkEvents FD_CONNECT_BIT Fail (%d)%s", rc, NtlGetErrorMessage(rc) )

                InternalDisconnect( pConnection.GetHandle() )
            else:
                Connected( pConnection.GetHandle() )


        if wsaNetworkEvents.lNetworkEvents & FD_READ:
            if 0 != wsaNetworkEvents.iErrorCode[FD_READ_BIT]:
                rc = wsaNetworkEvents.iErrorCode[FD_READ_BIT]
                NET_LOGDL( "WSAEnumNetworkEvents FD_READ Fail (%d)%s", rc, NtlGetErrorMessage(rc) )
                continue

            dwRecvBytes = pConnection.Recv()

            if SOCKET_ERROR == dwRecvBytes:
                rc = WSAGetLastError()
                NET_LOGDL( "Connection Recv Error, (%d)%s", rc, NtlGetErrorMessage( rc ) )

                InternalDisconnect( pConnection.GetHandle() )
            elif dwRecvBytes > 0:
                nResult = pConnection.RecvPendingData()
                if nResult < 0:
                    NET_LOGDL( "Connection RecvPendingData Error, Result(%d)", nResult )
                    InternalDisconnect( pConnection.GetHandle() )
            else:
                pass  # TODO(snake): port the rest of this


        if wsaNetworkEvents.lNetworkEvents & FD_WRITE:
            if 0 != wsaNetworkEvents.iErrorCode[FD_WRITE_BIT]:
                rc = wsaNetworkEvents.iErrorCode[FD_WRITE_BIT]
                NET_LOGDL( "WSAEnumNetworkEvents FD_WRITE Fail (%d)%s", rc, NtlGetErrorMessage(rc) )
                continue

            # if( pConnection->SendPendingData() > 0 )
            # {
            # if( SOCKET_ERROR == pConnection->Send() )
            # {
            # int rc = WSAGetLastError();
            # if( WSAEWOULDBLOCK != rc )
            # {
            # NETL_LOGDL("Connection Send Error, (%d)%s", rc, NtlGetErrorMessage( rc ) );
            # InternalDisconnect( pConnection->GetHandle() );
            # }
            # }
            # }


        if wsaNetworkEvents.lNetworkEvents & FD_CLOSE:
            if 0 != wsaNetworkEvents.iErrorCode[FD_CLOSE_BIT]:
                rc = wsaNetworkEvents.iErrorCode[FD_CLOSE_BIT]
                NET_LOGDL( "WSAEnumNetworkEvents FD_CLOSE_BIT Fail (%d)%s", rc, NtlGetErrorMessage(rc) )

            InternalDisconnect( pConnection.GetHandle() )


        #} // end of for

    # end of while


#-----------------------------------------------------------------------------------
#		Purpose	: WSAEventSelect에 사용할 Event를 생성
#		Return	:
#-----------------------------------------------------------------------------------
def OpenEvent(self) -> "bool":
    for i in range(0, WSA_MAXIMUM_WAIT_EVENTS):
        openEvent = WSACreateEvent()

        m_eventInfo.eventFreeList.push_back( openEvent )

    return True

# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlConnection.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlConnection.h` (530 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlConnection.h
#
#	Begin		:	2005-12-19
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:	Network IO Connection Class
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature


from NtlBitFlag import *  # noqa: F403 (it is fine)
from NtlIOCP import *  # noqa: F403 (it is fine)
from NtlSocket import *  # noqa: F403 (it is fine)
from NtlNetBuffer import *  # noqa: F403 (it is fine)
from NtlPacketEncoder import *  # noqa: F403 (it is fine)

from NtlMutex import *  # noqa: F403 (it is fine)

from PeekerQueue import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
CONNECTION_KEEP_ALIVE_CHECK_TIME = 15 * 1000
#-----------------------------------------------------------------------------------


CNtlNetwork = object  # forward declaration (python: "what is a forward declaration")
CNtlSession = object  # forward declaration (python: "what is a forward declaration")
CNtlAcceptor = object  # forward declaration (python: "what is a forward declaration")
CNtlConnector = object  # forward declaration (python: "what is a forward declaration")


class CNtlConnection:
    # friend class CIocpWorkerThread  (python has no friends)
    # friend class CNtlSession  (python has no friends)

    self.c_Auth_TimeOver = 600000
    self.c_ConnectionFlooding = 60000

    # public:  (we are all consenting adults here)

    class eCONTROLFLAG(IntEnum):
        CONTROL_FLAG_DO_ALIVE = 0x01 << 0
        CONTROL_FLAG_CHECK_ALIVE = 0x01 << 1
        CONTROL_FLAG_CHECK_OPCODE = 0x01 << 2
        CONTROL_FLAG_USE_AUTH = 0x01 << 3
        CONTROL_FLAG_LIMITED_RECV_SIZE = 0x01 << 4

        MAX_CONTROL_FLAG = auto()


    class eSTATUS(IntEnum):
        STATUS_INIT = 0  # 초기상태
        STATUS_CREATE = auto()  # 생성상태
        STATUS_ACCEPT = auto()  # Accept 대기 상태
        STATUS_CONNECT = auto()  # Connect 대기 상태 ( AcceptEx, ConnectEx 에서 사용 )
        STATUS_ACTIVE = auto()  # 활동상태
        STATUS_CLOSE = auto()  # 닫힌 상태
        STATUS_SHUTDOWN = auto()  # 종료 상태
        STATUS_DESTROY = auto()  # 소멸 상태
        STATUS_CHANGE_PORT = auto()

        MAX_STATUS = auto()


    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pNetwork) -> "int": ...

    def Create(self, rSocket, rSockAddr, nPacketCount, nPacketSize) -> "bool": ...

    # public:  (we are all consenting adults here)


    def CompleteIO(self, pIOContext, dwParam) -> "int": ...

    def Close(self, bForce) -> None: ...




    # public:  (we are all consenting adults here)

    def GetMaxRecvPacketSize(self) -> "DWORD":
        return PACKET_MAX_SIZE

    def GetMaxSendPacketSize(self) -> "DWORD":
        return PACKET_MAX_SIZE

    def GetMaxRecvPacketCount(self) -> "DWORD":
        return DEF_PACKET_MAX_COUNT

    def GetMaxSendPacketCount(self) -> "DWORD":
        return DEF_PACKET_MAX_COUNT

    def GetAliveCheckTime(self) -> "DWORD":
        return CONNECTION_KEEP_ALIVE_CHECK_TIME

    def ResetAliveTime(self) -> None:
        m_dwAliveTime = 0


    # public:  (we are all consenting adults here)

    def Disconnect(self, bGraceful) -> "int": ...

    def CheckDisconnect(self, bGraceful) -> "int": ...

    def ValidCheck(self, dwTickDiff) -> "bool": ...

    def PacketLogTime(self, dwTickDiff) -> "bool": ...

    def IsShutdownable(self) -> "bool": ...

    def CanbeDestroy(self) -> "bool":
        return IsStatus(STATUS_DESTROY)

    def Shutdown(self) -> "int": ...


    # public:  (we are all consenting adults here)

    def RecvPackets(self, dwTransferedBytes) -> "int": ...

    # private:  (we are all consenting adults here)

    def PostSend_Ex(self) -> "int": ...

    def AddToSendBuffer(self, pPacket) -> "int": ...

    # public:  (we are all consenting adults here)


    def PostRecv(self) -> "int": ...

    def PostSend(self) -> "int": ...

    def PostAccept(self, pAcceptor) -> "int": ...

    def PostConnect(self, pConnector) -> "int": ...


    def CompleteRecv(self, dwTransferedBytes) -> "int": ...

    def CompleteSend(self, dwTransferedBytes) -> "int": ...

    def CompleteSend_Ex(self, dwTransferedBytes) -> "int": ...

    def CompleteAccept(self, dwTransferedBytes) -> "int": ...

    def CompleteConnect(self, dwTransferedBytes) -> "int": ...

    def SendPacket(self, pPacket) -> "int": ...

    def PostPacket(self, pPacket) -> "int": ...

    #int									Push(void* pData, DWORD dwSize);

    def PushPacket(self, pPacket) -> "int": ...

    def PopPacket(self, pPacket) -> "bool": ...

    def IsValidPacket(self, pvPacketHeader, wPacketLength) -> "bool": ...

    #virtual WORD						GetSequence(void * pvPacketData);





    # public:  (we are all consenting adults here)


    def GetRecvContext(self) -> "sIOCONTEXT":
        return &m_recvContext

    def GetSendContext(self) -> "sIOCONTEXT":
        return &m_sendContext

    def GetRecvBuffer(self) -> "CNtlNetBuffer":
        return &m_recvBuffer

    def GetSendBuffer(self) -> "CNtlNetBuffer":
        return &m_sendBuffer

    def GetSocket(self) -> "CNtlSocket":
        return m_socket

    def GetRemoteAddr(self) -> "CNtlSockAddr":
        return m_remoteAddr

    def GetLocalAddr(self) -> "CNtlSockAddr":
        return m_localAddr

    def SetAddress(self, pLocalAddr, pRemoteAddr) -> None: ...

    def GetRemoteIP(self) -> "char":
        return m_remoteAddr.GetDottedAddr()

    def GetRemotePort(self) -> "WORD":
        return m_remoteAddr.GetPort()

    def GetLocalIP(self) -> "char":
        return m_localAddr.GetDottedAddr()

    def GetLocalPort(self) -> "WORD":
        return m_localAddr.GetPort()

    def GetAddressInfo(self, pString, pPort, bRemote=True */) -> "bool": ...

    def GetConnector(self) -> "CNtlConnector":
        return m_pConnectorRef

    def GetAcceptor(self) -> "CNtlAcceptor":
        return m_pAcceptorRef

    def MakeSureCompletedPacket(self, pBuffer, pwPacketLength) -> "int": ...

    # public:  (we are all consenting adults here)

    def SetControlFlag(self, dwControlFlag) -> None:
        BIT_FLAG_SET( m_dwControlFlag, dwControlFlag)

    def UnsetControlFlag(self, dwControlFlag) -> None:
        BIT_FLAG_UNSET( m_dwControlFlag, dwControlFlag)

    def IsSetControlFlag(self, dwControlFlag) -> "bool":
        return BIT_FLAG_TEST( m_dwControlFlag, dwControlFlag)

    def SetPacketEncoder(self, pPacketEncoder) -> None:
        m_pPacketEncoder = pPacketEncoder

    def GetPacketEncoder(self) -> "CNtlPacketEncoder":
        return m_pPacketEncoder


    # public:  (we are all consenting adults here)

    def GetStatus(self) -> "eSTATUS": ...

    def SetStatus(self, status) -> None: ...

    def IsStatus(self, status) -> "bool": ...

    def ExchangeStatus(self, prevStatus, bResult, newStatus) -> "bool": ...

    def GetStatusString(self) -> "char": ...

    def IsConnected(self) -> "bool":
        return m_bConnected


    # public:  (we are all consenting adults here)

    def GetConnectTime(self) -> "DWORD":
        return m_dwConnectTime

    def GetBytesTotalSize(self) -> "DWORD":
        return GetBytesRecvSize() + GetBytesSendSize()
    def GetBytesRecvSize(self) -> "DWORD":
        return m_dwBytesRecvSize
    def GetBytesRecvSizeMax(self) -> "DWORD":
        return m_dwBytesRecvSizeMax
    def GetBytesSendSize(self) -> "DWORD":
        return m_dwBytesSendSize
    def GetBytesSendSizeMax(self) -> "DWORD":
        return m_dwBytesSendSizeMax
    def IncreaseBytesRecv(self, dwSize) -> None: ...
    def IncreaseBytesSend(self, dwSize) -> None: ...

    def GetPacktTotalCount(self) -> "DWORD":
        return GetPacketRecvCount() + GetPacketSendCount()
    def GetPacketRecvCount(self) -> "DWORD":
        return m_dwPacketRecvCount
    def GetPacketSendCount(self) -> "DWORD":
        return m_dwPacketSendCount
    def IncreasePacketRecv(self) -> None: ...
    def IncreasePacketSend(self) -> None: ...

    def GetRecvQueueMaxUseSize(self) -> "DWORD":
        return m_recvQueue.GetMaxUsedSize()
    def GetSendQueueMaxUseSize(self) -> "DWORD":
        return m_sendQueue.GetMaxUsedSize()

    def GetHeaderSize(self) -> "int":
        return PACKET_HEADSIZE
    def GetPacketLen(self, pHeaderPointer) -> "int": ...

    #virtual void						SetSequence(void* pvPacketData, WORD bySequence); //TODO


    # protected:  (we are all consenting adults here)

    def UpdateTrafficInfo(self, dwTransferedBytes) -> None: ...


    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def Destroy(self) -> None: ...

    # private:  (we are all consenting adults here)

    def CheckForSending(self, pPacket) -> "int": ...

    # private:  (we are all consenting adults here)

    def IncreasePostIoCount(self) -> None:
        InterlockedIncrement( (LONG*)&m_dwIoPostCount)

    def DecreasePostIoCount(self) -> None:
        InterlockedDecrement( (LONG*)&m_dwIoPostCount)


    # private:  (we are all consenting adults here)

    self.m_status: "eSTATUS" = None

    self.m_pNetworkRef: "CNtlNetwork" = None

    self.m_pAcceptorRef: "CNtlAcceptor" = None

    self.m_pConnectorRef: "CNtlConnector" = None

    self.m_dwIoPostCount: "DWORD" = None


    self.m_socket: "CNtlSocket" = None

    self.m_remoteAddr: "CNtlSockAddr" = None

    self.m_localAddr: "CNtlSockAddr" = None

    self.m_recvContext: "sIOCONTEXT" = None

    self.m_sendContext: "sIOCONTEXT" = None

    self.m_dwAliveTime: "DWORD" = None

    self.m_dwLogTime: "DWORD" = None


    # private:  (we are all consenting adults here)

    self.m_recvBuffer: "CNtlNetBuffer" = None

    self.m_sendBuffer: "CNtlNetBuffer" = None

    self.m_recvQueue: "CNtlNetQueue" = None

    self.m_sendQueue: "CNtlNetQueue" = None

    self.m_queSending: "CPeekerQueue" = None


    # protected:  (we are all consenting adults here)

    self.m_pPacketEncoder: "CNtlPacketEncoder" = None

    # private:  (we are all consenting adults here)

    self.HEAVY_TRAFFIC_TRANSFERRED_DATA_IN_BYTES = 20475
    self.HEAVY_TRAFFIC_INTERVAL_IN_MILLISECS = 4000

    # private:  (we are all consenting adults here)

    self.m_dwControlFlag: "DWORD" = None

    self.m_bSending: "bool" = None

    self.m_bDisconnect: "bool" = None

    self.m_bConnected: "bool" = None

    self.m_mutex: "CNtlMutex" = None

    self.m_mutexSend: "CNtlMutex" = None


    # private:  (we are all consenting adults here)

    self.m_dwConnectTime: "DWORD" = None

    self.m_dwBytesRecvSize: "DWORD" = None
    self.m_dwBytesSendSize: "DWORD" = None
    self.m_dwBytesRecvSizeMax: "DWORD" = None
    self.m_dwBytesSendSizeMax: "DWORD" = None

    self.m_dwPacketRecvCount: "DWORD" = None
    self.m_dwPacketSendCount: "DWORD" = None

    self.m_dwReceivedBytesForTrafficControl: "DWORD" = None
    self.m_dwTimeTrafficControlStarted: "DWORD" = None
    self.m_bIsTrafficHeavy: "bool" = None
    self.m_bHasWrittenHeavyTrafficLog: "bool" = None




#-----------------------------------------------------------------------------------
# inline function
#-----------------------------------------------------------------------------------
def IncreaseBytesRecv(self, dwSize) -> None:
    InterlockedExchangeAdd( (LONG*)&m_dwBytesRecvSize, dwSize )

    if dwSize > m_dwBytesRecvSizeMax:
        m_dwBytesRecvSizeMax = dwSize

def IncreaseBytesSend(self, dwSize) -> None:
    InterlockedExchangeAdd( (LONG*)&m_dwBytesSendSize, dwSize )

    if dwSize > m_dwBytesSendSizeMax:
        m_dwBytesSendSizeMax = dwSize

def IncreasePacketRecv(self) -> None:
    InterlockedIncrement( (LONG*)&m_dwPacketRecvCount )

def IncreasePacketSend(self) -> None:
    InterlockedIncrement( (LONG*)&m_dwPacketSendCount )

def GetStatus(self) -> "CNtlConnection.eSTATUS":
    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()

    status = m_status

    return status

def SetStatus(self, status) -> None:
    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()

    m_status = status

def IsStatus(self, status) -> "bool":
    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()

    return m_status == status


def ExchangeStatus(self, prevStatus, bResult, newStatus) -> "bool":
    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()

    if bResult:
        if prevStatus != m_status:
            return False
    else:
        if prevStatus == m_status:
            return False

    m_status = newStatus

    return True

#---------------------------------------------------------------------------------------
#
#---------------------------------------------------------------------------------------
def MakeSureCompletedPacket(self, pBuffer, pwPacketLength) -> "int":
    # If the header has not been completed
    if pBuffer.GetWorkRemainSize() < GetHeaderSize():
        return NTL_ERR_NET_PACKET_PENDING_HEADER


    nLinearSize = ( pBuffer.InGetQueueExtraPtr() - pBuffer.GetQueueWorkPtr() )

    # If the header is cut off from the buffer
    if nLinearSize < GetHeaderSize():
        .CopyMemory( pBuffer.InGetQueueExtraPtr(), pBuffer.InGetQueueBufferPtr(), GetHeaderSize() - nLinearSize )

    if m_pPacketEncoder:
        pass  # TODO(snake): port the rest of this
        #	int rc = m_pPacketEncoder->RxDecrypt( pBuffer->GetQueueWorkPtr() );
        #	if ( NTL_SUCCESS != rc )
        #	{
        #		return rc;
        #	}

    wPacketLen = GetPacketLen( pBuffer.GetQueueWorkPtr() )

    nPacketSize = GetHeaderSize() + wPacketLen
    if nPacketSize >= pBuffer.GetMaxPacketSize():
        NTL_PRINT(1, "ALLOWED PACKET SIZE %d - CUR PACKET SIZE %d, GetHeaderSize %u, wPacketLen %u, GetWorkRemainSize %u, nLinearSize %u\n", GetMaxSendPacketSize(), nPacketSize, GetHeaderSize(), wPacketLen, pBuffer.GetWorkRemainSize(), nLinearSize)
        return NTL_ERR_NET_PACKET_EXCEED_ALLOWED_SIZE


    # If the packet is not completed
    if pBuffer.GetWorkRemainSize() < nPacketSize:
        return NTL_ERR_NET_PACKET_PENDING_DATA


    #If the packet is truncated in the buffer
    if nLinearSize < nPacketSize:
        if nLinearSize < GetHeaderSize():
            .CopyMemory( pBuffer.GetQueueWorkPtr() + GetHeaderSize(), pBuffer.InGetQueueBufferPtr() + GetHeaderSize() - nLinearSize, wPacketLen )
        else:
            .CopyMemory( pBuffer.InGetQueueExtraPtr(), pBuffer.InGetQueueBufferPtr(), nPacketSize - nLinearSize )

    *pwPacketLength = nPacketSize

    return NTL_SUCCESS

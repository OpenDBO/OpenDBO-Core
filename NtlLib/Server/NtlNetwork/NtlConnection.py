# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlConnection.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlConnection.cpp` (1382 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlConnection.cpp
#
#	Begin		:	2005-12-19
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:	Network Connection Class
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from NtlConnection import *  # noqa: F403 (it is fine)

from NtlNetwork import *  # noqa: F403 (it is fine)
from NtlAcceptor import *  # noqa: F403 (it is fine)
from NtlConnector import *  # noqa: F403 (it is fine)

from NtlLog import *  # noqa: F403 (it is fine)
from NtlError import *  # noqa: F403 (it is fine)
from NtlThread import *  # noqa: F403 (it is fine)

from Utils import *  # noqa: F403 (it is fine)

from PacketBlock import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------------
# TODO List
#-----------------------------------------------------------------------------------
# @ PostRecv and the size when it all Post by PostSend are accumulated in the current buffer size
# This will consume a lot of kernel resource. Let's set the size to be transmitted and received at once put to use.
# In order to demonstrate the performance of each session will also consider placing a virtual function in the session
#-----------------------------------------------------------------------------------



#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
class CFunctionHelper:
    # public:  (we are all consenting adults here)
    def __init__(self, lpszFunctionName, pointer):
        super().__init__()  # was a C++ initializer list: m_lpszFunctionName(lpszFunctionName), m_pointer(pointer)
        #	NTL_PRINT( PRINT_SYSTEM, "Session[%X]\t%s\tBegin\t%s", m_pointer, m_lpszFunctionName, CNtlThread::GetCurrentThread()->GetName() );

    def __del__(self):
        pass  # TODO(snake): port the rest of this
        #	NTL_PRINT( PRINT_SYSTEM, "Session[%X]\t%s\tEnd\t%s", m_pointer, m_lpszFunctionName, CNtlThread::GetCurrentThread()->GetName() );

    # public:  (we are all consenting adults here)

    self.m_lpszFunctionName: "char" = None

    self.m_pointer: "void" = None

FUNCTION_BEGIN = lambda : CFunctionHelper __functionHelper(__FUNCTION__, self)
#-----------------------------------------------------------------------------------



#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
CONNECTION_KEEP_ALIVE_TIME = 5 * 1000  # 소켓 옵션 KEEP ALIVE 에 사용
CONNECTION_KEEP_ALIVE_INTERVAL = 1 * 1000  # 소켓 옵션 KEEP ALIVE 에 사용
#-----------------------------------------------------------------------------------


#-----------------------------------------------------------------------------------
# connection STATUS string
#-----------------------------------------------------------------------------------
char * s_connection_status_string[CNtlConnection.MAX_STATUS] =
    "STATUS_INIT",
    "STATUS_CREATE",
    "STATUS_ACCEPT",
    "STATUS_CONNECT",
    "STATUS_ACTIVE",
    "STATUS_CLOSE",
    "STATUS_SHUTDOWN",
    "STATUS_DESTROY",


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetStatusString(self) -> "char":
    if m_status >= MAX_STATUS:
        return "Unknown STATUS"

    return s_connection_status_string[ m_status ]


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self):
    super().__init__()  # was a C++ initializer list: m_queSending(20)
    FUNCTION_BEGIN()

    Init()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    FUNCTION_BEGIN()

    Destroy()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Init(self) -> None:
    FUNCTION_BEGIN()

    m_status = STATUS_INIT

    m_pNetworkRef = None
    m_pAcceptorRef = None
    m_pConnectorRef = None
    m_dwIoPostCount = 0

    m_recvBuffer.Clear()
    m_sendBuffer.Clear()
    m_recvContext.Clear()
    m_sendContext.Clear()
    m_recvContext.param = self
    m_sendContext.param = self
    m_pPacketEncoder = None

    m_dwControlFlag = 0
    m_dwAliveTime = 0

    m_bSending = False
    m_bDisconnect = False
    m_bConnected = False

    m_dwConnectTime = 0
    m_dwBytesRecvSize = 0
    m_dwBytesSendSize = 0
    m_dwBytesRecvSizeMax = 0
    m_dwBytesSendSizeMax = 0
    m_dwPacketRecvCount = 0
    m_dwPacketSendCount = 0

    m_dwReceivedBytesForTrafficControl = 0
    m_dwTimeTrafficControlStarted = GetTickCount()
    m_bIsTrafficHeavy = False
    m_bHasWrittenHeavyTrafficLog = False


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# Called by Acceptor TH, Connector TH
#-----------------------------------------------------------------------------------
def Create(self, pNetwork) -> "int":
    FUNCTION_BEGIN()


    if IsStatus( STATUS_CREATE ):
        NTL_PRINT(PRINT_SYSTEM, "true == IsStatus( STATUS_CREATE )")
        return NTL_ERR_NET_CONNECTION_STATUS_WRONG


    if None == pNetwork:
        NTL_PRINT(PRINT_SYSTEM, "NULL == pNetwork")
        return NTL_ERR_SYS_INPUT_PARAMETER_WRONG


    if None != m_pNetworkRef:
        NTL_PRINT(PRINT_SYSTEM, "NULL != m_pNetworkRef, m_pNetworkRef = %016x", m_pNetworkRef)
        return NTL_ERR_SYS_OBJECT_ALREADY_CREATED

    if False == m_recvBuffer.Create(GetMaxRecvPacketCount(), GetMaxRecvPacketSize()):
        return NTL_ERR_SYS_MEMORY_ALLOC_FAIL

    #new send buffer
    m_queSending.SetBufferLimit(GetMaxSendPacketCount())

    # if (false == m_sendBuffer.Create(1000, GetMaxSendPacketSize()))
    # {
    # return NTL_ERR_SYS_MEMORY_ALLOC_FAIL;
    # }

    rc = m_socket.Create( CNtlSocket.eSOCKET_TCP )
    if NTL_SUCCESS != rc:
        return rc


    rc = m_socket.SetKeepAlive( CONNECTION_KEEP_ALIVE_TIME, CONNECTION_KEEP_ALIVE_INTERVAL )
    if NTL_SUCCESS != rc:
        return rc


    rc = m_socket.SetLinger( True, 0 )
    if NTL_SUCCESS != rc:
        return rc

    m_pPacketEncoder = GetPacketEncoder()
    m_pNetworkRef = pNetwork


    SetStatus( STATUS_CREATE )

    return NTL_SUCCESS

def Create(self, rSocket, rSockAddr, nPacketCount, nPacketSize) -> "bool":
    if nPacketCount <= 0:
        nPacketCount = DEF_PACKET_MAX_COUNT

    if nPacketSize <= 0:
        nPacketSize = PACKET_MAX_SIZE

    if m_recvBuffer.Create(nPacketCount, nPacketSize):
        m_queSending.SetBufferLimit(nPacketCount)

        m_socket = rSocket
        m_remoteAddr = rSockAddr

        return True

    return False


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# Called by Dispatcher TH, Application TH, Acceptor TH, Connector TH,
#-----------------------------------------------------------------------------------
def Destroy(self) -> None:
    FUNCTION_BEGIN()

    m_socket.Shutdown( SD_BOTH )

    m_socket.Close()


    if m_pAcceptorRef:
        m_pAcceptorRef.OnDisconnected( m_bConnected )

    if m_pConnectorRef:
        m_pConnectorRef.OnDisconnected( m_bConnected )

    m_dwReceivedBytesForTrafficControl = 0
    m_dwTimeTrafficControlStarted = 0
    m_bIsTrafficHeavy = False
    m_bHasWrittenHeavyTrafficLog = False

def CheckForSending(self, pPacket) -> "int":
    if IsStatus(STATUS_ACTIVE) == False:
        return NTL_ERR_NET_CONNECTION_STATUS_WRONG

    if pPacket.IsValidPacket() == False:
        return NTL_ERR_NET_PACKET_INVALID

    if pPacket.GetPacketLen() > GetMaxSendPacketSize():
        return NTL_ERR_NET_PACKET_EXCEED_ALLOWED_SIZE

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# Called by Worker TH, Application TH ( PostRecv/PostSend/IOCP transfered 0 )
#-----------------------------------------------------------------------------------
def Close(self, bForce) -> None:
    UNREFERENCED_PARAMETER(bForce)
    FUNCTION_BEGIN()

    if False == ExchangeStatus( STATUS_CLOSE, False, STATUS_CLOSE ):
        return

    # The bottom, it is impossible in progress. Processor extinction due to the memory dwaem


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# Called by Application TH, Monitor TH
#-----------------------------------------------------------------------------------
def Disconnect(self, bGraceful) -> "int":
    FUNCTION_BEGIN()

    if bGraceful:
        m_socket.Shutdown( SD_SEND )
    else:
        m_socket.Shutdown( SD_BOTH )
        m_socket.Close()

    m_bDisconnect = True


    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CheckDisconnect(self, bGraceful) -> "int":
    FUNCTION_BEGIN()

    if not m_bDisconnect:
        if bGraceful:
            m_socket.Shutdown(SD_SEND)
        else:
            m_socket.Shutdown(SD_BOTH)
            m_socket.Close()

        m_bDisconnect = True

        return True

    return False


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# Called by Application TH, Monitor TH
#-----------------------------------------------------------------------------------
def Shutdown(self) -> "int":
    FUNCTION_BEGIN()


    SetStatus( STATUS_SHUTDOWN )


    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def RecvPackets(self, dwTransferedBytes) -> "int":
    FUNCTION_BEGIN()

    IncreaseBytesRecv(dwTransferedBytes)

    if not m_recvBuffer.IncreasePushPos(dwTransferedBytes):
        NTL_PRINT(PRINT_SYSTEM, "Session[%X] Recv Buffer OverFlow : BufferCur[%d] BufferMax[%d] TransferedBytes[%u]", self, m_recvBuffer.GetCurSize(), m_recvBuffer.GetQueueSize(), dwTransferedBytes)
        return NTL_ERR_NET_SESSION_RECV_BUFFER_OVERFLOW

    rc = NTL_SUCCESS
    wPacketLength = 0

    packet: "CNtlPacket" = None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        rc = MakeSureCompletedPacket(m_recvBuffer, wPacketLength)
        if NTL_SUCCESS != rc:
            if NTL_ERR_NET_PACKET_PENDING_HEADER == rc or NTL_ERR_NET_PACKET_PENDING_DATA == rc:
                break
            NTL_PRINT(PRINT_SYSTEM, "Session[%X] MakeSureCompletedPacket Error[%d:%s]", self, rc, NtlGetErrorMessage(rc))
            return rc

        if True != IsValidPacket(m_recvBuffer.GetQueueWorkPtr(), wPacketLength):
            NTL_PRINT(PRINT_SYSTEM, "true != IsValidPacket()")

        packet.AttachData(m_recvBuffer.GetQueueWorkPtr(), wPacketLength)

        m_recvBuffer.IncreaseWorkPos(wPacketLength)

        m_pNetworkRef.PostNetEventMessage(NETEVENT_RECV, self)

    if not (NTL_SUCCESS == rc): break  # end of do-while


    return NTL_SUCCESS

def PostSend_Ex(self) -> "int":
    FUNCTION_BEGIN()

    if False == IsStatus(STATUS_ACTIVE):
        Disconnect(False)
        return NTL_ERR_NET_CONNECTION_STATUS_WRONG


    dwFlags = 0
    dwSendBytes = 0
    nSendBufCount = 0

    m_sendContext.Reset()
    m_sendContext.iomode = IOMODE_SEND_EX

    m_queSending.PeekBuf(m_sendContext.wsabuf, 1, nSendBufCount)

    IncreasePostIoCount()
    #printf("nSendBufCount %i, len %lu \n", nSendBufCount, m_sendContext.wsabuf.len);
    rc = m_socket.SendEx(m_sendContext.wsabuf, nSendBufCount, dwSendBytes, dwFlags, m_sendContext)

    if NTL_SUCCESS != rc:
        DecreasePostIoCount()
        #NTL_PRINT(PRINT_SYSTEM, "Session[%X] PostSend_Ex Function Failed: (%d)%s", this, rc, NtlGetErrorMessage(rc));
        return rc

    return NTL_SUCCESS

def AddToSendBuffer(self, pPacket) -> "int":
    if CPacketBlock* pBlock = m_queSending.GetPacketBlock(pPacket.GetUsedSize()):
        pPacket.GetPacketHeader().packetSequence = WORD(m_dwPacketSendCount & PACKET_MAX_SEQUENCE)

        pBlock.Push(pPacket.GetPacketBuffer(), pPacket.GetUsedSize())

        IncreasePacketSend()

        return NTL_SUCCESS

    return NTL_ERR_NET_SESSION_SEND_BUFFER_OVERFLOW


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# Called by Worker TH ( IOCP )
#-----------------------------------------------------------------------------------
def CompleteIO(self, pIOContext, dwParam) -> "int":
    match pIOContext.iomode:
        case IOMODE_ACCEPT:
            return CompleteAccept( dwParam )

        case IOMODE_CONNECT:
            return CompleteConnect( dwParam )

        case IOMODE_RECV:
            return CompleteRecv( dwParam )

        case IOMODE_SEND:
            return CompleteSend( dwParam )

        case IOMODE_SEND_EX:
            return CompleteSend_Ex(dwParam)

        case _:
            return NTL_ERR_NET_INVALID_COMPLETE_IO_MODE


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# Called by Worker TH ( CompleteRecv, CompleteAccept )
#-----------------------------------------------------------------------------------
def PostRecv(self) -> "int":
    FUNCTION_BEGIN()

    if False == IsStatus( STATUS_ACTIVE ):
        Disconnect( False )
        return NTL_ERR_NET_SESSION_CLOSED  #if we do here NTL_SUCCESS then connection will stay forever active..

    if m_bIsTrafficHeavy == True:
        Disconnect(False)
        return NTL_ERR_NET_SESSION_CLOSED  #if we do here NTL_SUCCESS then connection will stay forever active..

    dwFlags = 0
    dwTransferedBytes = 0

    m_recvContext.Reset()
    m_recvContext.iomode = IOMODE_RECV
    m_recvContext.wsabuf.buf = m_recvBuffer.GetQueuePushPtr()
    m_recvContext.wsabuf.len = m_recvBuffer.GetPushAvailableSize()


    if IsSetControlFlag(CONTROL_FLAG_LIMITED_RECV_SIZE):
        dwLen = 0
        dwLen = m_bIsTrafficHeavy ? GetMaxRecvPacketCount() / DEF_PACKET_MAX_COUNT : GetMaxRecvPacketCount()
        if dwLen < m_recvContext.wsabuf.len:
            m_recvContext.wsabuf.len = dwLen


    #  [1/20/2007 zeroera] : Description: Considering that you adjust the appropriate buff size takes place, but the recv buffer overflow in case the client will send a Fake Packet appropriate deal
    if m_recvBuffer.GetPushAvailableSize() <= 0:
        Disconnect( False )

        NTL_PRINT(PRINT_SYSTEM, "Session[%X] m_recvBuffer.GetPushAvailableSize() <= 0, m_recvBuffer.GetPushAvailableSize() = %d", self, m_recvBuffer.GetPushAvailableSize() )
        return NTL_ERR_NET_SESSION_RECV_BUFFER_OVERFLOW

    IncreasePostIoCount()

    rc = m_socket.RecvEx( m_recvContext.wsabuf, 1, dwTransferedBytes, dwFlags, m_recvContext)

    if NTL_SUCCESS != rc:
        DecreasePostIoCount()

        NTL_PRINT(PRINT_SYSTEM, "Session[%X] RecvEx Function Failed (%d)%s", self, rc, NtlGetErrorMessage( rc ) )
        return rc

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# Called by App TH, Worker TH ( CompleteSend, PushPacket )
#-----------------------------------------------------------------------------------
def PostSend(self) -> "int":
    FUNCTION_BEGIN()

    if False == IsStatus( STATUS_ACTIVE ):
        Disconnect( False )
        return NTL_ERR_NET_CONNECTION_STATUS_WRONG


    dwFlags = 0
    dwSendBytes = 0

    m_sendContext.Reset()
    m_sendContext.iomode = IOMODE_SEND
    m_sendContext.wsabuf.buf = m_sendBuffer.GetQueuePopPtr()

    if m_sendBuffer.GetPopPos() + m_sendBuffer.GetCurSize() >= m_sendBuffer.GetQueueSize():

        #  [9/13/2007 zeroera] : EDIT: part modified to improve performance
        m_sendContext.wsabuf.len = m_sendBuffer.GetQueueSize() - m_sendBuffer.GetPopPos()

        #if( m_sendBuffer.GetQueueSize() <= m_sendBuffer.GetPopPos() )
        #{
        #	NTL_PRINT(PRINT_SYSTEM, "m_sendBuffer.GetQueueSize() <= m_sendBuffer.GetPopPos(), m_sendBuffer.GetQueueSize() = %d, m_sendBuffer.GetPopPos() = %d", m_sendBuffer.GetQueueSize(), m_sendBuffer.GetPopPos());
        #	Disconnect( false );
        #	return NTL_SUCCESS;
        #}
    else:
        m_sendContext.wsabuf.len = m_sendBuffer.GetCurSize()

        #if( m_sendBuffer.GetCurSize() <= 0 )
        #{
        #	NTL_PRINT(PRINT_SYSTEM, "m_sendBuffer.GetCurSize() <= 0, m_sendBuffer.GetCurSize() = %d", m_sendBuffer.GetCurSize());
        #	Disconnect( false );
        #	return NTL_SUCCESS;
        #}
    #printf("nSendBufCount 1, len %lu \n", m_sendContext.wsabuf.len);
    IncreasePostIoCount()

    rc = m_socket.SendEx( m_sendContext.wsabuf, 1, dwSendBytes, dwFlags, m_sendContext)

    if NTL_SUCCESS != rc:
        DecreasePostIoCount()

        NTL_PRINT(PRINT_SYSTEM,"Session[%X] SendEx Function Failed: (%d)%s", self, rc, NtlGetErrorMessage( rc ) )
        return rc

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# Called by Acceptor TH ( Run )
#-----------------------------------------------------------------------------------
def PostAccept(self, pAcceptor) -> "int":
    FUNCTION_BEGIN()

    if None == pAcceptor:
        return NTL_ERR_SYS_INPUT_PARAMETER_WRONG


    SetStatus( STATUS_ACCEPT )


    m_pAcceptorRef = pAcceptor


    dwBytes = 0

    m_recvContext.Reset()
    m_recvContext.iomode = IOMODE_ACCEPT
    m_recvContext.wsabuf.buf = m_recvBuffer.GetQueuePushPtr()
    m_recvContext.wsabuf.len = 0

    IncreasePostIoCount()
    m_pAcceptorRef.IncreaseCurAcceptingCount()


    rc = pAcceptor.GetListenSocket().AcceptEx( m_socket, m_recvContext.wsabuf.buf, 0, len(SOCKADDR_IN) + 16, len(SOCKADDR_IN) + 16, dwBytes, m_recvContext )

    if NTL_SUCCESS != rc:
        DecreasePostIoCount()
        m_pAcceptorRef.DecreaseCurAcceptingCount()

        NTL_PRINT(PRINT_SYSTEM, "Session[%X] AcceptEx Function Failed: (%d)%s", self, rc, NtlGetErrorMessage( rc ) )
        return rc


    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# Called by Connector TH ( Run )
#-----------------------------------------------------------------------------------
def PostConnect(self, pConnector) -> "int":
    FUNCTION_BEGIN()

    if None == pConnector:
        return NTL_ERR_SYS_INPUT_PARAMETER_WRONG

    SetStatus( STATUS_CONNECT )

    m_pConnectorRef = pConnector


    rc = m_socket.Connect( pConnector.GetConnectAddr() )
    if NTL_SUCCESS != rc:
        ERR_LOG(LOG_NETWORK, "Session[%X] Connect Function Failed: (%d)%s", self, rc, NtlGetErrorMessage(rc))
        #printf( "Session[%X] Connect Function Failed: (%d)%s", this, rc, NtlGetErrorMessage( rc ) );
        return rc


    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# Called by Worker TH ( IOCP )
#-----------------------------------------------------------------------------------
def CompleteRecv(self, dwTransferedBytes) -> "int":
    FUNCTION_BEGIN()

    # Remote close
    if 0 == dwTransferedBytes:
        return NTL_ERR_NET_SESSION_CLOSED


    UpdateTrafficInfo(dwTransferedBytes)


    rc = RecvPackets(dwTransferedBytes)
    if rc != NTL_SUCCESS:
        return rc

    rc = PostRecv()
    if rc != NTL_SUCCESS:
        return rc

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# Called by Worker TH ( IOCP )
#-----------------------------------------------------------------------------------
def CompleteSend(self, dwTransferedBytes) -> "int":
    FUNCTION_BEGIN()


    IncreaseBytesSend( dwTransferedBytes )


    CNtlLock lock(m_mutexSend)

    m_sendBuffer.IncreasePopPos( dwTransferedBytes )


    rc = 0

    #if (IsSetControlFlag(CONTROL_FLAG_USE_SEND_QUEUE))
    if True:  # scoped block (python does not have those, so here is an if)
        pSendPacket = m_sendQueue.PeekPacket()
        while pSendPacket:
            if m_sendBuffer.GetPushAvailableSize() <= pSendPacket.GetUsedSize():
                break

            memcpy(m_sendBuffer.GetQueuePushPtr(), pSendPacket.GetPacketBuffer(), pSendPacket.GetUsedSize())
            m_sendBuffer.IncreasePushPos(pSendPacket.GetUsedSize())
            IncreasePacketSend()

            m_sendQueue.PopPacket()
            SAFE_DELETE(pSendPacket)

            pSendPacket = m_sendQueue.PeekPacket()

    if m_sendBuffer.GetCurSize():
        rc = PostSend()
        if NTL_SUCCESS != rc:
            m_bSending = False

            Disconnect( False )

            ERR_LOG(LOG_NETWORK, "Session[%X] PostSend Error[%d:%s]", self, rc, NtlGetErrorMessage(rc))
            return rc
        else:
            m_bSending = True
    else:
        m_bSending = False

    return NTL_SUCCESS

def CompleteSend_Ex(self, dwTransferedBytes) -> "int":
    FUNCTION_BEGIN()

    IncreaseBytesSend(dwTransferedBytes)

    CNtlLock lock(m_mutexSend)

    m_queSending.RemoveMsg(dwTransferedBytes)

    if m_queSending.IsEmpty():
        m_bSending = False
    else:
        rc = PostSend_Ex()
        if rc != NTL_SUCCESS:
            m_bSending = False

            Disconnect(False)

            ERR_LOG(LOG_NETWORK, "Session[%X] CompleteSend_Ex Error[%d:%s]", self, rc, NtlGetErrorMessage(rc))

            return rc
        else:
            m_bSending = True

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# Called by Worker TH ( IOCP )
#-----------------------------------------------------------------------------------
def CompleteAccept(self, dwTransferedBytes) -> "int":
    FUNCTION_BEGIN()

    UpdateTrafficInfo(dwTransferedBytes)

    pLocalAddr = None
    pRemoteAddr = None
    nLocalAddrLen = 0
    nRemoteAddrLen = 0

    m_socket.GetAcceptExSockaddrs( m_recvContext.wsabuf.buf, 0, len(SOCKADDR_IN) + 16, len(SOCKADDR_IN) + 16, (SOCKADDR**) pLocalAddr, nLocalAddrLen, (SOCKADDR**) pRemoteAddr, nRemoteAddrLen)

    SetAddress( pLocalAddr, pRemoteAddr )
    ZeroMemory( m_recvContext.wsabuf.buf, len(SOCKADDR_IN) + 16 + len(SOCKADDR_IN) + 16 )
    m_bConnected = True

    rc = m_pNetworkRef.Associate( self, True )
    if NTL_SUCCESS != rc:
        ERR_LOG(LOG_NETWORK, "Session[%X] Associate Error[%d:%s]", self, rc, NtlGetErrorMessage(rc) )
        return rc

    if m_pNetworkRef.IsBlockedIp(m_remoteAddr.GetAddr()):
        ERR_LOG(LOG_NETWORK, "Session[%X] Connection from Blocked IP(%s).", self, m_remoteAddr.GetDottedAddr())
        return NTL_ERR_NET_CONNECTION_FROM_BLOCKED_IP

    SetStatus( STATUS_ACTIVE )
    m_dwConnectTime = GetTickCount()

    m_pAcceptorRef.OnAccepted(self)

    m_pNetworkRef.PostNetEventMessage( NETEVENT_ACCEPT, self )


    rc = PostRecv()
    if NTL_SUCCESS != rc:
        return rc


    #NTL_PRINT(PRINT_SYSTEM, "Session[%X]\tCompleteAccept Called Local[%s:%u] Remote[%s:%u]", this, GetLocalIP(), GetLocalPort(), GetRemoteIP(), GetRemotePort());

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# Called by Worker TH ( IOCP )
#-----------------------------------------------------------------------------------
def CompleteConnect(self, dwTransferedBytes) -> "int":
    FUNCTION_BEGIN()

    UpdateTrafficInfo(dwTransferedBytes)

    m_socket.GetPeerAddr( m_remoteAddr )
    m_socket.GetLocalAddr( m_localAddr )
    m_bConnected = True

    rc = m_pNetworkRef.Associate( self, True )
    if NTL_SUCCESS != rc:
        NTL_PRINT(PRINT_SYSTEM, "Session[%X] CompleteConnect Error[%d:%s]", self, rc, NtlGetErrorMessage(rc) )
        return rc

    SetStatus( STATUS_ACTIVE )
    m_dwConnectTime = GetTickCount()


    m_pConnectorRef.OnConnected()


    m_pNetworkRef.PostNetEventMessage( NETEVENT_CONNECT, self )

    rc = PostRecv()
    if NTL_SUCCESS != rc:
        return rc



    NTL_PRINT(PRINT_SYSTEM, "Session[%X]\tCompleteConnect Called Local[%s:%u] Remote[%s:%u]", self, GetLocalIP(), GetLocalPort(), GetRemoteIP(), GetRemotePort() )


    return NTL_SUCCESS

def SendPacket(self, pPacket) -> "int":
    FUNCTION_BEGIN()

    nRes = CheckForSending(pPacket)

    if nRes != NTL_SUCCESS:
        return nRes

    CNtlLock lock(m_mutexSend)

    #if (NtlWrapper::CEncoderEx::CheckForAuth((NtlWrapper::CEncoderEx *)&pointer->m_pEncoderRecv, packet))
    #{

    nRes = AddToSendBuffer(pPacket)
    if nRes != NTL_SUCCESS:
        return nRes

    if m_bSending:
        return NTL_SUCCESS

    nRes = PostSend_Ex()
    if nRes != NTL_SUCCESS:
        return nRes

    m_bSending = True

    #}

    return NTL_SUCCESS

def PostPacket(self, pPacket) -> "int":
    FUNCTION_BEGIN()

    nRes = CheckForSending(pPacket)

    if nRes != NTL_SUCCESS:
        return nRes

    CNtlLock lock(m_mutexSend)

    #if (NtlWrapper::CEncoderEx::CheckForAuth((NtlWrapper::CEncoderEx *)&pointer->m_pEncoderRecv, packet))
    #{

    nRes = AddToSendBuffer(pPacket)

    #}

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# Called by Worker TH ( CompleteAccept )
#-----------------------------------------------------------------------------------
def SetAddress(self, pLocalAddr, pRemoteAddr) -> None:
    FUNCTION_BEGIN()


    m_localAddr = *pLocalAddr
    m_remoteAddr = *pRemoteAddr


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# Called by Worker TH ( CompleteRecv )
#-----------------------------------------------------------------------------------
def PopPacket(self, pPacket) -> "bool":
    FUNCTION_BEGIN()

    if None == pPacket:
        NTL_PRINT(PRINT_SYSTEM,"NULL == pPacket")
        return False


    nPacketLen = GetPacketLen( m_recvBuffer.GetQueuePopPtr() )

    pPacket.AttachData( m_recvBuffer.GetQueuePopPtr(), (GetHeaderSize() + nPacketLen) )

    if False == pPacket.IsValidPacket():
        return False

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def IsValidPacket(self, pvPacketHeader, wPacketLength) -> "bool":
    if GetHeaderSize() > wPacketLength:
        return False

    packet: "CNtlPacket" = None
    packet.AttachData(pvPacketHeader, wPacketLength)

    return packet.IsValidPacket()

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
#WORD CNtlConnection::GetSequence(void * pvPacketData)
#{
#	LPPACKETDATA pData = (LPPACKETDATA)pvPacketData;

#	return pData->packetSequence;
#}


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# Called by App TH, Worker TH ( Send )
#-----------------------------------------------------------------------------------
def PushPacket(self, pPacket) -> "int":
    FUNCTION_BEGIN()


    if False == IsStatus( STATUS_ACTIVE ):
        return NTL_ERR_NET_CONNECTION_STATUS_WRONG

    if False == pPacket.IsValidPacket():
        return NTL_ERR_NET_PACKET_INVALID

    CNtlLock lock(m_mutexSend)

    if pPacket.GetPacketLen() > GetMaxSendPacketSize():
        return NTL_ERR_NET_PACKET_EXCEED_ALLOWED_SIZE


    if m_sendBuffer.GetPushAvailableSize() <= pPacket.GetUsedSize():
        #printf("m_sendBuffer.GetPushAvailableSize() %u <= pPacket->GetUsedSize() %u \n", m_sendBuffer.GetPushAvailableSize(), pPacket->GetUsedSize());
        pQueuedPacket = CNtlPacket(*pPacket)
        if None == pQueuedPacket:
            return NTL_ERR_SYS_MEMORY_ALLOC_FAIL

        if False == m_sendQueue.PushPacket(pQueuedPacket):
            SAFE_DELETE(pQueuedPacket)

            return NTL_ERR_NET_SESSION_SEND_BUFFER_OVERFLOW

        return NTL_SUCCESS

    memcpy( m_sendBuffer.GetQueuePushPtr(), pPacket.GetPacketBuffer(), pPacket.GetUsedSize() )

    rc = NTL_SUCCESS

    m_sendBuffer.IncreasePushPos( pPacket.GetUsedSize() )
    IncreasePacketSend()


    if False == m_bSending:
        rc = PostSend()
        if NTL_SUCCESS != rc:
            return rc

        m_bSending = True

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# Called by Monitor TH ( Valid Check )
#-----------------------------------------------------------------------------------
def ValidCheck(self, dwTickDiff) -> "bool":
    if IsSetControlFlag( CONTROL_FLAG_CHECK_ALIVE ):
        m_dwAliveTime += dwTickDiff

        if m_dwAliveTime >= GetAliveCheckTime():
            return False

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def PacketLogTime(self, dwTickDiff) -> "bool":
    m_dwLogTime += dwTickDiff
    if m_dwLogTime >= c_ConnectionFlooding:
        m_dwLogTime = 0
        return True

    return False


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def IsShutdownable(self) -> "bool":
    if IsStatus( STATUS_CLOSE ):
        if 0 == InterlockedCompareExchange( (LONG*)&m_dwIoPostCount, 0, 0 ):
            return True

    return False


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetAddressInfo(self, pString, pPort, bRemote=True */) -> "bool":
    if bRemote:
        pString.GetString().assign( GetRemoteAddr().GetDottedAddr() )
        *pPort = GetRemoteAddr().GetPort()
    else:
        pString.GetString().assign( GetLocalAddr().GetDottedAddr() )
        *pPort = GetLocalAddr().GetPort()

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetPacketLen(self, pHeaderPointer) -> "int":
    pHeader = pHeaderPointer
    return pHeader.wPacketLen


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
#void CNtlConnection::SetSequence(void* pvPacketData, WORD bySequence)
#{
#	LPPACKETDATA pData = (LPPACKETDATA)pvPacketData;
#
#	pData->packetSequence = bySequence;
#}


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
#bool CNtlConnection::HasValidSequence(void* pvPacketData, WORD wSequence)
#{
#	LPPACKETDATA pData = (LPPACKETDATA)pvPacketData;
#
#	return wSequence == pData->packetSequence;
#	return false;
#}


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def UpdateTrafficInfo(self, dwTransferedBytes) -> None:
    if not IsSetControlFlag(CONTROL_FLAG_LIMITED_RECV_SIZE):
        return

    dwNow = GetTickCount()

    m_dwReceivedBytesForTrafficControl = UnsignedSafeIncrease<DWORD>(m_dwReceivedBytesForTrafficControl, dwTransferedBytes)

    if not m_bIsTrafficHeavy and HEAVY_TRAFFIC_TRANSFERRED_DATA_IN_BYTES < m_dwReceivedBytesForTrafficControl:
        #ERR_LOG(LOG_NETWORK, "Traffic Info.(Remote IP : %s, Local Port : %u) [%u] bytes, [%u] millisecs", GetRemoteIP(), GetLocalPort(), m_dwReceivedBytesForTrafficControl, dwNow - m_dwTimeTrafficControlStarted);

        if HEAVY_TRAFFIC_INTERVAL_IN_MILLISECS <= dwNow - m_dwTimeTrafficControlStarted:
            m_dwReceivedBytesForTrafficControl = 0
            m_dwTimeTrafficControlStarted = dwNow
        else:
            m_bIsTrafficHeavy = True

            m_pNetworkRef.RegisterBlockedIp(GetRemoteAddr().GetAddr())

            if not m_bHasWrittenHeavyTrafficLog:
                ERR_LOG(LOG_NETWORK, "Heavy Traffic Mode.(Remote IP : %s, Local Port : %u) [%u] bytes, [%u] millisecs, [%u] bytes/secs", GetRemoteIP(), GetLocalPort(), m_dwReceivedBytesForTrafficControl, dwNow - m_dwTimeTrafficControlStarted, m_dwReceivedBytesForTrafficControl / dwNow - m_dwTimeTrafficControlStarted)
                m_bHasWrittenHeavyTrafficLog = True

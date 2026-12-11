# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlSession.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlSession.cpp` (250 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlSession.cpp
#
#	Begin		:	2005-12-13
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:	Network Session Class
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from NtlSession import *  # noqa: F403 (it is fine)

from NtlPacketSYS import *  # noqa: F403 (it is fine)
from NtlLog import *  # noqa: F403 (it is fine)
from NtlError import *  # noqa: F403 (it is fine)

from NtlAcceptor import *  # noqa: F403 (it is fine)
from NtlNetwork import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self, sessionType):
    super().__init__()  # was a C++ initializer list: 
        pass  # TODO(snake): port the rest of this
    m_sessionType( sessionType )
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
    m_hSession = INVALID_HSESSION

    m_hAcceptingSession = INVALID_HSESSION

    m_dwReferenceCount = 1

    m_nDecryptionFailureCount = 0

    m_uniqueHandle = INVALID_HSESSION


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Destroy(self) -> None:
    m_uniqueHandle = INVALID_HSESSION

    if IsConnected():
        pass  # TODO(snake): port the rest of this
        # NTL_LOG( LOG_TRAFFIC, "%u,%s,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%d,%d",
        # GetSessionType(), GetRemoteIP(), GetRemotePort(),
        # GetTickCount() - GetConnectTime(),
        # GetBytesTotalSize(),
        # GetBytesRecvSize(),
        # GetBytesRecvSizeMax(),
        # GetBytesSendSize(),
        # GetBytesSendSizeMax(),
        # GetPacktTotalCount(),
        # GetPacketRecvCount(),
        # GetPacketSendCount(),
        # GetRecvQueueMaxUseSize(),
        # GetSendQueueMaxUseSize(),
        # GetRecvBuffer()->GetQueueLoopCount(),
        # GetSendBuffer()->GetQueueLoopCount() );


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Acquire(self) -> None:
    InterlockedIncrement( (LONG*)&m_dwReferenceCount )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Release(self) -> None:
    if 0 == InterlockedDecrement( (LONG*)&m_dwReferenceCount ):
        del self


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def IsInternalConnection(self, pIp) -> "bool":
    # #if defined(NTL_INTERNAL_ADDRESS_PREFIX)  (preprocessor? i barely know her)
    # #undef NTL_INTERNAL_ADDRESS_PREFIX
    # #endif

    NTL_INTERNAL_ADDRESS_PREFIX = "10.0.0."
    if None == pIp:
        return False

    if 0 == strncmp(pIp, NTL_INTERNAL_ADDRESS_PREFIX, strlen(NTL_INTERNAL_ADDRESS_PREFIX)):
        return True
    else:
        return False
    # #undef NTL_INTERNAL_ADDRESS_PREFIX

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def OnConnect(self) -> "int":
    m_uniqueHandle = rand() % INVALID_HSESSION - 1

    return NTL_SUCCESS

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def OnAccept(self) -> "int":
    m_uniqueHandle = rand() % INVALID_HSESSION - 1

    return NTL_SUCCESS

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def OnDispatch(self, pPacket) -> "int":
    pPacketData = pPacket.GetPacketData()
    #printf("CNtlSession::OnDispatch | pPacketData->wOpCode: %u \n", pPacketData->wOpCode);
    match pPacketData.wOpCode:
        case SYS_ALIVE:
            ResetAliveTime()
        break

        case _:
            ERR_LOG( LOG_NETWORK, "SessionType[%u] Send Wrong Packet[%u]", m_sessionType, pPacketData.wOpCode )
        return NTL_ERR_NET_PACKET_OPCODE_WRONG

    return NTL_SUCCESS

def ProcessPacket(self) -> "int":
    rc = NTL_SUCCESS

    packet: "CNtlPacket" = None
    if PopPacket(packet):
        nPacketLen = GetPacketLen((packet.GetPacketHeader()))

        if m_pPacketEncoder and m_pPacketEncoder.RxDecrypt(packet, GetPacketRecvCount() & PACKET_MAX_SEQUENCE) != NTL_SUCCESS:
            if ALLOWED_DECRYPTION_FAILURE_COUNT < m_nDecryptionFailureCount += 1:
                m_pNetworkRef.RegisterBlockedIp(GetRemoteAddr().GetAddr())
                SetStatus(STATUS_CLOSE)

                if CheckDisconnect(False):
                    ERR_LOG(LOG_NETWORK,"Session[%X] : Diconnecting due to too many decryption failure. Local Port[%u], Remote IP[%s]", self, GetLocalPort(), GetRemoteIP())

                m_nDecryptionFailureCount = 0
        else:
            if packet.GetPacketHeader().packetSequence != WORD(GetPacketRecvCount() & PACKET_MAX_SEQUENCE):
                ERR_LOG(LOG_NETWORK, "Session[%X] Sequence Error PacketSEQ[%u] CurrentSEQ[%u]", self, packet.GetPacketHeader().packetSequence, (GetPacketRecvCount() & PACKET_MAX_SEQUENCE))
                return NTL_ERR_NET_PACKET_SEQUENCE_FAIL

            IncreasePacketRecv()

            if PadsReceivedPackets():
                # handlers read the whole struct of the opcode, a shorter packet would read past its end
                paddedPacket: "CNtlPacket" = None
                paddedPacket.InitPaddedCopy(packet, WORD(GetHeaderSize() + GetMaxRecvPacketSize()))

                rc = OnDispatch(paddedPacket)  #dispatch
            else:
                rc = OnDispatch(packet)  #dispatch

        GetRecvBuffer().IncreasePopPos(GetHeaderSize() + nPacketLen)
    else:
        ERR_LOG(LOG_NETWORK, "Session[%X] : Diconnecting due to sending invalid packet. Local Port[%u], Remote IP[%s]", self, GetLocalPort(), GetRemoteIP())
        Disconnect(False)
        rc = NTL_ERR_NET_PACKET_INVALID

    return rc

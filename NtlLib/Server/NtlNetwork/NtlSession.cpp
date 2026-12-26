//***********************************************************************************
//
//	File		:	NtlSession.cpp
//
//	Begin		:	2005-12-13
//
//	Copyright	:	¨Ï NTL-Inc Co., Ltd
//
//	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
//
//	Desc		:	Network Session Class
//
//***********************************************************************************

#include "stdafx.h"
#include "NtlSession.h"

#include "NtlPacketSYS.h"
#include "NtlLog.h"
#include "NtlError.h"

#include "NtlAcceptor.h"
#include "NtlNetwork.h"
#include "../../../DboShared/NtlShared2/NtlSharedType.h" // eSESSION_TYPE


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
CNtlSession::CNtlSession(SESSIONTYPE sessionType)
:
m_sessionType( sessionType )
{
	Init();
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
CNtlSession::~CNtlSession()
{
	Destroy();
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CNtlSession::Init()
{
	m_hSession = INVALID_HSESSION;

	m_hAcceptingSession = INVALID_HSESSION;

	m_dwReferenceCount = 1;

	m_nDecryptionFailureCount = 0;

	m_bServerLinkKeyPending = false;

	m_bSecureChannelBroken = false;

	m_uniqueHandle = INVALID_HSESSION;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CNtlSession::Destroy()
{
	m_uniqueHandle = INVALID_HSESSION;

	if( IsConnected() )
	{
		/*NTL_LOG( LOG_TRAFFIC, "%u,%s,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%d,%d",
									GetSessionType(), GetRemoteIP(), GetRemotePort(),
									GetTickCount() - GetConnectTime(),
									GetBytesTotalSize(),
									GetBytesRecvSize(),
									GetBytesRecvSizeMax(),
									GetBytesSendSize(),
									GetBytesSendSizeMax(),
									GetPacktTotalCount(),
									GetPacketRecvCount(),
									GetPacketSendCount(),
									GetRecvQueueMaxUseSize(),
									GetSendQueueMaxUseSize(),
									GetRecvBuffer()->GetQueueLoopCount(),
									GetSendBuffer()->GetQueueLoopCount() );*/
	}
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CNtlSession::Acquire()
{
	InterlockedIncrement( (LONG*)&m_dwReferenceCount );
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CNtlSession::Release()
{
	if( 0 == InterlockedDecrement( (LONG*)&m_dwReferenceCount ) )
	{
		delete this;
	}
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
bool CNtlSession::IsInternalConnection(char* pIp)
{
#if defined(NTL_INTERNAL_ADDRESS_PREFIX)
	#undef NTL_INTERNAL_ADDRESS_PREFIX
#endif

#define NTL_INTERNAL_ADDRESS_PREFIX		"10.0.0."
	if (NULL == pIp)
	{
		return false;
	}

	if (0 == strncmp(pIp, NTL_INTERNAL_ADDRESS_PREFIX, strlen(NTL_INTERNAL_ADDRESS_PREFIX)))
	{
		return true;
	}
	else
	{
		return false;
	}
#undef NTL_INTERNAL_ADDRESS_PREFIX
}

//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
int CNtlSession::OnConnect()
{
	m_uniqueHandle = rand() % INVALID_HSESSION - 1;

	return NTL_SUCCESS;
}

//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
int CNtlSession::OnAccept()
{
	m_uniqueHandle = rand() % INVALID_HSESSION - 1;

	return NTL_SUCCESS;
}

//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
int CNtlSession::OnDispatch(CNtlPacket * pPacket)
{
	PACKETDATA * pPacketData = (PACKETDATA *) pPacket->GetPacketData();
	//printf("CNtlSession::OnDispatch | pPacketData->wOpCode: %u \n", pPacketData->wOpCode);
	switch( pPacketData->wOpCode )
	{
		case SYS_ALIVE:
		{
			ResetAliveTime();
		}
		break;

	default:
		ERR_LOG( LOG_NETWORK, "SessionType[%u] Send Wrong Packet[%u]", m_sessionType, pPacketData->wOpCode );
		return NTL_ERR_NET_PACKET_OPCODE_WRONG;
	}

	return NTL_SUCCESS;
}

namespace
{
	struct sSERVER_LINK_KEY
	{
		char	achKey[NTL_MAX_SIZE_SERVER_LINK_KEY];
	};

	sSERVER_LINK_KEY ReadServerLinkKey()
	{
		sSERVER_LINK_KEY key;
		memset(&key, 0, sizeof(key));

		const char* pszKey = getenv("DBO_SERVER_LINK_KEY");
		if (pszKey && pszKey[0])
		{
			size_t nLength = strlen(pszKey);
			if (nLength > NTL_MAX_SIZE_SERVER_LINK_KEY)
			{
				ERR_LOG(LOG_NETWORK, "DBO_SERVER_LINK_KEY is longer than %d characters: only the first %d are used", NTL_MAX_SIZE_SERVER_LINK_KEY, NTL_MAX_SIZE_SERVER_LINK_KEY);
				nLength = NTL_MAX_SIZE_SERVER_LINK_KEY;
			}

			memcpy(key.achKey, pszKey, nLength);
		}

		return key;
	}

	// the key of this deployment, zero padded ("" = server links are not checked); read once, thread safe
	const char* ServerLinkKey()
	{
		static const sSERVER_LINK_KEY s_key = ReadServerLinkKey();
		return s_key.achKey;
	}
}

bool CNtlSession::IsServerLinkKeySet()
{
	return ServerLinkKey()[0] != 0;
}

void CNtlSession::SendServerLinkKey()
{
	if (!IsServerLinkKeySet())
		return;

	CNtlPacket packet(sizeof(sSYS_LINK_KEY));
	sSYS_LINK_KEY* pKey = (sSYS_LINK_KEY*)packet.GetPacketData();
	pKey->wOpCode = SYS_LINK_KEY;
	memcpy(pKey->achKey, ServerLinkKey(), NTL_MAX_SIZE_SERVER_LINK_KEY);
	packet.SetPacketLen(sizeof(sSYS_LINK_KEY));

	// SendPacket: the live send queue, which also stamps the packet sequence (0 for the first packet of the link)
	int rc = SendPacket(&packet);
	if (NTL_SUCCESS != rc)
		ERR_LOG(LOG_NETWORK, "Session[%X] : could not send the server link key, error %d", this, rc);
}

bool CNtlSession::CheckServerLinkKey(CNtlPacket& rPacket)
{
	if (rPacket.GetPacketDataSize() < sizeof(sSYS_LINK_KEY))
		return false;

	const sSYS_LINK_KEY* pKey = (const sSYS_LINK_KEY*)rPacket.GetPacketData();
	if (pKey->wOpCode != SYS_LINK_KEY)
		return false;

	// compares every byte, so the time taken does not tell how much of a guess was right
	const char* pExpected = ServerLinkKey();
	unsigned char byDiff = 0;
	for (int i = 0; i < NTL_MAX_SIZE_SERVER_LINK_KEY; i++)
		byDiff |= (unsigned char)(pKey->achKey[i] ^ pExpected[i]);

	return byDiff == 0;
}

bool CNtlSession::UsesSecureChannel() const
{
	return m_sessionType == SESSION_CLIENT;
}

int CNtlSession::ProcessPacket()
{
	int rc = NTL_SUCCESS;

	CNtlPacket packet;
	if (PopPacket(&packet))
	{
		// takes the packet out of the buffer on every way out of here
		struct sPOP_GUARD
		{
			CNtlNetBuffer*	pBuffer;
			int				nSize;
			~sPOP_GUARD() { pBuffer->IncreasePopPos(nSize); }
		};
		const sPOP_GUARD popGuard = { GetRecvBuffer(), GetHeaderSize() + GetPacketLen((BYTE*)(packet.GetPacketHeader())) };

		if (UsesSecureChannel())
		{
			// one packet that does not open ends the connection, the ones already waiting behind it are dropped
			if (m_bSecureChannelBroken)
				return NTL_ERR_NET_PACKET_INVALID;

			switch (OpenSecurePacket(packet))
			{
				case eSECURE_PACKET::OPENED:
					break;

				case eSECURE_PACKET::KEY:
					IncreasePacketRecv();
					return NTL_SUCCESS;

				case eSECURE_PACKET::REJECTED:
					m_bSecureChannelBroken = true;
					ERR_LOG(LOG_NETWORK, "Session[%X] : packet is not from our client or was changed on the way, disconnecting. Local Port[%u], Remote IP[%s]", this, GetLocalPort(), GetRemoteIP());
					Disconnect(false);
					return NTL_ERR_NET_PACKET_INVALID;
			}
		}

		if(m_pPacketEncoder && m_pPacketEncoder->RxDecrypt(packet, GetPacketRecvCount() & PACKET_MAX_SEQUENCE) != NTL_SUCCESS)
		{
			if (ALLOWED_DECRYPTION_FAILURE_COUNT < ++m_nDecryptionFailureCount)
			{
				m_pNetworkRef->RegisterBlockedIp(GetRemoteAddr().GetAddr()); 
				SetStatus(STATUS_CLOSE);

				if (CheckDisconnect(false))
				{
					ERR_LOG(LOG_NETWORK,"Session[%X] : Diconnecting due to too many decryption failure. Local Port[%u], Remote IP[%s]", this, GetLocalPort(), GetRemoteIP());
				}

				m_nDecryptionFailureCount = 0;
			}
		}
		else
		{
			if (packet.GetPacketHeader()->packetSequence != WORD(GetPacketRecvCount() & PACKET_MAX_SEQUENCE))
			{
				ERR_LOG(LOG_NETWORK, "Session[%X] Sequence Error PacketSEQ[%u] CurrentSEQ[%u]", this, packet.GetPacketHeader()->packetSequence, (GetPacketRecvCount() & PACKET_MAX_SEQUENCE));
				return NTL_ERR_NET_PACKET_SEQUENCE_FAIL;
			}

			IncreasePacketRecv();

			if (m_bServerLinkKeyPending)
			{
				// nothing reaches OnDispatch before the peer proved it holds the server link key
				if (!CheckServerLinkKey(packet))
				{
					ERR_LOG(LOG_NETWORK, "Session[%X] : server link without the right key, disconnecting. Local Port[%u], Remote IP[%s]", this, GetLocalPort(), GetRemoteIP());
					Disconnect(false);
					return NTL_ERR_NET_PACKET_INVALID;
				}

				m_bServerLinkKeyPending = false;
				return NTL_SUCCESS;
			}

			if (PadsReceivedPackets())
			{
				// handlers read the whole struct of the opcode, a shorter packet would read past its end
				CNtlPacket paddedPacket;
				paddedPacket.InitPaddedCopy(packet, static_cast<WORD>(GetHeaderSize() + GetMaxRecvPacketSize()));

				rc = OnDispatch(&paddedPacket); //dispatch
			}
			else
			{
				rc = OnDispatch(&packet); //dispatch
			}
		}
	}
	else
	{
		ERR_LOG(LOG_NETWORK, "Session[%X] : Diconnecting due to sending invalid packet. Local Port[%u], Remote IP[%s]", this, GetLocalPort(), GetRemoteIP());
		Disconnect(false);
		rc = NTL_ERR_NET_PACKET_INVALID;
	}

	return rc;
}

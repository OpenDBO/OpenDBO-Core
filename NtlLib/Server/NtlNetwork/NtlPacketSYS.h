//***********************************************************************************
//
//	File		:	NtlPacketSYS.h
//
//	Begin		:	2007-01-17
//
//	Copyright	:	®œ NTL-Inc Co., Ltd
//
//	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
//
//	Desc		:	
//
//***********************************************************************************

#pragma once

//------------------------------------------------------------------
// Ω√Ω∫≈€ opcode
//------------------------------------------------------------------
enum eOPCODE_SYS
{
	SYS_OPCODE_BEG = 0,
	SYS_ALIVE,
	SYS_PING,
	SYS_AUTH_REQ,
	SYS_AUTH_RES,
	SYS_AUTH_APPLY = 0x10,
	SYS_LINK_KEY,			// first packet of a server-to-server connection when DBO_SERVER_LINK_KEY is set
	SYS_SECURE_KEY,			// first packet, both ways, between the game client and a server: see NtlSecureChannel.h

	SYS_OPCODE_END_DUMMY,
	SYS_OPCODE_END = SYS_OPCODE_END_DUMMY - 1
};
//------------------------------------------------------------------

const int	NTL_MAX_SIZE_SERVER_LINK_KEY = 64;
const int	NTL_SIZE_SECURE_KEY = 32;

#pragma pack(1)
struct sSYS_LINK_KEY
{
	WORD	wOpCode;
	char	achKey[NTL_MAX_SIZE_SERVER_LINK_KEY];	// zero padded
};

struct sSYS_SECURE_KEY
{
	WORD	wOpCode;
	BYTE	abyPublicKey[NTL_SIZE_SECURE_KEY];
};
#pragma pack()

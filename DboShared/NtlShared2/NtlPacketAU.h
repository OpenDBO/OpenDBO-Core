#pragma once

#include "NtlPacketCommon.h"
#include "NtlCSArchitecture.h"



//------------------------------------------------------------------
// Packet Enumeration
//------------------------------------------------------------------
enum eOPCODE_AU
{
	AU_OPCODE_BEGIN = 1000,

	AU_LOGIN_RES,
	AU_LOGIN_DISCONNECT_RES,

	// login proof, only sent when the server has SecureLogin on (docs/LOGIN-SECURITY.md)
	AU_LOGIN_PROOF_NFY,
	AU_LOGIN_CHALLENGE_RES,

	AU_OPCODE_DUMMY,
	AU_OPCODE_END = AU_OPCODE_DUMMY - 1
};


//------------------------------------------------------------------
//
//------------------------------------------------------------------
const char * NtlGetPacketName_AU(WORD wOpCode);
//------------------------------------------------------------------



#pragma pack(1)
//------------------------------------------------------------------
BEGIN_PROTOCOL(AU_LOGIN_RES)
WORD				wResultCode;
WCHAR				awchUserId[NTL_MAX_SIZE_USERID + 1];
BYTE				abyAuthKey[NTL_MAX_SIZE_AUTH_KEY];
ACCOUNTID			accountId;
SERVERFARMID		lastServerFarmId;
DWORD				dwAllowedFunctionForDeveloper;
bool				bIsGM;
BYTE				byServerInfoCount;
sSERVER_INFO		aServerInfo[DBO_MAX_CHARACTER_SERVER_COUNT];
END_PROTOCOL()
//------------------------------------------------------------------
BEGIN_PROTOCOL(AU_LOGIN_DISCONNECT_RES)
END_PROTOCOL()
//------------------------------------------------------------------
BEGIN_PROTOCOL(AU_LOGIN_PROOF_NFY)	// sent on connect: this server takes UA_LOGIN_CHALLENGE_REQ
END_PROTOCOL()
//------------------------------------------------------------------
BEGIN_PROTOCOL(AU_LOGIN_CHALLENGE_RES)
DWORD				dwIterations;
BYTE				abySalt[NTL_SIZE_LOGIN_SALT];
BYTE				abyNonce[NTL_SIZE_LOGIN_NONCE];
END_PROTOCOL()
//------------------------------------------------------------------
#pragma pack()
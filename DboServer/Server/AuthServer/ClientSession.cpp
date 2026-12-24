#include "stdafx.h"
#include "ClientSession.h"
#include "AuthServer.h"

#include "NtlPacketUA.h"
#include "NtlPacketAU.h"
#include "NtlResultCode.h"


CClientSession::~CClientSession()
{
}


int CClientSession::OnAccept()
{
	this->AccountID = NULL;
	m_byLoginTrys = 0;
	m_byChallenges = 0;
	m_challenge.bOpen = false;

	//start handshake (with client)
	//unsigned char buf[] = { 0x03, 0x00, 0xac, 0x86, 0xf5, 0x74 };
	//CNtlPacket packet(buf, 0x06);
	//g_pApp->Send(GetHandle(), &packet);

	int rc = CNtlSession::OnAccept();

	CAuthServer * app = (CAuthServer*)NtlSfxGetApp();
	if (NTL_SUCCESS == rc && app->GetSecureLogin() != SECURE_LOGIN_OFF)
	{
		// clients that don't know this packet ignore it and log in as before
		CNtlPacket packet(sizeof(sAU_LOGIN_PROOF_NFY));
		sAU_LOGIN_PROOF_NFY * res = (sAU_LOGIN_PROOF_NFY *)packet.GetPacketData();
		res->wOpCode = AU_LOGIN_PROOF_NFY;
		packet.SetPacketLen(sizeof(sAU_LOGIN_PROOF_NFY));
		SendPacket(&packet);
	}

	return rc;
}

void CClientSession::OnClose()
{
	CAuthServer * app = (CAuthServer*) NtlSfxGetApp();

	if(this->AccountID != NULL)
		app->DelPlayer(this->AccountID);
}

int CClientSession::OnDispatch(CNtlPacket * pPacket)
{
	CAuthServer * app = (CAuthServer*)NtlSfxGetApp();

	sNTLPACKETHEADER * pHeader = (sNTLPACKETHEADER *)pPacket->GetPacketData();

	//printf("receive packet %u \n", pHeader->wOpCode);

	switch( pHeader->wOpCode )
	{
		case UA_LOGIN_REQ:				SendCharLogInReq(pPacket, app);	break;
		case UA_LOGIN_DISCONNECT_REQ:	SendLoginDcReq(pPacket, app);	break;

		case UA_LOGIN_CHALLENGE_REQ:
		case UA_LOGIN_PROOF_REQ:
		{
			if (app->GetSecureLogin() == SECURE_LOGIN_OFF)
				return CNtlSession::OnDispatch(pPacket);

			if (pHeader->wOpCode == UA_LOGIN_CHALLENGE_REQ)
				RecvLoginChallengeReq(pPacket, app);
			else
				RecvLoginProofReq(pPacket, app);
		}
		break;

		default:	return CNtlSession::OnDispatch(pPacket);			break;
	}

	return NTL_SUCCESS;
}
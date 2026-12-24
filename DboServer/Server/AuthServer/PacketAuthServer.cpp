#include "stdafx.h"

#include "PacketAuthServer.h"
#include "AuthServer.h"
#include "NtlService.h"
#include "NtlAdmin.h"
#include "NtlLoginProof.h"


static_assert(NTL_SIZE_LOGIN_SALT == NtlLoginProof::SALT_SIZE && NTL_SIZE_LOGIN_NONCE == NtlLoginProof::NONCE_SIZE
	&& NTL_SIZE_LOGIN_PROOF == NtlLoginProof::KEY_SIZE, "the packets carry the sizes of NtlLoginProof.h");

static const char s_szAccountQuery[] = "SELECT id,password_hash,acc_status,is_gm,last_server_farm_id,founder,del_char_pw FROM accounts WHERE username = \"%s\" LIMIT 1";

// SecureLogin: replaces the plain hash in a password column with a record that can check a login but not make one.
// rRecord gets the record of the column, new or not; false when there is none to use
static bool UpgradePassword(ACCOUNTID accountId, const char* pszColumn, const char* pszStored, NtlLoginProof::sRECORD& rRecord)
{
	if (NtlLoginProof::IsRecord(pszStored))
		return NtlLoginProof::ParseRecord(pszStored, rRecord);

	if (!NtlLoginProof::MakeRecord(pszStored, rRecord))
		return false;

	// the old value in the WHERE: a password changed meanwhile (website) must not be overwritten
	GetAccDB.Execute("UPDATE accounts SET %s = '%s' WHERE id = %u AND %s = '%s' LIMIT 1",
		pszColumn, NtlLoginProof::FormatRecord(rRecord).c_str(), accountId, pszColumn, GetAccDB.EscapeString(pszStored).c_str());
	return true;
}

//--------------------------------------------------------------------------------------//
//		What has to be right before the password is looked at
//--------------------------------------------------------------------------------------//
WORD CClientSession::CheckLogin(const char* username, WORD wLVersion, WORD wRVersion, CAuthServer * app, sDBO_SERVER_INFO*& rpCharServer)
{
	if (wLVersion != CLIENT_LVER || (int)wRVersion != CLIENT_RVER)
		return AUTH_VERSION_FAIL;

	rpCharServer = g_pServerInfoManager->GetIdlestServerInfo(NTL_SERVER_TYPE_CHARACTER, 0, 0);
	if (rpCharServer == NULL || !rpCharServer->bIsOn)
		return AUTH_NO_AVAILABLE_CHARACTER_SERVER;

	if (strlen(username) >= NTL_MAX_SIZE_USERID || strlen(username) < 3)
		return AUTH_TOO_LONG_ACCOUNT;

	if (app->IsAccountTempBlocked(username))
		return AUTH_USER_TEMPORARY_BLOCK;

	return AUTH_SUCCESS;
}

//--------------------------------------------------------------------------------------//
//		The password was right: check the account and ask the master server to let it in
//--------------------------------------------------------------------------------------//
WORD CClientSession::EnterAccount(Field* fields, const WCHAR* awchUserId, const char* username, sDBO_SERVER_INFO* pCharServer, CAuthServer * app)
{
	WORD resultcode = AUTH_SUCCESS;
	bool isGm = (fields[3].GetBYTE() > ADMIN_LEVEL_EARLY_ACCESS);
	std::string accstatus = fields[2].GetString();

	if (app->GetDisableConnection() == TRUE) //check if we disable connection
	{
		if (app->GetFounderConnection() == TRUE) //check if we allow founders to connect
		{
			if (fields[5].GetINT() == 0 && isGm == false) //if not founder and not gm then dont allow to connect
				resultcode = AUTH_SERVER_LOCKED;
		}
		else
		{
			if (isGm == false)
				resultcode = AUTH_SERVER_LOCKED;
		}
	}

	if (/*accstatus == "pending" ||*/ accstatus == "block") // pending = need email activate | block = account banned
		resultcode = AUTH_USER_BLOCK;
	else if (pCharServer->dwLoad >= pCharServer->dwMaxLoad && !isGm)
		resultcode = CHARACTER_USER_SHOULD_WAIT_FOR_CONNECT;

	if (resultcode != AUTH_SUCCESS)
		return resultcode;

	this->AccountID = fields[0].GetUInt32();

	//check if acc already online
	if (app->AddPlayer(this->AccountID, this) == false)
	{
		app->DelPlayer(this->AccountID);
		return AUTH_USER_EXIST_IN_CHARACTER_SERVER;
	}

	app->ClearLoginFailures(username);

	ERR_LOG(LOG_USER, "%s Auth Success. <Online Check>Sending packet to master server \n", username);

	//send check req if player online to master server
	CNtlPacket packet(sizeof(sAM_ON_PLAYER_CHECK_REQ));
	sAM_ON_PLAYER_CHECK_REQ * res = (sAM_ON_PLAYER_CHECK_REQ *)packet.GetPacketData();
	res->wOpCode = AM_ON_PLAYER_CHECK_REQ;
	res->accountId = this->AccountID;
	wcscpy_s(res->awchUserId, NTL_MAX_SIZE_USERID + 1, awchUserId);
	res->bIsGM = isGm;
	res->dwAllowedFunctionForDeveloper = DBO_ALLOWED_FUNC_FOR_DEV_FLAG_HUMAN + DBO_ALLOWED_FUNC_FOR_DEV_FLAG_NAMEK + DBO_ALLOWED_FUNC_FOR_DEV_FLAG_MAJIN;
	res->lastServerFarmId = fields[4].GetBYTE();
	packet.SetPacketLen(sizeof(sAM_ON_PLAYER_CHECK_REQ));
	app->SendTo(app->m_pMasterServerSession, &packet);

	return AUTH_SUCCESS;
}

//--------------------------------------------------------------------------------------//
//		Tell the client why it can't log in, and count wrong passwords
//--------------------------------------------------------------------------------------//
void CClientSession::SendLoginFail(const char* username, WORD resultcode, CAuthServer * app)
{
	ERR_LOG(LOG_SYSTEM, "Session %u, IP %s, Login trys %u, User %s Connection failed. Resultcode %u \n", GetHandle(), GetRemoteIP(), m_byLoginTrys, username, resultcode);

	if (resultcode == AUTH_WRONG_PASSWORD || resultcode == AUTH_USER_NOT_FOUND)
	{
		++m_byLoginTrys;

		// counted across connections: reconnecting no longer resets the guesses
		app->RegisterLoginFailure(username, GetRemoteAddr().GetAddr());

		// one answer for both, so the result does not tell which usernames exist
		resultcode = AUTH_WRONG_PASSWORD;
	}

	CNtlPacket packet(sizeof(sAU_LOGIN_RES));
	sAU_LOGIN_RES * res = (sAU_LOGIN_RES *)packet.GetPacketData();
	res->wOpCode = AU_LOGIN_RES;
	res->wResultCode = resultcode;
	app->Send(GetHandle(), &packet);

	if (m_byLoginTrys >= 5)
	{
		ERR_LOG(LOG_SYSTEM, "Session %u, IP %s, User %s too many login fails. Disconnecting \n", GetHandle(), GetRemoteIP(), username);
		Disconnect(false);
	}
}

//--------------------------------------------------------------------------------------//
//		Get the account ID and log in to Char Server									//
//--------------------------------------------------------------------------------------//
void CClientSession::SendCharLogInReq(CNtlPacket * pPacket, CAuthServer * app)
{
	sUA_LOGIN_REQ * req = (sUA_LOGIN_REQ *)pPacket->GetPacketData();

	// both fields fill their array, a client may leave the end out
	req->awchUserId[NTL_MAX_SIZE_USERID] = 0;
	req->achPasswd[NTL_MAX_SIZE_USERPW_ENCRYPT] = 0;

	char* username = Ntl_WC2MB(req->awchUserId);

	sDBO_SERVER_INFO* pCharServer = NULL;
	WORD resultcode = CheckLogin(username, req->wLVersion, req->wRVersion, app, pCharServer);

	if (resultcode == AUTH_SUCCESS && app->GetSecureLogin() == SECURE_LOGIN_REQUIRE)
		resultcode = AUTH_VERSION_FAIL;	// a client without the login proof
	else if (resultcode == AUTH_SUCCESS && strlen(req->achPasswd) < NTL_MAX_SIZE_USERPW_ENCRYPT)
		resultcode = AUTH_TOO_LONG_PASSWORD;

	if (resultcode == AUTH_SUCCESS)
	{
		char mac[128];
		sprintf_s(mac, 128, "%02X:%02X:%02X:%02X:%02X:%02X",
			req->abyMacAddress[0], req->abyMacAddress[1], req->abyMacAddress[2], req->abyMacAddress[3], req->abyMacAddress[4], req->abyMacAddress[5]);

		ERR_LOG(LOG_USER, "User %s request connection! req->wLVersion %i, req->wRVersion %i, mac %s\n", username, (int)req->wLVersion, (int)req->wRVersion, mac);

		smart_ptr<QueryResult> result = GetAccDB.Query(s_szAccountQuery, GetAccDB.EscapeString(username).c_str());
		if (result)
		{
			Field* fields = result->Fetch();

			// reads both kinds of value, so accounts keep working when SecureLogin is turned off again
			if (!NtlLoginProof::CheckHash(fields[1].GetString(), req->achPasswd)) //check password
				resultcode = AUTH_WRONG_PASSWORD;
			else
			{
				if (app->GetSecureLogin() != SECURE_LOGIN_OFF)
				{
					NtlLoginProof::sRECORD record;
					UpgradePassword(fields[0].GetUInt32(), "password_hash", fields[1].GetString(), record);
					UpgradePassword(fields[0].GetUInt32(), "del_char_pw", fields[6].GetString(), record);
				}

				resultcode = EnterAccount(fields, req->awchUserId, username, pCharServer, app);
			}
		}
		else
		{
			resultcode = AUTH_USER_NOT_FOUND;

			// as slow as a wrong password, so the time does not tell which usernames exist
			NtlLoginProof::sRECORD unused;
			if (app->GetSecureLogin() != SECURE_LOGIN_OFF)
				NtlLoginProof::MakeRecord(req->achPasswd, unused);
		}
	}

	if (resultcode != AUTH_SUCCESS)
		SendLoginFail(username, resultcode, app);

	// free memory
	Ntl_CleanUpHeapString(username);
}

//--------------------------------------------------------------------------------------//
//		Login proof, first step: give the client the salt of the account and a nonce
//--------------------------------------------------------------------------------------//
void CClientSession::RecvLoginChallengeReq(CNtlPacket * pPacket, CAuthServer * app)
{
	sUA_LOGIN_CHALLENGE_REQ * req = (sUA_LOGIN_CHALLENGE_REQ *)pPacket->GetPacketData();

	// wrong passwords end the connection after 5, so more than this is no player
	if (++m_byChallenges > 20)
	{
		Disconnect(false);
		return;
	}

	req->awchUserId[NTL_MAX_SIZE_USERID] = 0;

	m_challenge.bOpen = false;
	memcpy(m_challenge.awchUserId, req->awchUserId, sizeof(m_challenge.awchUserId));
	m_challenge.wLVersion = req->wLVersion;
	m_challenge.wRVersion = req->wRVersion;

	char* username = Ntl_WC2MB(m_challenge.awchUserId);

	sDBO_SERVER_INFO* pCharServer = NULL;
	WORD resultcode = CheckLogin(username, req->wLVersion, req->wRVersion, app, pCharServer);

	if (resultcode == AUTH_SUCCESS)
	{
		bool bFound = false;

		smart_ptr<QueryResult> result = GetAccDB.Query(s_szAccountQuery, GetAccDB.EscapeString(username).c_str());
		if (result)
		{
			Field* fields = result->Fetch();

			NtlLoginProof::sRECORD deleteRecord;
			UpgradePassword(fields[0].GetUInt32(), "del_char_pw", fields[6].GetString(), deleteRecord);
			bFound = UpgradePassword(fields[0].GetUInt32(), "password_hash", fields[1].GetString(), m_challenge.record);
		}

		bool bRandom = NtlLoginProof::RandomBytes(m_challenge.abyNonce, sizeof(m_challenge.abyNonce));

		if (!bFound)
		{
			// no such account: answer like any other, no proof fits a random key
			app->GetUnknownUserSalt(username, m_challenge.record.salt);
			m_challenge.record.iterations = NtlLoginProof::ITERATIONS;
			bRandom = NtlLoginProof::RandomBytes(m_challenge.record.storedKey, sizeof(m_challenge.record.storedKey)) && bRandom;
		}

		if (!bRandom)
			resultcode = AUTH_FAIL;
	}

	if (resultcode != AUTH_SUCCESS)
		SendLoginFail(username, resultcode, app);
	else
	{
		m_challenge.bOpen = true;

		CNtlPacket packet(sizeof(sAU_LOGIN_CHALLENGE_RES));
		sAU_LOGIN_CHALLENGE_RES * res = (sAU_LOGIN_CHALLENGE_RES *)packet.GetPacketData();
		res->wOpCode = AU_LOGIN_CHALLENGE_RES;
		res->dwIterations = m_challenge.record.iterations;
		memcpy(res->abySalt, m_challenge.record.salt, sizeof(res->abySalt));
		memcpy(res->abyNonce, m_challenge.abyNonce, sizeof(res->abyNonce));
		packet.SetPacketLen(sizeof(sAU_LOGIN_CHALLENGE_RES));
		app->Send(GetHandle(), &packet);
	}

	Ntl_CleanUpHeapString(username);
}

//--------------------------------------------------------------------------------------//
//		Login proof, second step: check the proof for the nonce of the first step
//--------------------------------------------------------------------------------------//
void CClientSession::RecvLoginProofReq(CNtlPacket * pPacket, CAuthServer * app)
{
	sUA_LOGIN_PROOF_REQ * req = (sUA_LOGIN_PROOF_REQ *)pPacket->GetPacketData();

	if (!m_challenge.bOpen)
		return;
	m_challenge.bOpen = false;

	char* username = Ntl_WC2MB(m_challenge.awchUserId);

	sDBO_SERVER_INFO* pCharServer = NULL;
	WORD resultcode = CheckLogin(username, m_challenge.wLVersion, m_challenge.wRVersion, app, pCharServer);

	if (resultcode == AUTH_SUCCESS)
	{
		ERR_LOG(LOG_USER, "User %s request connection with a login proof! mac %02X:%02X:%02X:%02X:%02X:%02X\n", username,
			req->abyMacAddress[0], req->abyMacAddress[1], req->abyMacAddress[2], req->abyMacAddress[3], req->abyMacAddress[4], req->abyMacAddress[5]);

		const NtlLoginProof::sMESSAGE message = { m_challenge.awchUserId, sizeof(m_challenge.awchUserId), m_challenge.abyNonce, req->abyNonce };

		if (!NtlLoginProof::CheckProof(m_challenge.record, message, req->abyProof))
			resultcode = AUTH_WRONG_PASSWORD;
		else
		{
			// again, for the account status of now
			smart_ptr<QueryResult> result = GetAccDB.Query(s_szAccountQuery, GetAccDB.EscapeString(username).c_str());
			if (result)
				resultcode = EnterAccount(result->Fetch(), m_challenge.awchUserId, username, pCharServer, app);
			else
				resultcode = AUTH_USER_NOT_FOUND;
		}
	}

	if (resultcode != AUTH_SUCCESS)
		SendLoginFail(username, resultcode, app);

	Ntl_CleanUpHeapString(username);
}

//--------------------------------------------------------------------------------------//
//		Disconnect from Auth Server
//--------------------------------------------------------------------------------------//
void CClientSession::SendLoginDcReq(CNtlPacket * pPacket, CAuthServer * app) 
{
	UNREFERENCED_PARAMETER(pPacket);

	CNtlPacket packet(sizeof(sAU_LOGIN_DISCONNECT_RES));
	sAU_LOGIN_DISCONNECT_RES * res = (sAU_LOGIN_DISCONNECT_RES *)packet.GetPacketData();
	res->wOpCode = AU_LOGIN_DISCONNECT_RES;
	packet.SetPacketLen(sizeof(sAU_LOGIN_DISCONNECT_RES));
	app->Send(GetHandle(), &packet);
}

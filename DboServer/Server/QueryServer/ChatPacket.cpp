#include "stdafx.h"
#include "QueryServer.h"
#include "ChatServerSession.h"
#include "NtlPacketTQ.h"
#include "NtlPacketQT.h"
#include "NtlResultCode.h"
#include "PlayerCache.h"
#include "AuctionHouse.h"
#include "Dojo.h"
#include "Guild.h"
#include "Utils.h"
#include "CashshopManager.h"
#include "ItemManager.h"
#include "Repository/GuildRepository.h"
#include "Repository/DojoRepository.h"
#include "Repository/CharacterRepository.h"
#include "Repository/ItemRepository.h"
#include "Repository/AuctionHouseRepository.h"
#include "Repository/MailRepository.h"
#include "Repository/AuditLogRepository.h"
#include "Repository/CashShopRepository.h"
#include "Repository/AccountRepository.h"



void CChatServerSession::RecvGuildCreateReq(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_GUILD_CREATE_REQ * req = (sTQ_GUILD_CREATE_REQ*)pPacket->GetPacketData();

	CNtlPacket packet(sizeof(sQT_GUILD_CREATE_RES));
	sQT_GUILD_CREATE_RES * res = (sQT_GUILD_CREATE_RES *)packet.GetPacketData();
	res->wOpCode = QT_GUILD_CREATE_RES;
	res->wResultCode = GAME_SUCCESS;
	res->byServerChannelIndex = req->byServerChannelIndex;
	res->dwSpentZenny = req->dwRequiredZenny;
	res->creatorAccountId = req->creatorAccountId;
	res->partyId = req->partyId;
	res->byMemberCount = 0;
	res->aMemberData[0].charId = req->memberCharId[0];

	//create guild
	if (CPlayerCache* pCache = g_pPlayerCache->GetCharacter(req->memberCharId[0]))
	{
		if (pCache->GetZeni() >= req->dwRequiredZenny && pCache->GetGuildID() == 0)
		{
			sDBO_GUILD_DATA* pGuildData = g_pGuild->CreateGuild(req->memberCharId[0], req->wszGuildName, req->qwGuildFunctionFlag);
			memcpy(&res->guildData, pGuildData, sizeof(sDBO_GUILD_DATA));

			pCache->SetZeni(pCache->GetZeni() - req->dwRequiredZenny);
			g_pCharacterRepository->UpdateMoney(req->memberCharId[0], pCache->GetZeni());

			//add guild members
			for (BYTE i = 0; i < req->byMemberCount; i++)
			{
				if (CPlayerCache* pMember = g_pPlayerCache->GetCharacter(req->memberCharId[i]))
				{
					if (pMember->GetGuildID() == 0)
					{
						sDBO_GUILD_MEMBER_DATA* pData = new sDBO_GUILD_MEMBER_DATA;
						pData->accountId = pMember->GetAccountID();
						pData->byClass = pMember->GetClass();
						pData->byLevel = pMember->GetLevel();
						pData->byRace = pMember->GetRace();
						pData->charId = pMember->GetCharID();
						pData->dwReputation = pMember->GetReputation();
						NTL_SAFE_WCSCPY(pData->wszMemberName, pMember->GetCharName());

						g_pGuild->AddGuildMember(pGuildData->guildId, pData, pGuildData->wszName);
						memcpy(&res->aMemberData[res->byMemberCount++], pData, sizeof(sDBO_GUILD_MEMBER_DATA));

						//set member guild data
						pMember->SetGuild(pGuildData->guildId, pGuildData->wszName);
					}
				}
			}
		}
		else res->wResultCode = QUERY_FAIL;
	}
	else res->wResultCode = QUERY_FAIL;


	packet.SetPacketLen(sizeof(sQT_GUILD_CREATE_RES));
	app->Send(GetHandle(), &packet);
}

void CChatServerSession::RecvGuildDataReq(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_GUILD_DATA_REQ * req = (sTQ_GUILD_DATA_REQ*)pPacket->GetPacketData();

	UNREFERENCED_PARAMETER(app);
	UNREFERENCED_PARAMETER(req);

	g_pGuild->SendGuildData(GetHandle());
}

void CChatServerSession::RecvGuildDisbandReq(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_GUILD_DISBAND_REQ * req = (sTQ_GUILD_DISBAND_REQ*)pPacket->GetPacketData();

	CNtlPacket packet(sizeof(sQT_GUILD_DISBAND_RES));
	sQT_GUILD_DISBAND_RES * res = (sQT_GUILD_DISBAND_RES *)packet.GetPacketData();
	res->wOpCode = QT_GUILD_DISBAND_RES;
	res->wResultCode = CHAT_SUCCESS;
	res->bByUser = req->bByUser;
	res->guildId = req->guildId;
	res->timeToDisband = req->timeToDisband;


	if (sDBO_GUILD_DATA* pGuildData = g_pGuild->GetGuildData(req->guildId))
	{
		g_pGuild->RemoveGuild(req->guildId);
		delete pGuildData;

		if (g_pDojo->DeleteDojo(req->guildId))
			g_pDojoRepository->DeleteByGuildId(req->guildId);
	}
	else res->wResultCode = QUERY_FAIL;


	packet.SetPacketLen(sizeof(sQT_GUILD_DISBAND_RES));
	app->Send(GetHandle(), &packet);
}

void CChatServerSession::RecvGuildInviteReq(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_GUILD_INVITE_REQ * req = (sTQ_GUILD_INVITE_REQ*)pPacket->GetPacketData();

	CNtlPacket packet(sizeof(sQT_GUILD_INVITE_RES));
	sQT_GUILD_INVITE_RES * res = (sQT_GUILD_INVITE_RES *)packet.GetPacketData();
	res->wOpCode = QT_GUILD_INVITE_RES;
	res->wResultCode = GAME_SUCCESS;
	res->guildId = req->guildId;
	res->inviteeCharId = req->inviteeCharId;

	//create guild
	if (CPlayerCache* pCache = g_pPlayerCache->GetCharacter(req->inviteeCharId))
	{
		if (pCache->GetGuildID() == 0) //check if not inside a guild
		{
			if (sDBO_GUILD_DATA* pGuild = g_pGuild->GetGuildData(req->guildId))
			{
				sDBO_GUILD_MEMBER_DATA* pData = new sDBO_GUILD_MEMBER_DATA;
				pData->accountId = pCache->GetAccountID();
				pData->byClass = pCache->GetClass();
				pData->byLevel = pCache->GetLevel();
				pData->byRace = pCache->GetRace();
				pData->charId = pCache->GetCharID();
				pData->dwReputation = pCache->GetReputation();
				NTL_SAFE_WCSCPY(pData->wszMemberName, pCache->GetCharName());

				g_pGuild->AddGuildMember(pGuild->guildId, pData, pGuild->wszName);

				//set member guild data
				pCache->SetGuild(pGuild->guildId, pGuild->wszName);
			}
			else res->wResultCode = QUERY_FAIL;
		}
		else res->wResultCode = QUERY_FAIL;
	}
	else res->wResultCode = QUERY_FAIL;


	packet.SetPacketLen(sizeof(sQT_GUILD_INVITE_RES));
	app->Send(GetHandle(), &packet);
}

void CChatServerSession::RecvGuildLeaveReq(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_GUILD_LEAVE_REQ * req = (sTQ_GUILD_LEAVE_REQ*)pPacket->GetPacketData();

	CNtlPacket packet(sizeof(sQT_GUILD_LEAVE_RES));
	sQT_GUILD_LEAVE_RES * res = (sQT_GUILD_LEAVE_RES *)packet.GetPacketData();
	res->wOpCode = QT_GUILD_LEAVE_RES;
	res->wResultCode = CHAT_SUCCESS;
	res->leavingMemberCharId = req->leavingMemberCharId;


	if (CPlayerCache* pCache = g_pPlayerCache->GetCharacter(req->leavingMemberCharId))
	{
		if (pCache->GetGuildID() != 0) //check if inside guild
		{
			if (sDBO_GUILD_DATA* pGuildData = g_pGuild->GetGuildData(pCache->GetGuildID()))
			{
				if (g_pGuild->RemoveGuildMember(pCache->GetGuildID(), req->leavingMemberCharId)) //remove from guild
				{
					res->guildId = pGuildData->guildId;

					//if is second guild master then unset
					for (int i = 0; i < DBO_MAX_SECOND_MASTER_IN_GUILD; i++)
					{
						if (pGuildData->guildSecondMaster[i] == req->leavingMemberCharId)
						{
							pGuildData->guildSecondMaster[i] = INVALID_CHARACTERID;

							CNtlString rowName("second_master_char_id");
							if (i > 0)
								rowName.Format("second_master_%i_char_id", i + 1);

							g_pGuildRepository->UpdateSecondMaster(rowName.c_str(), INVALID_CHARACTERID, pCache->GetGuildID());

							break;
						}
					}

					pCache->SetGuild(0, NULL);
				}
				else res->wResultCode = QUERY_FAIL;
			}
			else res->wResultCode = QUERY_FAIL;
		}
		else res->wResultCode = QUERY_FAIL;
	}
	else res->wResultCode = QUERY_FAIL;


	packet.SetPacketLen(sizeof(sQT_GUILD_LEAVE_RES));
	app->Send(GetHandle(), &packet);
}

static void SendGuildKickOutRes(HSESSION hSession, const sTQ_GUILD_KICK_OUT_REQ* req, WORD wResultCode)
{
	CNtlPacket packet(sizeof(sQT_GUILD_KICK_OUT_RES));
	sQT_GUILD_KICK_OUT_RES * res = (sQT_GUILD_KICK_OUT_RES *)packet.GetPacketData();
	res->wOpCode = QT_GUILD_KICK_OUT_RES;
	res->wResultCode = wResultCode;
	res->kickedOutMemberCharId = req->kickedOutMemberCharId;
	res->guildId = req->guildId;
	packet.SetPacketLen(sizeof(sQT_GUILD_KICK_OUT_RES));
	g_pApp->Send(hSession, &packet);
}

static WORD KickGuildMember(GUILDID guildId, CHARACTERID charId)
{
	sDBO_GUILD_DATA* pGuildData = g_pGuild->GetGuildData(guildId);
	if (pGuildData == NULL || g_pGuild->RemoveGuildMember(guildId, charId) == false)
		return QUERY_FAIL;

	//if is second guild master then unset
	for (int i = 0; i < DBO_MAX_SECOND_MASTER_IN_GUILD; i++)
	{
		if (pGuildData->guildSecondMaster[i] == charId)
		{
			pGuildData->guildSecondMaster[i] = INVALID_CHARACTERID;

			CNtlString rowName("second_master_char_id");
			if (i > 0)
				rowName.Format("second_master_%i_char_id", i + 1);

			g_pGuildRepository->UpdateSecondMaster(rowName.c_str(), INVALID_CHARACTERID, guildId);

			break;
		}
	}

	if (CPlayerCache* pCache = g_pPlayerCache->GetCharacter(charId))
		pCache->SetGuild(0, NULL);

	return CHAT_SUCCESS;
}

void CChatServerSession::RecvGuildKickOutReq(CNtlPacket * pPacket, CQueryServer * app)
{
	UNREFERENCED_PARAMETER(app);

	sTQ_GUILD_KICK_OUT_REQ * req = (sTQ_GUILD_KICK_OUT_REQ*)pPacket->GetPacketData();

	if (CPlayerCache* pCache = g_pPlayerCache->GetCharacter(req->kickedOutMemberCharId))
	{
		const GUILDID guildId = pCache->GetGuildID();
		SendGuildKickOutRes(GetHandle(), req, guildId != 0 ? KickGuildMember(guildId, req->kickedOutMemberCharId) : (WORD)QUERY_FAIL);
		return;
	}

	g_pCharacterRepository->FindGuildIdAsync(req->kickedOutMemberCharId, [hSession = GetHandle(), sReq = *req](QueryResultVector& results)
	{
		WORD wResultCode = CHAT_SUCCESS;

		if (results[0].result == NULL)
			wResultCode = COMMUNITY_COMMON_NO_SUCH_A_TARGET;
		else if (results[0].result->Fetch()[0].GetUInt32() != sReq.guildId)
			wResultCode = COMMUNITY_COMMON_TARGET_IS_NOT_YOUR_GUILD_MEMBER;
		else
			wResultCode = KickGuildMember(sReq.guildId, sReq.kickedOutMemberCharId);

		SendGuildKickOutRes(hSession, &sReq, wResultCode);
	});
}


void CChatServerSession::RecvGuildAppointSecondMasterReq(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_GUILD_APPOINT_SECOND_MASTER_REQ * req = (sTQ_GUILD_APPOINT_SECOND_MASTER_REQ*)pPacket->GetPacketData();

	CNtlPacket packet(sizeof(sQT_GUILD_APPOINT_SECOND_MASTER_RES));
	sQT_GUILD_APPOINT_SECOND_MASTER_RES * res = (sQT_GUILD_APPOINT_SECOND_MASTER_RES *)packet.GetPacketData();
	res->wOpCode = QT_GUILD_APPOINT_SECOND_MASTER_RES;
	res->wResultCode = QUERY_FAIL;
	res->targetMemberCharId = req->targetMemberCharId;
	res->guildId = req->guildId;

	if (sDBO_GUILD_DATA* pGuildData = g_pGuild->GetGuildData(req->guildId))
	{
		for (int secondMasterSpot = 0; secondMasterSpot < DBO_MAX_SECOND_MASTER_IN_GUILD; secondMasterSpot++)
		{
			if (pGuildData->guildSecondMaster[secondMasterSpot] == INVALID_CHARACTERID)
			{
				pGuildData->guildSecondMaster[secondMasterSpot] = req->targetMemberCharId;

				CNtlString rowName("second_master_char_id");
				if (secondMasterSpot > 0)
					rowName.Format("second_master_%i_char_id", secondMasterSpot + 1);

				g_pGuildRepository->UpdateSecondMaster(rowName.c_str(), req->targetMemberCharId, req->guildId);

				res->wResultCode = CHAT_SUCCESS;
				break;
			}
		}
	}
	else res->wResultCode = QUERY_FAIL;

	packet.SetPacketLen(sizeof(sQT_GUILD_APPOINT_SECOND_MASTER_RES));
	app->Send(GetHandle(), &packet);
}


void CChatServerSession::RecvGuildDismissSecondMasterReq(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_GUILD_DISMISS_SECOND_MASTER_REQ * req = (sTQ_GUILD_DISMISS_SECOND_MASTER_REQ*)pPacket->GetPacketData();

	CNtlPacket packet(sizeof(sQT_GUILD_DISMISS_SECOND_MASTER_RES));
	sQT_GUILD_DISMISS_SECOND_MASTER_RES * res = (sQT_GUILD_DISMISS_SECOND_MASTER_RES *)packet.GetPacketData();
	res->wOpCode = QT_GUILD_DISMISS_SECOND_MASTER_RES;
	res->wResultCode = QUERY_FAIL;
	res->targetMemberCharId = req->targetMemberCharId;
	res->guildId = req->guildId;

	if (sDBO_GUILD_DATA* pGuildData = g_pGuild->GetGuildData(req->guildId))
	{
		for (int secondMasterSpot = 0; secondMasterSpot < DBO_MAX_SECOND_MASTER_IN_GUILD; secondMasterSpot++)
		{
			if (pGuildData->guildSecondMaster[secondMasterSpot] == req->targetMemberCharId)
			{
				pGuildData->guildSecondMaster[secondMasterSpot] = INVALID_CHARACTERID;

				CNtlString rowName("second_master_char_id");
				if (secondMasterSpot > 0)
					rowName.Format("second_master_%i_char_id", secondMasterSpot + 1);

				g_pGuildRepository->UpdateSecondMaster(rowName.c_str(), INVALID_CHARACTERID, req->guildId);

				res->wResultCode = CHAT_SUCCESS;
				break;
			}
		}
	}
	else res->wResultCode = QUERY_FAIL;

	packet.SetPacketLen(sizeof(sQT_GUILD_DISMISS_SECOND_MASTER_RES));
	app->Send(GetHandle(), &packet);
}


void CChatServerSession::RecvGuildChangeGuildMasterReq(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_GUILD_CHANGE_GUILD_MASTER_REQ * req = (sTQ_GUILD_CHANGE_GUILD_MASTER_REQ*)pPacket->GetPacketData();

	CNtlPacket packet(sizeof(sQT_GUILD_CHANGE_GUILD_MASTER_RES));
	sQT_GUILD_CHANGE_GUILD_MASTER_RES * res = (sQT_GUILD_CHANGE_GUILD_MASTER_RES *)packet.GetPacketData();
	res->wOpCode = QT_GUILD_CHANGE_GUILD_MASTER_RES;
	res->wResultCode = CHAT_SUCCESS;
	res->newMasterCharId = req->targetMemberCharId;
	res->guildId = req->guildId;

	if (sDBO_GUILD_DATA* pGuildData = g_pGuild->GetGuildData(req->guildId))
	{
		pGuildData->guildMaster = req->targetMemberCharId;
		g_pGuildRepository->UpdateGuildMaster(req->targetMemberCharId, req->guildId);
	}
	else res->wResultCode = QUERY_FAIL;

	packet.SetPacketLen(sizeof(sQT_GUILD_CHANGE_GUILD_MASTER_RES));
	app->Send(GetHandle(), &packet);
}


void CChatServerSession::RecvGuildFunctionAddReq(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_GUILD_FUNCTION_ADD_REQ * req = (sTQ_GUILD_FUNCTION_ADD_REQ*)pPacket->GetPacketData();

	CNtlPacket packet(sizeof(sQT_GUILD_FUNCTION_ADD_RES));
	sQT_GUILD_FUNCTION_ADD_RES * res = (sQT_GUILD_FUNCTION_ADD_RES *)packet.GetPacketData();
	res->wOpCode = QT_GUILD_FUNCTION_ADD_RES;
	res->wResultCode = GAME_SUCCESS;
	res->byServerChannelIndex = req->byServerChannelIndex;
	res->byFunction = req->byFunction;
	res->byServerIndex = req->byServerIndex;
	res->dwZenny = req->dwZenny;
	res->guildId = req->guildId;
	res->masterCharId = req->masterCharId;
	res->qwGuildFunctionFlag = req->qwGuildFunctionFlag;

	//create guild
	if (CPlayerCache* pCache = g_pPlayerCache->GetCharacter(req->masterCharId))
	{
		if (pCache->GetZeni() >= req->dwZenny && pCache->GetGuildID() != 0)
		{
			sDBO_GUILD_DATA* pGuildData = g_pGuild->GetGuildData(req->guildId);
			if (pGuildData)
			{
				pGuildData->dwGuildReputation = UnsignedSafeDecrease<DWORD>(pGuildData->dwGuildReputation, Dbo_GetGuildFunctionInfo(static_cast<eDBO_GUILD_FUNCTION>(req->byFunction))->dwRequiredPoint);
				pGuildData->qwGuildFunctionFlag = req->qwGuildFunctionFlag;

				g_pGuildRepository->UpdateReputationAndFunctionFlag(pGuildData->dwGuildReputation, pGuildData->qwGuildFunctionFlag, req->guildId);

				if (req->dwZenny > 0)
				{
					pCache->SetZeni(pCache->GetZeni() - req->dwZenny);
					g_pCharacterRepository->UpdateMoney(req->masterCharId, pCache->GetZeni());
				}
			}
			else res->wResultCode = QUERY_FAIL;
		}
		else res->wResultCode = QUERY_FAIL;
	}
	else res->wResultCode = QUERY_FAIL;


	packet.SetPacketLen(sizeof(sQT_GUILD_FUNCTION_ADD_RES));
	app->Send(GetHandle(), &packet);
}

void CChatServerSession::RecvGuildGiveZeniReq(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_GUILD_GIVE_ZENNY_REQ * req = (sTQ_GUILD_GIVE_ZENNY_REQ*)pPacket->GetPacketData();

	CNtlPacket packet(sizeof(sQT_GUILD_GIVE_ZENNY_RES));
	sQT_GUILD_GIVE_ZENNY_RES * res = (sQT_GUILD_GIVE_ZENNY_RES *)packet.GetPacketData();
	res->wOpCode = QT_GUILD_GIVE_ZENNY_RES;
	res->wResultCode = GAME_SUCCESS;
	res->byServerChannelIndex = req->byServerChannelIndex;
	res->charId = req->charId;
	res->guildId = req->guildId;
	res->byServerIndex = req->byServerIndex;
	res->dwAddReputaion = Dbo_GetGuildPoint(req->dwZenny);
	res->dwZenny = req->dwZenny;

	if (CPlayerCache* pCache = g_pPlayerCache->GetCharacter(req->charId))
	{
		if (pCache->GetZeni() >= req->dwZenny)
		{
			if (sDBO_GUILD_DATA* pGuild = g_pGuild->GetGuildData(req->guildId))
			{
				pCache->SetZeni(pCache->GetZeni() - req->dwZenny);
				g_pCharacterRepository->UpdateMoney(req->charId, pCache->GetZeni());

				pGuild->dwGuildReputation = UnsignedSafeIncrease<DWORD>(pGuild->dwGuildReputation, res->dwAddReputaion);
				pGuild->dwMaxGuildPointEver = UnsignedSafeIncrease<DWORD>(pGuild->dwMaxGuildPointEver, res->dwAddReputaion);

				g_pGuildRepository->UpdateReputationAndPointEver(pGuild->dwGuildReputation, pGuild->dwMaxGuildPointEver, req->guildId);
			}
			else res->wResultCode = QUERY_FAIL;
		}
		else res->wResultCode = QUERY_FAIL;
	}
	else res->wResultCode = QUERY_FAIL;

	packet.SetPacketLen(sizeof(sQT_GUILD_GIVE_ZENNY_RES));
	app->Send(GetHandle(), &packet);
}


void CChatServerSession::RecvGuildChangeNoticeReq(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_GUILD_CHANGE_NOTICE_REQ * req = (sTQ_GUILD_CHANGE_NOTICE_REQ*)pPacket->GetPacketData();

	CNtlPacket packet(sizeof(sQT_GUILD_CHANGE_NOTICE_RES));
	sQT_GUILD_CHANGE_NOTICE_RES * res = (sQT_GUILD_CHANGE_NOTICE_RES *)packet.GetPacketData();
	res->wOpCode = QT_GUILD_CHANGE_NOTICE_RES;
	res->wResultCode = CHAT_SUCCESS;
	res->charId = req->charId;
	res->guildId = req->guildId;
	res->wNoticeLengthInUnicode = req->wNoticeLengthInUnicode;
	NTL_SAFE_WCSCPY(res->awchCharName, req->awchCharName);
	NTL_SAFE_WCSCPY(res->awchNotice, req->awchNotice);

	if (sDBO_GUILD_DATA* pGuild = g_pGuild->GetGuildData(req->guildId))
	{
		NTL_SAFE_WCSCPY(pGuild->awchName, req->awchCharName);
		NTL_SAFE_WCSCPY(pGuild->awchNotice, req->awchNotice);

		char* message = Ntl_WC2MB(req->awchNotice);

		g_pGuildRepository->UpdateNotice(pGuild->awchName, message, req->guildId);

		Ntl_CleanUpHeapString(message);
	}
	else res->wResultCode = QUERY_FAIL;

	packet.SetPacketLen(sizeof(sQT_GUILD_CHANGE_NOTICE_RES));
	app->Send(GetHandle(), &packet);
}


void CChatServerSession::RecvGuildCreateMarkReq(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_GUILD_CREATE_MARK_REQ * req = (sTQ_GUILD_CREATE_MARK_REQ*)pPacket->GetPacketData();

	CNtlPacket packet(sizeof(sQT_GUILD_CREATE_MARK_RES));
	sQT_GUILD_CREATE_MARK_RES * res = (sQT_GUILD_CREATE_MARK_RES *)packet.GetPacketData();
	res->wOpCode = QT_GUILD_CREATE_MARK_RES;
	res->wResultCode = GAME_SUCCESS;
	res->byServerChannelIndex = req->byServerChannelIndex;
	res->charId = req->charId;
	res->guildId = req->guildId;
	memcpy(&res->sMark, &req->sMark, sizeof(sDBO_GUILD_MARK));

	if (sDBO_GUILD_DATA* pGuild = g_pGuild->GetGuildData(req->guildId))
	{
		memcpy(&pGuild->sMark, &req->sMark, sizeof(sDBO_GUILD_MARK));

		g_pGuildRepository->UpdateMark(req->sMark, req->guildId);
	}
	else res->wResultCode = QUERY_FAIL;

	packet.SetPacketLen(sizeof(sQT_GUILD_CREATE_MARK_RES));
	app->Send(GetHandle(), &packet);
}


void CChatServerSession::RecvGuildChangeMarkReq(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_GUILD_CHANGE_MARK_REQ * req = (sTQ_GUILD_CHANGE_MARK_REQ*)pPacket->GetPacketData();

	CNtlPacket packet(sizeof(sQT_GUILD_CHANGE_MARK_RES));
	sQT_GUILD_CHANGE_MARK_RES * res = (sQT_GUILD_CHANGE_MARK_RES *)packet.GetPacketData();
	res->wOpCode = QT_GUILD_CHANGE_MARK_RES;
	res->wResultCode = GAME_SUCCESS;
	res->byServerChannelIndex = req->byServerChannelIndex;
	res->charId = req->charId;
	res->guildId = req->guildId;
	memcpy(&res->sMark, &req->sMark, sizeof(sDBO_GUILD_MARK));
	res->dwZenny = req->dwZenny;

	if (CPlayerCache* pCache = g_pPlayerCache->GetCharacter(req->charId))
	{
		if (pCache->GetZeni() >= req->dwZenny)
		{
			if (sDBO_GUILD_DATA* pGuild = g_pGuild->GetGuildData(req->guildId))
			{
				pCache->SetZeni(pCache->GetZeni() - req->dwZenny);
				g_pCharacterRepository->UpdateMoney(req->charId, pCache->GetZeni());

				memcpy(&pGuild->sMark, &req->sMark, sizeof(sDBO_GUILD_MARK));

				g_pGuildRepository->UpdateMark(req->sMark, req->guildId);
			}
			else res->wResultCode = QUERY_FAIL;
		}
		else res->wResultCode = QUERY_FAIL;
	}
	else res->wResultCode = QUERY_FAIL;

	packet.SetPacketLen(sizeof(sQT_GUILD_CHANGE_MARK_RES));
	app->Send(GetHandle(), &packet);
}

void CChatServerSession::RecvGuildChangeNameRes(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_GUILD_CHANGE_NAME_REQ * req = (sTQ_GUILD_CHANGE_NAME_REQ*)pPacket->GetPacketData();

	CNtlPacket packet(sizeof(sQT_GUILD_CHANGE_NAME_RES));
	sQT_GUILD_CHANGE_NAME_RES * res = (sQT_GUILD_CHANGE_NAME_RES *)packet.GetPacketData();
	res->wOpCode = QT_GUILD_CHANGE_NAME_RES;
	res->wResultCode = GAME_SUCCESS;
	res->byServerChannelIndex = req->byServerChannelIndex;
	res->charId = req->charId;
	res->guildId = req->guildId;
	res->byPlace = req->byPlace;
	res->byPos = req->byPos;
	res->itemId = req->itemId;
	NTL_SAFE_WCSCPY(res->wszGuildName, req->wszGuildName);

	if (CPlayerCache* pCache = g_pPlayerCache->GetCharacter(req->charId))
	{
		if (sDBO_GUILD_DATA* pGuild = g_pGuild->GetGuildData(req->guildId))
		{
			if (pCache->RemoveItem(req->itemId))
			{
				g_pItemRepository->DeleteById(req->itemId);

				g_pGuildRepository->InsertNameChangeLog(req->guildId, pGuild->wszName, req->wszGuildName);

				NTL_SAFE_WCSCPY(pGuild->wszName, req->wszGuildName);

				g_pGuildRepository->UpdateGuildNameWait(req->wszGuildName, req->guildId);
				g_pCharacterRepository->UpdateGuildNameForMembers(req->guildId, req->wszGuildName);

				if (sDBO_DOJO_DATA* pDojoData = g_pDojo->GetDojoData(req->guildId))
				{
					g_pDojoRepository->UpdateGuildName(req->guildId, req->wszGuildName);
					NTL_SAFE_WCSCPY(pDojoData->wszName, req->wszGuildName);
				}
			}
			else res->wResultCode = QUERY_FAIL;
		}
		else res->wResultCode = QUERY_FAIL;
	}
	else res->wResultCode = QUERY_FAIL;

	packet.SetPacketLen(sizeof(sQT_GUILD_CHANGE_NAME_RES));
	app->Send(GetHandle(), &packet);
}


void CChatServerSession::RecvDojoDataReq(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_DOJO_DATA_REQ * req = (sTQ_DOJO_DATA_REQ*)pPacket->GetPacketData();

	UNREFERENCED_PARAMETER(app);
	UNREFERENCED_PARAMETER(req);

	g_pDojo->SendDojoData(GetHandle());
}

void CChatServerSession::RecvDojoCreateReq(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_DOJO_CREATE_REQ * req = (sTQ_DOJO_CREATE_REQ*)pPacket->GetPacketData();

	CNtlPacket packet(sizeof(sQT_DOJO_CREATE_RES));
	sQT_DOJO_CREATE_RES * res = (sQT_DOJO_CREATE_RES *)packet.GetPacketData();
	res->wOpCode = QT_DOJO_CREATE_RES;
	res->wResultCode = GAME_SUCCESS;
	res->byServerChannelId = req->byServerChannelId;
	res->charId = req->charId;
	res->dojoTblidx = req->dojoTblidx;
	res->guildId = req->guildId;
	res->byLevel = 1;

	if (sDBO_GUILD_DATA* pGuild = g_pGuild->GetGuildData(req->guildId))
	{
		g_pDojo->CreateDojo(req->guildId, req->dojoTblidx, pGuild->wszName);
		g_pDojoRepository->InsertDojo(req->guildId, req->dojoTblidx, pGuild->wszName);
	}
	else res->wResultCode = QUERY_FAIL;

	packet.SetPacketLen(sizeof(sQT_DOJO_CREATE_RES));
	app->Send(GetHandle(), &packet);
}

void CChatServerSession::RecvDojoUpdateReq(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_DOJO_UPDATE_REQ * req = (sTQ_DOJO_UPDATE_REQ*)pPacket->GetPacketData();

	CNtlPacket packet(sizeof(sQT_DOJO_UPDATE_RES));
	sQT_DOJO_UPDATE_RES * res = (sQT_DOJO_UPDATE_RES *)packet.GetPacketData();
	res->wOpCode = QT_DOJO_UPDATE_RES;
	res->wResultCode = CHAT_SUCCESS;
	res->byServerChannelId = req->byServerChannelId;
	memcpy(&res->sDojoData, &req->sDojoData, sizeof(sDBO_DOJO_DATA));

	if (sDBO_DOJO_DATA* pDojo = g_pDojo->GetDojoDataWithIdx(req->sDojoData.dojoTblidx))
	{
		res->guildId = pDojo->guildId;

		memcpy(pDojo, &req->sDojoData, sizeof(sDBO_DOJO_DATA));

		g_pDojoRepository->ResetDojo(pDojo->guildId, pDojo->wszName, INVALID_GUILDID, pDojo->dojoTblidx);

		g_pDojo->RemoveDojo(res->guildId);
		g_pDojo->InsertDojo(req->sDojoData.guildId, pDojo);
	}
	else
		res->wResultCode = QUERY_FAIL;

	packet.SetPacketLen(sizeof(sQT_DOJO_UPDATE_RES));
	app->Send(GetHandle(), &packet);
}

void CChatServerSession::RecvDojoDeleteReq(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_DOJO_DEL_REQ * req = (sTQ_DOJO_DEL_REQ*)pPacket->GetPacketData();

	CNtlPacket packet(sizeof(sQT_DOJO_DEL_RES));
	sQT_DOJO_DEL_RES * res = (sQT_DOJO_DEL_RES *)packet.GetPacketData();
	res->wOpCode = QT_DOJO_DEL_RES;
	res->wResultCode = GAME_SUCCESS;
	res->byServerChannelId = req->byServerChannelId;
	res->charId = req->charId;
	res->dojoTblidx = req->dojoTblidx;
	res->guildId = req->guildId;
	
	if (g_pDojo->DeleteDojo(req->guildId, req->dojoTblidx))
		g_pDojoRepository->DeleteByTblidx(req->dojoTblidx);
	else
		res->wResultCode = QUERY_FAIL;

	packet.SetPacketLen(sizeof(sQT_DOJO_DEL_RES));
	app->Send(GetHandle(), &packet);
}

void CChatServerSession::RecvDojoFunctionAddReq(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_DOJO_FUNCTION_ADD_REQ * req = (sTQ_DOJO_FUNCTION_ADD_REQ*)pPacket->GetPacketData();

	CNtlPacket packet(sizeof(sQT_DOJO_FUNCTION_ADD_RES));
	sQT_DOJO_FUNCTION_ADD_RES * res = (sQT_DOJO_FUNCTION_ADD_RES *)packet.GetPacketData();
	res->wOpCode = QT_DOJO_FUNCTION_ADD_RES;
	res->wResultCode = GAME_SUCCESS;
	res->byServerChannelIndex = req->byServerChannelIndex;
	res->byFunction = req->byFunction;
	res->byServerIndex = req->byServerIndex;
	res->dwZenny = req->dwZenny;
	res->guildId = req->guildId;
	res->masterCharId = req->masterCharId;
	res->qwGuildFunctionFlag = req->qwGuildFunctionFlag;

	//create guild
	if (CPlayerCache* pCache = g_pPlayerCache->GetCharacter(req->masterCharId))
	{
		if (pCache->GetZeni() >= req->dwZenny && pCache->GetGuildID() != 0)
		{
			sDBO_GUILD_DATA* pGuildData = g_pGuild->GetGuildData(req->guildId);
			if (pGuildData)
			{
				pGuildData->dwGuildReputation = UnsignedSafeDecrease<DWORD>(pGuildData->dwGuildReputation, Dbo_GetGuildFunctionInfo(static_cast<eDBO_GUILD_FUNCTION>(req->byFunction))->dwRequiredPoint);
				pGuildData->qwGuildFunctionFlag = req->qwGuildFunctionFlag;

				g_pGuildRepository->UpdateReputationAndFunctionFlag(pGuildData->dwGuildReputation, pGuildData->qwGuildFunctionFlag, req->guildId);

				BYTE byNewDojoLevel = Dbo_GetDojoLevel(req->byFunction);
				if (byNewDojoLevel > 0)
				{
					if (sDBO_DOJO_DATA* pDojoData = g_pDojo->GetDojoData(req->guildId))
					{
						pDojoData->byLevel = byNewDojoLevel;
						g_pDojoRepository->UpdateLevel(byNewDojoLevel, req->guildId);
					}
				}

				if (req->dwZenny > 0)
				{
					pCache->SetZeni(pCache->GetZeni() - req->dwZenny);
					g_pCharacterRepository->UpdateMoney(req->masterCharId, pCache->GetZeni());
				}
			}
			else res->wResultCode = QUERY_FAIL;
		}
		else res->wResultCode = QUERY_FAIL;
	}
	else res->wResultCode = QUERY_FAIL;


	packet.SetPacketLen(sizeof(sQT_DOJO_FUNCTION_ADD_RES));
	app->Send(GetHandle(), &packet);
}


void CChatServerSession::RecvDojoBudokaiSeedAddReq(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_DOJO_BUDOKAI_SEED_ADD_REQ * req = (sTQ_DOJO_BUDOKAI_SEED_ADD_REQ*)pPacket->GetPacketData();

	CNtlPacket packet(sizeof(sQT_DOJO_BUDOKAI_SEED_ADD_RES));
	sQT_DOJO_BUDOKAI_SEED_ADD_RES * res = (sQT_DOJO_BUDOKAI_SEED_ADD_RES *)packet.GetPacketData();
	res->wOpCode = QT_DOJO_BUDOKAI_SEED_ADD_RES;
	res->wResultCode = CHAT_SUCCESS;
	res->charId = req->charId;
	NTL_SAFE_WCSCPY(res->wszCharName, req->wszCharName);
	res->dojoTblidx = req->dojoTblidx;

	sDBO_DOJO_DATA* pDojo = g_pDojo->GetDojoDataWithIdx(req->dojoTblidx);
	if (pDojo)
	{
		NTL_SAFE_WCSCPY(pDojo->wszSeedCharName, req->wszCharName);
		g_pDojoRepository->UpdateSeedCharName(pDojo->wszSeedCharName, req->dojoTblidx);
	}
	else res->wResultCode = COMMUNITY_DOJO_FIND_FAIL;

	packet.SetPacketLen(sizeof(sQT_DOJO_BUDOKAI_SEED_ADD_RES));
	app->Send(GetHandle(), &packet);
}

void CChatServerSession::RecvDojoBudokaiSeedDelReq(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_DOJO_BUDOKAI_SEED_DEL_REQ * req = (sTQ_DOJO_BUDOKAI_SEED_DEL_REQ*)pPacket->GetPacketData();

	CNtlPacket packet(sizeof(sQT_DOJO_BUDOKAI_SEED_DEL_RES));
	sQT_DOJO_BUDOKAI_SEED_DEL_RES * res = (sQT_DOJO_BUDOKAI_SEED_DEL_RES *)packet.GetPacketData();
	res->wOpCode = QT_DOJO_BUDOKAI_SEED_DEL_RES;
	res->wResultCode = CHAT_SUCCESS;
	res->charId = req->charId;
	NTL_SAFE_WCSCPY(res->wszCharName, req->wszCharName);

	sDBO_DOJO_DATA* pDojo = g_pDojo->GetDojoDataWithIdx(req->dojoTblidx);
	if (pDojo)
	{
		memset(pDojo->wszSeedCharName, 0, sizeof(pDojo->wszSeedCharName));
		g_pDojoRepository->ClearSeedCharName(req->dojoTblidx);
	}
	else res->wResultCode = COMMUNITY_DOJO_FIND_FAIL;

	packet.SetPacketLen(sizeof(sQT_DOJO_BUDOKAI_SEED_DEL_RES));
	app->Send(GetHandle(), &packet);
}

void CChatServerSession::RecvDojoScrambleRewardReq(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_DOJO_SCRAMBLE_REWARD_REQ * req = (sTQ_DOJO_SCRAMBLE_REWARD_REQ*)pPacket->GetPacketData();

	CNtlPacket packet(sizeof(sQT_DOJO_SCRAMBLE_REWARD_RES));
	sQT_DOJO_SCRAMBLE_REWARD_RES * res = (sQT_DOJO_SCRAMBLE_REWARD_RES *)packet.GetPacketData();
	res->wOpCode = QT_DOJO_SCRAMBLE_REWARD_RES;
	res->wResultCode = CHAT_SUCCESS;
	res->dojoTblidx = req->dojoTblidx;
	res->guildId = req->guildId;
	res->dwAddGuildReputation = req->dwAddGuildReputation;
	res->qwGuildFunctionFlag = req->qwGuildFunctionFlag;
	res->itemTblidx = req->sItem.itemNo;
	res->byCount = req->sItem.byStackcount;
	res->byLevel = 0;

	if (sDBO_GUILD_DATA* pGuildData = g_pGuild->GetGuildData(req->guildId))
	{
		pGuildData->dwGuildReputation = UnsignedSafeIncrease<DWORD>(pGuildData->dwGuildReputation, req->dwAddGuildReputation);
		pGuildData->dwMaxGuildPointEver = UnsignedSafeIncrease<DWORD>(pGuildData->dwMaxGuildPointEver, req->dwAddGuildReputation);

		g_pGuildRepository->UpdateReputationAndPointEver(pGuildData->dwGuildReputation, pGuildData->dwMaxGuildPointEver, req->guildId);

		//create item and put into guild bank
		//TODO
	}
	else res->wResultCode = QUERY_FAIL;


	packet.SetPacketLen(sizeof(sQT_DOJO_SCRAMBLE_REWARD_RES));
	app->Send(GetHandle(), &packet);
}

void CChatServerSession::RecvDojoChangeNoticeReq(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_DOJO_CHANGE_NOTICE_REQ * req = (sTQ_DOJO_CHANGE_NOTICE_REQ*)pPacket->GetPacketData();

	CNtlPacket packet(sizeof(sQT_DOJO_CHANGE_NOTICE_RES));
	sQT_DOJO_CHANGE_NOTICE_RES * res = (sQT_DOJO_CHANGE_NOTICE_RES *)packet.GetPacketData();
	res->wOpCode = QT_DOJO_CHANGE_NOTICE_RES;
	res->wResultCode = CHAT_SUCCESS;
	res->wNoticeLengthInUnicode = req->wNoticeLengthInUnicode;
	res->dojoTblidx = req->dojoTblidx;
	NTL_SAFE_WCSCPY(res->awchCharName, req->awchCharName);
	NTL_SAFE_WCSCPY(res->awchNotice, req->awchNotice);
	res->guildId = req->guildId;
	res->charId = req->charId;

	
	if (CPlayerCache* pCache = g_pPlayerCache->GetCharacter(req->charId))
	{
		sDBO_DOJO_DATA* pDojoData = g_pDojo->GetDojoData(req->guildId);
		if (pDojoData)
		{
			char* message = Ntl_WC2MB(req->awchNotice);

			g_pDojoRepository->UpdateNotice(req->awchCharName, message, req->guildId);

			NTL_SAFE_WCSCPY(pDojoData->wchLeaderName, req->awchCharName);
			NTL_SAFE_WCSCPY(pDojoData->wchNotice, req->awchNotice);

			Ntl_CleanUpHeapString(message);
		}
		else res->wResultCode = QUERY_FAIL;
	}
	else res->wResultCode = QUERY_FAIL;


	packet.SetPacketLen(sizeof(sQT_DOJO_CHANGE_NOTICE_RES));
	app->Send(GetHandle(), &packet);
}

void CChatServerSession::RecvAuctionHouseSellReq(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_TENKAICHIDAISIJYOU_SELL_REQ * req = (sTQ_TENKAICHIDAISIJYOU_SELL_REQ*)pPacket->GetPacketData();

	CNtlPacket packet(sizeof(sQT_TENKAICHIDAISIJYOU_SELL_RES));
	sQT_TENKAICHIDAISIJYOU_SELL_RES * res = (sQT_TENKAICHIDAISIJYOU_SELL_RES *)packet.GetPacketData();
	res->wOpCode = QT_TENKAICHIDAISIJYOU_SELL_RES;
	res->byServerChannelIndex = req->byServerChannelIndex;
	res->byServerIndex = req->byServerIndex;
	res->charId = req->charId;
	res->byPlace = req->byPlace;
	res->byPosition = req->byPosition;
	res->dwFee = req->dwFee;
	res->wResultCode = GAME_SUCCESS;

	CPlayerCache* pCache = g_pPlayerCache->GetCharacter(req->charId);
	if (pCache)
	{
		if (pCache->GetZeni() >= req->dwFee)
		{
			if (sITEM_DATA* pItem = pCache->GetItemData(req->itemId))
			{
				if (pItem->byStackcount > req->byCount) // if we have more stack count than we sell
				{
					// create new item
					sITEM_DATA rItemData;
					memcpy(&rItemData, pItem, sizeof(sITEM_DATA));
					rItemData.charId = 0;
					rItemData.byStackcount = req->byCount;
					rItemData.itemId = g_pItemManager->CreateItem(rItemData);


					sTENKAICHIDAISIJYOU_DATA* pData = new sTENKAICHIDAISIJYOU_DATA;
					pData->nItem = g_pAH->AcquireID();
					pData->charId = req->charId;
					pData->byTabType = req->byTabType;
					pData->byItemType = req->byItemType;
					pData->byItemLevel = req->byItemLevel;
					NTL_SAFE_WCSCPY(pData->awchItemName, req->awchItemName);
					NTL_SAFE_WCSCPY(pData->awchSeller, req->awchSeller);
					pData->dwPrice = req->dwPrice;
					pData->nStartSellTime = req->nStartSellTime;
					pData->nEndSellTime = req->nEndSellTime;
					pData->itemId = rItemData.itemId;
					pData->itemNo = pItem->itemNo;
					pData->byCount = req->byCount;
					pData->dwNeed_Class_Bit_Flag = req->dwClassBitFlag;
					pData->byRank = pItem->byRank;
					pData->byGrade = pItem->byGrade;
					pData->byCurrentDurability = pItem->byCurrentDurability;
					pData->byBattleAttribute = pItem->byBattleAttribute;
					NTL_SAFE_WCSCPY(pData->awchMaker, pItem->awchMaker);
					memcpy(&pData->sOptionSet, &pItem->sOptionSet, sizeof(sITEM_OPTION_SET));
					pData->nUseEndTime = pItem->nUseEndTime;
					pData->byRestrictState = pItem->byRestrictState;

					//ADD ITEM TO AH MAP
					g_pAH->InsertItem(pData);

					//add to db
					g_pAuctionHouseRepository->InsertListing(pData->nItem, req->charId, req->byTabType, req->awchItemName, pData->awchSeller, req->dwPrice, rItemData.itemId, req->nStartSellTime, req->nEndSellTime, req->byItemLevel, req->dwClassBitFlag, req->byItemType);


					// update stack count from original item
					pItem->byStackcount -= req->byCount;
					g_pItemRepository->UpdateCount(pItem->itemId, pItem->byStackcount);

					//update player zeni & db
					pCache->SetZeni(pCache->GetZeni() - req->dwFee);
					g_pCharacterRepository->UpdateMoney(req->charId, pCache->GetZeni());

					// packet
					memcpy(&res->sData, pData, sizeof(sTENKAICHIDAISIJYOU_DATA));
				}
				else if (pItem->byStackcount == req->byCount)
				{
					sTENKAICHIDAISIJYOU_DATA* pData = new sTENKAICHIDAISIJYOU_DATA;
					pData->nItem = g_pAH->AcquireID();
					pData->charId = req->charId;
					pData->byTabType = req->byTabType;
					pData->byItemType = req->byItemType;
					pData->byItemLevel = req->byItemLevel;
					NTL_SAFE_WCSCPY(pData->awchItemName, req->awchItemName);
					NTL_SAFE_WCSCPY(pData->awchSeller, req->awchSeller);
					pData->dwPrice = req->dwPrice;
					pData->nStartSellTime = req->nStartSellTime;
					pData->nEndSellTime = req->nEndSellTime;
					pData->itemId = req->itemId;
					pData->itemNo = pItem->itemNo;
					pData->byCount = req->byCount;
					pData->dwNeed_Class_Bit_Flag = req->dwClassBitFlag;
					pData->byRank = pItem->byRank;
					pData->byGrade = pItem->byGrade;
					pData->byCurrentDurability = pItem->byCurrentDurability;
					pData->byBattleAttribute = pItem->byBattleAttribute;
					NTL_SAFE_WCSCPY(pData->awchMaker, pItem->awchMaker);
					memcpy(&pData->sOptionSet, &pItem->sOptionSet, sizeof(sITEM_OPTION_SET));
					pData->nUseEndTime = pItem->nUseEndTime;
					pData->byRestrictState = pItem->byRestrictState;
					//ADD ITEM TO AH MAP
					g_pAH->InsertItem(pData); 

					//delete & remove item from seller
					pCache->RemoveItem(req->itemId);

					//unset owner
					g_pItemRepository->ClearOwner(req->itemId);

					//add to db
					g_pAuctionHouseRepository->InsertListing(pData->nItem, req->charId, req->byTabType, req->awchItemName, pData->awchSeller, req->dwPrice, req->itemId, req->nStartSellTime, req->nEndSellTime, req->byItemLevel, req->dwClassBitFlag, req->byItemType);

					//update player zeni & db
					pCache->SetZeni(pCache->GetZeni() - req->dwFee);
					g_pCharacterRepository->UpdateMoney(req->charId, pCache->GetZeni());

					// packet
					memcpy(&res->sData, pData, sizeof(sTENKAICHIDAISIJYOU_DATA));
				}
				else res->wResultCode = TENKAICHIDAISIJYOU_CANNOT_LACK_OF_ITEM_STACK;
			}
			else res->wResultCode = TENKAICHIDAISIJYOU_CANNOT_INVALID_ITEM;
		}
		else res->wResultCode = TENKAICHIDAISIJYOU_CANNOT_SELL_NO_MONEY;
	}
	else res->wResultCode = QUERY_FAIL;

	packet.SetPacketLen(sizeof(sQT_TENKAICHIDAISIJYOU_SELL_RES));
	app->Send(GetHandle(), &packet);
}

void CChatServerSession::RecvAuctionHouseSellCancelReq(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_TENKAICHIDAISIJYOU_SELL_CANCEL_REQ * req = (sTQ_TENKAICHIDAISIJYOU_SELL_CANCEL_REQ*)pPacket->GetPacketData();

	CNtlPacket packet(sizeof(sQT_TENKAICHIDAISIJYOU_SELL_CANCEL_RES));
	sQT_TENKAICHIDAISIJYOU_SELL_CANCEL_RES * res = (sQT_TENKAICHIDAISIJYOU_SELL_CANCEL_RES *)packet.GetPacketData();
	res->wOpCode = QT_TENKAICHIDAISIJYOU_SELL_CANCEL_RES;
	res->charId = req->charId;
	res->wResultCode = GAME_SUCCESS;
	res->nItem = req->nItem;
	res->mailId = INVALID_MAILID;

	CPlayerCache* pCache = g_pPlayerCache->GetCharacter(req->charId);
	if (pCache)
	{
		if (sTENKAICHIDAISIJYOU_DATA* pData = g_pAH->GetItem(req->nItem))
		{
			int mailtextsize = (int)wcslen(req->wchText);
			DBOTIME createtime = time(NULL);
			DBOTIME endtime = createtime + (10 * 86400); // 10 days
			SYSTEMTIME ti;
			GetLocalTime(&ti);

			//enter email to database
			g_pMailRepository->InsertItemMail(req->charId, eMAIL_SENDER_TYPE_SYSTEM, eMAIL_TYPE_ITEM, mailtextsize, req->wchText, pData->itemId, createtime, endtime, 10, ti.wYear, ti.wMonth, ti.wDay, ti.wHour, ti.wMinute, ti.wSecond);

			//delete & remove from AH & DB
			delete pData;
			g_pAH->EraseItem(req->nItem);
			g_pAuctionHouseRepository->DeleteListing(req->nItem);
		}
		else res->wResultCode = TENKAICHIDAISIJYOU_CANNOT_NOT_EXIST;
	}
	else res->wResultCode = QUERY_FAIL;

	packet.SetPacketLen(sizeof(sQT_TENKAICHIDAISIJYOU_SELL_CANCEL_RES));
	app->Send(GetHandle(), &packet);
}

void CChatServerSession::RecvAuctionHouseBuyReq(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_TENKAICHIDAISIJYOU_BUY_REQ * req = (sTQ_TENKAICHIDAISIJYOU_BUY_REQ*)pPacket->GetPacketData();

	CNtlPacket packet(sizeof(sQT_TENKAICHIDAISIJYOU_BUY_RES));
	sQT_TENKAICHIDAISIJYOU_BUY_RES * res = (sQT_TENKAICHIDAISIJYOU_BUY_RES *)packet.GetPacketData();
	res->wOpCode = QT_TENKAICHIDAISIJYOU_BUY_RES;
	res->charId = req->charId;
	res->dwMoney = req->dwMoney;
	res->nItem = req->nItem;
	res->wResultCode = GAME_SUCCESS;

	CPlayerCache* pCache = g_pPlayerCache->GetCharacter(req->charId);
	if (pCache)
	{
		if (pCache->GetZeni() >= req->dwMoney)
		{
			if (sTENKAICHIDAISIJYOU_DATA* pData = g_pAH->GetItem(req->nItem))
			{
				g_pAuctionHouseRepository->InsertLog(req->sellcharId, res->charId, req->dwMoney, pData->itemNo, pData->itemId);

				//insert into log

				DBOTIME createtime = time(NULL);
				DBOTIME endtime = createtime + (10 * 86400); // 10 days

				SYSTEMTIME ti;
				GetLocalTime(&ti);

				int buyTextSize = (int)wcslen(req->wchBuyText);
				int sellTextSize = (int)wcslen(req->wchSellText);

				//enter email to database <buyer>
				g_pMailRepository->InsertItemMail(req->charId, eMAIL_SENDER_TYPE_SYSTEM, eMAIL_TYPE_ITEM, buyTextSize, req->wchBuyText, pData->itemId, createtime, endtime, 10, ti.wYear, ti.wMonth, ti.wDay, ti.wHour, ti.wMinute, ti.wSecond);

				//enter email to database <seller>
				g_pMailRepository->InsertZennyMail(req->sellcharId, eMAIL_SENDER_TYPE_SYSTEM, eMAIL_TYPE_ZENNY, sellTextSize, req->wchSellText, req->dwMoney, createtime, endtime, 10, ti.wYear, ti.wMonth, ti.wDay, ti.wHour, ti.wMinute, ti.wSecond);

				//delete & remove from AH & DB
				delete pData;
				g_pAH->EraseItem(req->nItem);
				g_pAuctionHouseRepository->DeleteListing(req->nItem);

				//remove & update zeni from buyer
				pCache->SetZeni(pCache->GetZeni() - req->dwMoney);
				g_pCharacterRepository->UpdateMoney(req->charId, pCache->GetZeni());
			}
			else res->wResultCode = TENKAICHIDAISIJYOU_CANNOT_NOT_EXIST;
		}
		else res->wResultCode = TENKAICHIDAISIJYOU_CANNOT_BUY_NO_MONEY;
	}
	else res->wResultCode = QUERY_FAIL;

	packet.SetPacketLen(sizeof(sQT_TENKAICHIDAISIJYOU_BUY_RES));
	app->Send(GetHandle(), &packet);
}

void CChatServerSession::RecvAuctionHouseServerDataReq(CNtlPacket * pPacket, CQueryServer * app)
{
	sTQ_TENKAICHIDAISIJYOU_SERVERDATA_REQ * req = (sTQ_TENKAICHIDAISIJYOU_SERVERDATA_REQ*)pPacket->GetPacketData();
	UNREFERENCED_PARAMETER(req);

	int nCount = 0;
	int nTotal = g_pAH->GetCount();

	CNtlPacket packet(sizeof(sQT_TENKAICHIDAISIJYOU_SERVERDATA_RES));
	sQT_TENKAICHIDAISIJYOU_SERVERDATA_RES * res = (sQT_TENKAICHIDAISIJYOU_SERVERDATA_RES *)packet.GetPacketData();
	res->wOpCode = QT_TENKAICHIDAISIJYOU_SERVERDATA_RES;
	res->byCurPacketCount = 0;
	res->bEndList = false;

	for (auto it = g_pAH->GetBegin(); it != g_pAH->GetEnd(); it++)
	{
		nCount++;
		memcpy(&res->sData[res->byCurPacketCount++], it->second, sizeof(sTENKAICHIDAISIJYOU_DATA));

		if (res->byCurPacketCount == 10)
		{
			packet.SetPacketLen(sizeof(sQT_TENKAICHIDAISIJYOU_SERVERDATA_RES));
			app->Send(GetHandle(), &packet);

			res->byCurPacketCount = 0;
			memset(res->sData, NULL, sizeof(res->sData));
		}

	}

	res->bEndList = (nCount >= nTotal) ? true : false;
	packet.SetPacketLen(sizeof(sQT_TENKAICHIDAISIJYOU_SERVERDATA_RES));
	app->Send(GetHandle(), &packet);
}

void CChatServerSession::RecvAuctionHousePeriodEndReq(CNtlPacket * pPacket, CQueryServer * app)
{
	UNREFERENCED_PARAMETER(app);

	sTQ_TENKAICHIDAISIJYOU_PERIODEND_REQ * req = (sTQ_TENKAICHIDAISIJYOU_PERIODEND_REQ*)pPacket->GetPacketData();

	CNtlPacket packet(sizeof(sQT_TENKAICHIDAISIJYOU_PERIODEND_RES));
	sQT_TENKAICHIDAISIJYOU_PERIODEND_RES * res = (sQT_TENKAICHIDAISIJYOU_PERIODEND_RES *)packet.GetPacketData();
	res->wOpCode = QT_TENKAICHIDAISIJYOU_PERIODEND_RES;
	res->wResultCode = GAME_SUCCESS;
	res->nItem = req->nItem;
	res->mailId = INVALID_MAILID;
	res->bList = false;
	res->charId = req->charId;
	res->itemId = req->itemId;
	res->dwPrice = req->dwPrice;

	if (sTENKAICHIDAISIJYOU_DATA* pData = g_pAH->GetItem(req->nItem))
	{
		DBOTIME createtime = time(NULL);
		DBOTIME endtime = createtime + (10 * 86400); // 10 days

		SYSTEMTIME ti;
		GetLocalTime(&ti);

		//enter email to database
		g_pMailRepository->InsertItemMail(pData->charId, eMAIL_SENDER_TYPE_SYSTEM, eMAIL_TYPE_ITEM, (int)wcslen(req->wchText), req->wchText, pData->itemId, createtime, endtime, 10, ti.wYear, ti.wMonth, ti.wDay, ti.wHour, ti.wMinute, ti.wSecond);


		//delete & remove from AH & DB
		delete pData;
		g_pAH->EraseItem(req->nItem);
		g_pAuctionHouseRepository->DeleteListing(req->nItem);
	}
	else res->wResultCode = TENKAICHIDAISIJYOU_CANNOT_NOT_EXIST;

	//packet.SetPacketLen(sizeof(sQT_TENKAICHIDAISIJYOU_PERIODEND_RES));
	//app->Send(GetHandle(), &packet);
}

static void MutePlayer(CHARACTERID charId, sTQ_MUTE_PLAYER_NFY* req)
{
	DBOTIME muteDuration = req->dwDurationInMinute * 60 * 1000; // minutes to milliseconds

	DBOTIME createtime = time(NULL);
	DBOTIME endtime = createtime + (10 * 86400); // 10 days

	SYSTEMTIME ti;
	GetLocalTime(&ti);

	//enter log
	g_pAuditLogRepository->InsertMuteLog(charId, req->accountId, req->dwDurationInMinute, req->wchReason, muteDuration);

	//enter mail
	g_pMailRepository->InsertBasicMail(charId, eMAIL_SENDER_TYPE_SYSTEM, eMAIL_TYPE_BASIC, (int)wcslen(req->wchReason), req->wchReason, req->awchGmCharName, createtime, endtime, 10, ti.wYear, ti.wMonth, ti.wDay, ti.wHour, ti.wMinute, ti.wSecond);
}

void CChatServerSession::RecvMutePlayerNfy(CNtlPacket * pPacket, CQueryServer * app)
{
	UNREFERENCED_PARAMETER(app);

	sTQ_MUTE_PLAYER_NFY * req = (sTQ_MUTE_PLAYER_NFY*)pPacket->GetPacketData();

	if (req->dwDurationInMinute == 0) // unmute
	{
		g_pAuditLogRepository->DeleteMuteLog(req->charId);
	}
	else if (req->charId != INVALID_CHARACTERID)
	{
		MutePlayer(req->charId, req);
	}
	else
	{
		g_pCharacterRepository->FindCharIdByNameAsync(req->awchCharName, [sReq = *req](QueryResultVector& results) mutable
		{
			if (results[0].result)
				MutePlayer(results[0].result->Fetch()[0].GetUInt32(), &sReq);
		});
	}
}

// serializes HLS slot-machine extract requests against each other; a
// multi-item draw makes several AcquireProductId()/CAccountCache/CPlayerCache
// mutations in a row on this same account+character, and QueryServer's IOCP
// worker pool can otherwise run two extract requests concurrently and
// interleave those mutations (product-id collisions, racing cache writes) -
// the wider window on multi-item draws is exactly why those crash while
// single-item draws mostly don't
static CNtlMutex s_hlsExtractMutex;

void CChatServerSession::RecvHlsSlotMachineExtractReq(CNtlPacket * pPacket, CQueryServer * app)
{
	CNtlLock lock(&s_hlsExtractMutex);

	sTQ_HLS_SLOT_MACHINE_EXTRACT_REQ * req = (sTQ_HLS_SLOT_MACHINE_EXTRACT_REQ*)pPacket->GetPacketData();

	CNtlPacket packet(sizeof(sQT_HLS_SLOT_MACHINE_EXTRACT_RES));
	sQT_HLS_SLOT_MACHINE_EXTRACT_RES * res = (sQT_HLS_SLOT_MACHINE_EXTRACT_RES *)packet.GetPacketData();
	res->wOpCode = QT_HLS_SLOT_MACHINE_EXTRACT_RES;
	res->wResultCode = CHAT_SUCCESS;
	res->accountId = req->accountId;
	res->byExtractCount = req->byExtractCount;
	res->byHlsMachineType = req->byHlsMachineType;
	res->charId = req->charId;
	res->wCoin = req->wCoin;
	res->wMachineIndex = req->machineIndex;

	CAccountCache* pCache = g_pPlayerCache->GetAccount(req->accountId);
	if (pCache)
	{
		CPlayerCache* pCharCache = g_pPlayerCache->GetCharacter(req->charId);
		if (pCharCache)
		{
			bool bIsEvent = (req->byHlsMachineType == HLS_MACHINE_TYPE_EVENT);
			DWORD dwCurCoin = bIsEvent ? pCache->GetEventCoin() : pCache->GetWaguCoin();

			if (dwCurCoin >= (DWORD)req->wCoin)
			{
				SYSTEMTIME ti;
				GetLocalTime(&ti);

				for (BYTE i = 0; i < req->byExtractCount; i++)
				{
					res->ItemTblidx[i] = req->aItemTblidx[i];
					res->byStackCount[i] = req->abyStackCount[i];
					res->bySetCount[i] = req->abySetCount[i];
					res->byRanking[i] = req->byRanking[i];

					res->aProductId[i] = g_pCashshopManager->AcquireProductId();

					//create & add item to cache
					sCASHITEM_BRIEF* pBrief = new sCASHITEM_BRIEF;
					pBrief->byStackCount = req->abyStackCount[i];
					pBrief->HLSitemTblidx = req->aItemTblidx[i];
					pBrief->qwProductId = res->aProductId[i];
					pBrief->tRegTime.day = (BYTE)ti.wDay;
					pBrief->tRegTime.hour = (BYTE)ti.wHour;
					pBrief->tRegTime.minute = (BYTE)ti.wMinute;
					pBrief->tRegTime.month = (BYTE)ti.wMonth;
					pBrief->tRegTime.second = (BYTE)ti.wSecond;
					pBrief->tRegTime.year = ti.wYear;
					pCache->InsertCashItem(pBrief);

					g_pCashShopRepository->InsertStorageItem(res->aProductId[i], req->accountId, pBrief->HLSitemTblidx, pBrief->byStackCount, ti.wYear, ti.wMonth, ti.wDay, ti.wHour, ti.wMinute, ti.wSecond, ti.wMilliseconds, req->accountId, 1);
				}

				g_pAuditLogRepository->InsertSlotMachineLog(req->accountId, req->charId, req->byExtractCount, req->byHlsMachineType, req->wCoin, dwCurCoin, dwCurCoin - (DWORD)req->wCoin, res->aProductId[0], res->aProductId[1], res->aProductId[2], res->aProductId[3], res->aProductId[4], res->aProductId[5], res->aProductId[6], res->aProductId[7], res->aProductId[8], res->aProductId[9]);

				if (bIsEvent)
				{
					pCache->SetEventCoin(dwCurCoin - (DWORD)req->wCoin);
					g_pAccountRepository->UpdateEventCoins(req->accountId, pCache->GetEventCoin());
				}
				else
				{
					pCache->SetWaguCoin(dwCurCoin - (DWORD)req->wCoin);
					g_pAccountRepository->UpdateWaguCoins(req->accountId, pCache->GetWaguCoin());

					if (req->waguPoint > 0)
					{
						DWORD dwNewWaguPoints = min(pCharCache->GetWaguPoints() + (DWORD)req->waguPoint, 2000);
						pCharCache->SetWaguPoints(dwNewWaguPoints);
						g_pCharacterRepository->UpdateWaguPoint(req->charId, dwNewWaguPoints);
					}
				}

				res->waguPoint = (WORD)pCharCache->GetWaguPoints();
			}
			else res->wResultCode = QUERY_FAIL;
		}
		else res->wResultCode = QUERY_FAIL;
	}
	else res->wResultCode = QUERY_FAIL;

	packet.SetPacketLen(sizeof(sQT_HLS_SLOT_MACHINE_EXTRACT_RES));
	app->Send(GetHandle(), &packet);
}


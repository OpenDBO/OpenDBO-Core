#include "stdafx.h"
#include "DojoRepository.h"
#include "../QueryServer.h"


smart_ptr<QueryResult> CDojoRepository::LoadDojos()
{
	return GetCharDB.Query("SELECT * FROM dojos LIMIT 7");
}

void CDojoRepository::DeleteByGuildId(GUILDID guildId)
{
	GetCharDB.Execute("DELETE FROM dojos WHERE guild_id=%u", guildId);
}

void CDojoRepository::InsertDojo(GUILDID guildId, TBLIDX dojoTblidx, WCHAR* wszGuildName)
{
	GetCharDB.Execute("INSERT INTO dojos (guild_id, dojo_tblidx, guild_name) VALUES (%u,%u,\"%s\")", guildId, dojoTblidx, GetCharDB.EscapeWideString(wszGuildName).c_str());
}

void CDojoRepository::ResetDojo(GUILDID guildId, WCHAR* wszGuildName, GUILDID challengeGuildId, TBLIDX dojoTblidx)
{
	GetCharDB.Execute("UPDATE dojos SET guild_id=%u, level=0, peace_status=0, peace_points=0, guild_name=\"%s\", leader_name=(null), notice=(null), challenge_guild_id=%u, seed_char_name=(null) WHERE dojo_tblidx=%u",
		guildId, GetCharDB.EscapeWideString(wszGuildName).c_str(), challengeGuildId, dojoTblidx);
}

void CDojoRepository::DeleteByTblidx(TBLIDX dojoTblidx)
{
	GetCharDB.Execute("DELETE FROM dojos WHERE dojo_tblidx=%u", dojoTblidx);
}

void CDojoRepository::UpdateLevel(BYTE byLevel, GUILDID guildId)
{
	GetCharDB.Execute("UPDATE dojos SET level=%u WHERE guild_id=%u", byLevel, guildId);
}

void CDojoRepository::UpdateSeedCharName(WCHAR* wszCharName, TBLIDX dojoTblidx)
{
	GetCharDB.Execute("UPDATE dojos SET seed_char_name=\"%s\" WHERE dojo_tblidx=%u", GetCharDB.EscapeWideString(wszCharName).c_str(), dojoTblidx);
}

void CDojoRepository::ClearSeedCharName(TBLIDX dojoTblidx)
{
	GetCharDB.Execute("UPDATE dojos SET seed_char_name=(Null) WHERE dojo_tblidx=%u", dojoTblidx);
}

void CDojoRepository::UpdateGuildName(GUILDID guildId, WCHAR* wszGuildName)
{
	GetCharDB.Execute("UPDATE dojos SET guild_name=\"%s\" WHERE guild_id=%u", GetCharDB.EscapeWideString(wszGuildName).c_str(), guildId);
}

void CDojoRepository::UpdateNotice(WCHAR* wszLeaderName, char* rawMessage, GUILDID guildId)
{
	GetCharDB.Execute("UPDATE dojos SET leader_name=\"%s\", notice=\"%s\" WHERE guild_id=%u", GetCharDB.EscapeWideString(wszLeaderName).c_str(), GetCharDB.EscapeString(rawMessage).c_str(), guildId);
}

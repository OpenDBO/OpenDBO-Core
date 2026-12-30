#include "stdafx.h"
#include "GuildRepository.h"
#include "../QueryServer.h"


smart_ptr<QueryResult> CGuildRepository::LoadGuilds()
{
	return GetCharDB.Query("SELECT * FROM guilds");
}

smart_ptr<QueryResult> CGuildRepository::LoadGuildMembers(GUILDID guildId, DWORD dwLimit)
{
	return GetCharDB.Query("SELECT id,char_name,account_id,level,race,class,reputation FROM characters WHERE guild_id=%u LIMIT %u", guildId, dwLimit);
}

void CGuildRepository::LoadGuildBankAsync(GUILDID guildId, std::function<void(QueryResultVector&)> onResult)
{
	AsyncQuery* q = new AsyncQuery(new SQLFunctionCallback(std::move(onResult)));
	q->AddQuery("SELECT * FROM items WHERE guild_id=%u ORDER BY place ASC LIMIT 96", guildId); //NTL_MAX_COUNT_GUILD_HAVE_TOTAL_ITEM
	q->AddQuery("SELECT zeni FROM guilds WHERE id=%u LIMIT 1", guildId);
	GetCharDB.QueueAsyncQuery(q);
}

void CGuildRepository::InsertGuild(GUILDID guildId, WCHAR* wszName, CHARACTERID guildMaster, QWORD qwGuildFunctionFlag)
{
	GetCharDB.WaitExecute("INSERT INTO guilds(id,guild_name,master_char_id,function_flag)VALUES(%u, \"%s\", %u, %I64u)", guildId, GetCharDB.EscapeWideString(wszName).c_str(), guildMaster, qwGuildFunctionFlag);
}

void CGuildRepository::SetCharacterGuild(CHARACTERID charId, GUILDID guildId, WCHAR* wszGuildName)
{
	GetCharDB.Execute("UPDATE characters SET guild_id=%u, guild_name=\"%s\" WHERE id=%u", guildId, GetCharDB.EscapeWideString(wszGuildName).c_str(), charId);
}

void CGuildRepository::InsertGuildMember(GUILDID guildId, CHARACTERID charId)
{
	GetCharDB.Execute("INSERT INTO guild_members(guild_id,char_id)VALUES(%u,%u)", guildId, charId);
}

void CGuildRepository::RemoveMemberGuildFlag(CHARACTERID charId)
{
	GetCharDB.Execute("UPDATE characters SET guild_id=0, guild_name=(null) WHERE id=%u", charId);
}

void CGuildRepository::DeleteGuildMember(GUILDID guildId, CHARACTERID charId)
{
	GetCharDB.Execute("DELETE FROM guild_members WHERE guild_id=%u AND char_id=%u", guildId, charId);
}

void CGuildRepository::RemoveAllMembersGuildFlag(GUILDID guildId)
{
	GetCharDB.Execute("UPDATE characters SET guild_id=0, guild_name=(null) WHERE guild_id=%u", guildId);
}

void CGuildRepository::DeleteGuildMembers(GUILDID guildId)
{
	GetCharDB.Execute("DELETE FROM guild_members WHERE guild_id=%u", guildId);
}

void CGuildRepository::DeleteGuild(GUILDID guildId)
{
	GetCharDB.Execute("DELETE FROM guilds WHERE id=%u", guildId);
}

void CGuildRepository::UpdateSecondMaster(const char* columnName, CHARACTERID value, GUILDID guildId)
{
	GetCharDB.Execute("UPDATE guilds SET %s=%u WHERE id=%u", columnName, value, guildId);
}

void CGuildRepository::UpdateGuildMaster(CHARACTERID masterCharId, GUILDID guildId)
{
	GetCharDB.Execute("UPDATE guilds SET master_char_id=%u WHERE id=%u", masterCharId, guildId);
}

void CGuildRepository::UpdateReputationAndFunctionFlag(DWORD reputation, QWORD functionFlag, GUILDID guildId)
{
	GetCharDB.Execute("UPDATE guilds SET guild_reputation=%u, function_flag=%I64u WHERE id=%u", reputation, functionFlag, guildId);
}

void CGuildRepository::UpdateReputationAndPointEver(DWORD reputation, DWORD pointEver, GUILDID guildId)
{
	GetCharDB.Execute("UPDATE guilds SET guild_reputation=%u, guild_point_ever=%u WHERE id=%u", reputation, pointEver, guildId);
}

void CGuildRepository::UpdateNotice(WCHAR* wszNoticeBy, char* rawMessage, GUILDID guildId)
{
	GetCharDB.Execute("UPDATE guilds SET notice_by=\"%s\", guild_notice=\"%s\" WHERE id=%u", GetCharDB.EscapeWideString(wszNoticeBy).c_str(), GetCharDB.EscapeString(rawMessage).c_str(), guildId);
}

void CGuildRepository::UpdateMark(sDBO_GUILD_MARK& mark, GUILDID guildId)
{
	GetCharDB.Execute("UPDATE guilds SET mark_in_color=%u, mark_in_line=%u, mark_main=%u, mark_main_color=%u, mark_out_color=%u, mark_out_line=%u WHERE id=%u",
		mark.byMarkInColor, mark.byMarkInLine, mark.byMarkMain, mark.byMarkMainColor, mark.byMarkOutColor, mark.byMarkOutLine, guildId);
}

void CGuildRepository::InsertNameChangeLog(GUILDID guildId, WCHAR* wszCurrentName, WCHAR* wszNewName)
{
	GetLogDB.Execute("INSERT INTO guild_name_change_log (guild_id,current_name,new_name) VALUES (%u,\"%s\",\"%s\")", guildId, GetLogDB.EscapeWideString(wszCurrentName).c_str(), GetLogDB.EscapeWideString(wszNewName).c_str());
}

bool CGuildRepository::UpdateGuildNameWait(WCHAR* wszNewName, GUILDID guildId)
{
	return GetCharDB.WaitExecute("UPDATE guilds SET guild_name=\"%s\" WHERE id=%u", GetCharDB.EscapeWideString(wszNewName).c_str(), guildId); //must be wait to avoid 2 people creating the same name in the same time
}

void CGuildRepository::UpdateZeni(DWORD zeni, GUILDID guildId)
{
	GetCharDB.Execute("UPDATE guilds SET zeni=%u WHERE id=%u", zeni, guildId);
}

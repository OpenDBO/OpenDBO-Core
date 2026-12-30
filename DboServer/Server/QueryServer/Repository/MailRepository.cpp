#include "stdafx.h"
#include "MailRepository.h"
#include "../QueryServer.h"
#include "../PlayerCache.h"


void CMailRepository::DeleteMailByChar(CHARACTERID charId)
{
	GetCharDB.Execute("DELETE FROM mail WHERE char_id=%u", charId);
}

void CMailRepository::InsertItemMail(CHARACTERID charId, BYTE bySenderType, BYTE byMailType, int textSize, WCHAR* wszText, ITEMID itemId, DBOTIME createTime, DBOTIME endTime, WORD remainDay, WORD year, BYTE month, BYTE day, BYTE hour, BYTE minute, BYTE second)
{
	GetCharDB.Execute("INSERT INTO mail (char_id, sender_type, mail_type, text_size, text, item_id, from_name, create_time, end_time, remain_day,year,month,day,hour,minute,second) VALUES (%u,%u,%u,%u,\"%s\",%I64u,'System',%I64u,%I64u,%u,%u,%u,%u,%u,%u,%u)",
		charId, bySenderType, byMailType, textSize, GetCharDB.EscapeWideString(wszText).c_str(), itemId, createTime, endTime, remainDay, year, month, day, hour, minute, second);
}

void CMailRepository::InsertZennyMail(CHARACTERID charId, BYTE bySenderType, BYTE byMailType, int textSize, WCHAR* wszText, DWORD dwZenny, DBOTIME createTime, DBOTIME endTime, WORD remainDay, WORD year, BYTE month, BYTE day, BYTE hour, BYTE minute, BYTE second)
{
	GetCharDB.Execute("INSERT INTO mail (char_id, sender_type, mail_type, text_size, text, zenny, from_name, create_time, end_time, remain_day,year,month,day,hour,minute,second) VALUES (%u,%u,%u,%u,\"%s\",%u,'System',%I64u,%I64u,%u,%u,%u,%u,%u,%u,%u)",
		charId, bySenderType, byMailType, textSize, GetCharDB.EscapeWideString(wszText).c_str(), dwZenny, createTime, endTime, remainDay, year, month, day, hour, minute, second);
}

void CMailRepository::InsertBasicMail(CHARACTERID charId, BYTE bySenderType, BYTE byMailType, int textSize, WCHAR* wszText, WCHAR* wszFromName, DBOTIME createTime, DBOTIME endTime, WORD remainDay, WORD year, BYTE month, BYTE day, BYTE hour, BYTE minute, BYTE second)
{
	GetCharDB.Execute("INSERT INTO mail (char_id, sender_type, mail_type, text_size, text, from_name, create_time, end_time, remain_day,year,month,day,hour,minute,second) VALUES (%u,%u,%u,%u, \"%s\", \"%s\", %I64u,%I64u,%u,%u,%u,%u,%u,%u,%u)",
		charId, bySenderType, byMailType, textSize, GetCharDB.EscapeWideString(wszText).c_str(), GetCharDB.EscapeWideString(wszFromName).c_str(), createTime, endTime, remainDay, year, month, day, hour, minute, second);
}

void CMailRepository::LoadMailboxAsync(CPlayerCache* pCache, CHARACTERID charId, HOBJECT handle, HOBJECT hObject)
{
	SQLCallbackBase* pCallBack = new SQLClassCallbackP2<CPlayerCache, HOBJECT, HOBJECT>(pCache, &CPlayerCache::StartMailResult, handle, hObject);
	AsyncQuery * q = new AsyncQuery(pCallBack);
	q->AddQuery("SELECT * FROM mail WHERE char_id=%u LIMIT 30", charId); // LIMIT NTL_MAX_MAIL_SLOT_COUNT
	q->AddQuery("SELECT i.* FROM mail m INNER JOIN items i ON i.id=m.item_id WHERE m.char_id=%u", charId);
	GetCharDB.QueueAsyncQuery(q);
}

void CMailRepository::LoadMailDetailAsync(CPlayerCache* pCache, CHARACTERID charId, HOBJECT handle, HOBJECT hObject)
{
	SQLCallbackBase* pCallBack = new SQLClassCallbackP2<CPlayerCache, HOBJECT, HOBJECT>(pCache, &CPlayerCache::LoadMailResult, handle, hObject);
	AsyncQuery * q = new AsyncQuery(pCallBack);
	q->AddQuery("SELECT * FROM mail WHERE char_id=%u LIMIT 30", charId); // LIMIT NTL_MAX_MAIL_SLOT_COUNT
	q->AddQuery("SELECT i.* FROM mail m INNER JOIN items i ON i.id=m.item_id WHERE m.char_id=%u", charId);
	GetCharDB.QueueAsyncQuery(q);
}

void CMailRepository::ReloadMailboxAsync(CPlayerCache* pCache, CHARACTERID charId, HOBJECT handle, bool bIsSchedule)
{
	SQLCallbackBase* pCallBack = new SQLClassCallbackP2<CPlayerCache, HOBJECT, bool>(pCache, &CPlayerCache::ScheduleReloadMailsResult, handle, bIsSchedule);
	AsyncQuery * q = new AsyncQuery(pCallBack);
	q->AddQuery("SELECT id,mail_type,zenny,is_accept,is_lock,is_read,sender_type,end_time FROM mail WHERE char_id=%u LIMIT 30", charId); // LIMIT NTL_MAX_MAIL_SLOT_COUNT
	GetCharDB.QueueAsyncQuery(q);
}

void CMailRepository::InsertTargetedMail(CHARACTERID targetCharId, BYTE bySenderType, BYTE byMailType, BYTE byTextSize, const char* text, DWORD zenny, ITEMID itemId, const char* targetNameUtf8, WCHAR* wszFromName, BYTE remainDay, WORD year, BYTE month, BYTE day, BYTE hour, BYTE minute, BYTE second)
{
	GetCharDB.Execute("INSERT INTO mail (char_id,sender_type,mail_type,text_size,text,zenny,item_id,target_name,from_name,remain_day,year,month,day,hour,minute,second)"
		"VALUES(%u,%u,%u,%u,\"%s\",%u, %I64u,\"%s\",\"%s\",%u,%u,%u,%u,%u,%u,%u)",
		targetCharId, bySenderType, byMailType, byTextSize, text, zenny, itemId, GetCharDB.EscapeString(std::string(targetNameUtf8)).c_str(), GetCharDB.EscapeWideString(wszFromName).c_str(), remainDay, year, month, day, hour, minute, second); // text comes escaped from the caller
}

void CMailRepository::UpdateReadFlag(DWORD mailId)
{
	GetCharDB.Execute("UPDATE mail SET is_read=1 WHERE id=%u", mailId);
}

void CMailRepository::UpdateAcceptFlag(DWORD mailId)
{
	GetCharDB.Execute("UPDATE mail SET is_accept=1 WHERE id=%u", mailId);
}

void CMailRepository::UpdateLockFlag(BOOL bIsLock, DWORD mailId)
{
	GetCharDB.Execute("UPDATE mail SET is_lock=%i WHERE id=%u", bIsLock, mailId);
}

void CMailRepository::DeleteMailById(DWORD mailId)
{
	GetCharDB.Execute("DELETE FROM mail WHERE id=%u", mailId);
}

void CMailRepository::FindSenderAsync(DWORD mailId, std::function<void(QueryResultVector&)> onResult)
{
	// not the name in the mail cache, the sender can have a new name since
	GetCharDB.QueryAsync(std::move(onResult), "SELECT m.from_name, c.id FROM mail m INNER JOIN characters c ON c.char_name=m.from_name WHERE m.id=%u LIMIT 1", mailId);
}

void CMailRepository::UpdateReturnToSender(CHARACTERID newCharId, const char* fromNameUtf8, WCHAR* wszNewFromName, DWORD mailId)
{
	GetCharDB.Execute("UPDATE mail SET char_id=%u,sender_type=2,target_name=\"%s\",from_name=\"%s\",is_lock=0,is_read=0 WHERE id=%u  LIMIT 1", newCharId, GetCharDB.EscapeString(std::string(fromNameUtf8)).c_str(), GetCharDB.EscapeWideString(wszNewFromName).c_str(), mailId);
}

void CMailRepository::UpdateFromNameByOldName(WCHAR* wszNewName, WCHAR* wszOldName)
{
	GetCharDB.Execute("UPDATE mail SET from_name=\"%s\" WHERE from_name=\"%s\"", GetCharDB.EscapeWideString(wszNewName).c_str(), GetCharDB.EscapeWideString(wszOldName).c_str());
}

void CMailRepository::UpdateTargetNameByOldName(WCHAR* wszNewName, WCHAR* wszOldName)
{
	GetCharDB.Execute("UPDATE mail SET target_name=\"%s\" WHERE target_name=\"%s\"", GetCharDB.EscapeWideString(wszNewName).c_str(), GetCharDB.EscapeWideString(wszOldName).c_str());
}

# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Repository/MailRepository.py

Python module, lovingly hand-ported from `DboServer/Server/QueryServer/Repository/MailRepository.cpp` (100 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from MailRepository import *  # noqa: F403 (it is fine)
from ...QueryServer import *  # noqa: F403 (it is fine)
from ...PlayerCache import *  # noqa: F403 (it is fine)


def DeleteMailByChar(self, charId) -> None:
    GetCharDB.Execute("DELETE FROM mail WHERE char_id=%u", charId)

def InsertItemMail(self, charId, bySenderType, byMailType, textSize, wszText, itemId, createTime, endTime, remainDay, year, month, day, hour, minute, second) -> None:
    GetCharDB.Execute("INSERT INTO mail (char_id, sender_type, mail_type, text_size, text, item_id, from_name, create_time, end_time, remain_day,year,month,day,hour,minute,second) VALUES (%u,%u,%u,%u,\"%s\",%I64u,'System',%I64u,%I64u,%u,%u,%u,%u,%u,%u,%u)", charId, bySenderType, byMailType, textSize, GetCharDB.EscapeWideString(wszText).c_str(), itemId, createTime, endTime, remainDay, year, month, day, hour, minute, second)

def InsertZennyMail(self, charId, bySenderType, byMailType, textSize, wszText, dwZenny, createTime, endTime, remainDay, year, month, day, hour, minute, second) -> None:
    GetCharDB.Execute("INSERT INTO mail (char_id, sender_type, mail_type, text_size, text, zenny, from_name, create_time, end_time, remain_day,year,month,day,hour,minute,second) VALUES (%u,%u,%u,%u,\"%s\",%u,'System',%I64u,%I64u,%u,%u,%u,%u,%u,%u,%u)", charId, bySenderType, byMailType, textSize, GetCharDB.EscapeWideString(wszText).c_str(), dwZenny, createTime, endTime, remainDay, year, month, day, hour, minute, second)

def InsertBasicMail(self, charId, bySenderType, byMailType, textSize, wszText, wszFromName, createTime, endTime, remainDay, year, month, day, hour, minute, second) -> None:
    GetCharDB.Execute("INSERT INTO mail (char_id, sender_type, mail_type, text_size, text, from_name, create_time, end_time, remain_day,year,month,day,hour,minute,second) VALUES (%u,%u,%u,%u, \"%s\", \"%s\", %I64u,%I64u,%u,%u,%u,%u,%u,%u,%u)", charId, bySenderType, byMailType, textSize, GetCharDB.EscapeWideString(wszText).c_str(), GetCharDB.EscapeWideString(wszFromName).c_str(), createTime, endTime, remainDay, year, month, day, hour, minute, second)

def LoadMailboxAsync(self, pCache, charId, handle, hObject) -> None:
    pCallBack = SQLClassCallbackP2<CPlayerCache, HOBJECT, HOBJECT>(pCache, CPlayerCache.StartMailResult, handle, hObject)
    q = AsyncQuery(pCallBack)
    q.AddQuery("SELECT * FROM mail WHERE char_id=%u LIMIT 30", charId)  # LIMIT NTL_MAX_MAIL_SLOT_COUNT
    GetCharDB.QueueAsyncQuery(q)

def LoadMailDetailAsync(self, pCache, charId, handle, hObject) -> None:
    pCallBack = SQLClassCallbackP2<CPlayerCache, HOBJECT, HOBJECT>(pCache, CPlayerCache.LoadMailResult, handle, hObject)
    q = AsyncQuery(pCallBack)
    q.AddQuery("SELECT * FROM mail WHERE char_id=%u LIMIT 30", charId)  # LIMIT NTL_MAX_MAIL_SLOT_COUNT
    GetCharDB.QueueAsyncQuery(q)

def ReloadMailboxAsync(self, pCache, charId, handle, bIsSchedule) -> None:
    pCallBack = SQLClassCallbackP2<CPlayerCache, HOBJECT, bool>(pCache, CPlayerCache.ScheduleReloadMailsResult, handle, bIsSchedule)
    q = AsyncQuery(pCallBack)
    q.AddQuery("SELECT id,mail_type,zenny,is_accept,is_lock,is_read,sender_type,end_time FROM mail WHERE char_id=%u LIMIT 30", charId)  # LIMIT NTL_MAX_MAIL_SLOT_COUNT
    GetCharDB.QueueAsyncQuery(q)

def InsertTargetedMail(self, targetCharId, bySenderType, byMailType, byTextSize, text, zenny, itemId, targetNameUtf8, wszFromName, remainDay, year, month, day, hour, minute, second) -> None:
    GetCharDB.Execute("INSERT INTO mail (char_id,sender_type,mail_type,text_size,text,zenny,item_id,target_name,from_name,remain_day,year,month,day,hour,minute,second)" "VALUES(%u,%u,%u,%u,\"%s\",%u, %I64u,\"%s\",\"%s\",%u,%u,%u,%u,%u,%u,%u)", targetCharId, bySenderType, byMailType, byTextSize, text, zenny, itemId, GetCharDB.EscapeString(str(targetNameUtf8)).c_str(), GetCharDB.EscapeWideString(wszFromName).c_str(), remainDay, year, month, day, hour, minute, second)

def UpdateReadFlag(self, mailId) -> None:
    GetCharDB.Execute("UPDATE mail SET is_read=1 WHERE id=%u", mailId)

def UpdateAcceptFlag(self, mailId) -> None:
    GetCharDB.Execute("UPDATE mail SET is_accept=1 WHERE id=%u", mailId)

def UpdateLockFlag(self, bIsLock, mailId) -> None:
    GetCharDB.Execute("UPDATE mail SET is_lock=%i WHERE id=%u", bIsLock, mailId)

def DeleteMailById(self, mailId) -> None:
    GetCharDB.Execute("DELETE FROM mail WHERE id=%u", mailId)

def GetFromNameById(self, mailId) -> "smart_ptr<QueryResult>":
    return GetCharDB.Query("SELECT from_name FROM mail WHERE id=%u LIMIT 1", mailId)  #we have to do this, in case the sender changed his char name

def UpdateReturnToSender(self, newCharId, fromNameUtf8, wszNewFromName, mailId) -> None:
    GetCharDB.Execute("UPDATE mail SET char_id=%u,sender_type=2,target_name=\"%s\",from_name=\"%s\",is_lock=0,is_read=0 WHERE id=%u  LIMIT 1", newCharId, GetCharDB.EscapeString(str(fromNameUtf8)).c_str(), GetCharDB.EscapeWideString(wszNewFromName).c_str(), mailId)

def UpdateFromNameByOldName(self, wszNewName, wszOldName) -> None:
    GetCharDB.Execute("UPDATE mail SET from_name=\"%s\" WHERE from_name=\"%s\"", GetCharDB.EscapeWideString(wszNewName).c_str(), GetCharDB.EscapeWideString(wszOldName).c_str())

def UpdateTargetNameByOldName(self, wszNewName, wszOldName) -> None:
    GetCharDB.Execute("UPDATE mail SET target_name=\"%s\" WHERE target_name=\"%s\"", GetCharDB.EscapeWideString(wszNewName).c_str(), GetCharDB.EscapeWideString(wszOldName).c_str())

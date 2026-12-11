# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Repository/GuildRepository.py

Python module, lovingly hand-ported from `DboServer/Server/QueryServer/Repository/GuildRepository.cpp` (106 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from GuildRepository import *  # noqa: F403 (it is fine)
from ...QueryServer import *  # noqa: F403 (it is fine)


def LoadGuilds(self) -> "smart_ptr<QueryResult>":
    return GetCharDB.Query("SELECT * FROM guilds")

def LoadGuildMembers(self, guildId, dwLimit) -> "smart_ptr<QueryResult>":
    return GetCharDB.Query("SELECT id,char_name,account_id,level,race,class,reputation FROM characters WHERE guild_id=%u LIMIT %u", guildId, dwLimit)

def GetZeniByGuildId(self, guildId) -> "smart_ptr<QueryResult>":
    return GetCharDB.Query("SELECT zeni FROM guilds WHERE id=%u LIMIT 1", guildId)

def InsertGuild(self, guildId, wszName, guildMaster, qwGuildFunctionFlag) -> None:
    GetCharDB.WaitExecute("INSERT INTO guilds(id,guild_name,master_char_id,function_flag)VALUES(%u, \"%s\", %u, %I64u)", guildId, GetCharDB.EscapeWideString(wszName).c_str(), guildMaster, qwGuildFunctionFlag)

def SetCharacterGuild(self, charId, guildId, wszGuildName) -> None:
    GetCharDB.Execute("UPDATE characters SET guild_id=%u, guild_name=\"%s\" WHERE id=%u", guildId, GetCharDB.EscapeWideString(wszGuildName).c_str(), charId)

def InsertGuildMember(self, guildId, charId) -> None:
    GetCharDB.Execute("INSERT INTO guild_members(guild_id,char_id)VALUES(%u,%u)", guildId, charId)

def RemoveMemberGuildFlag(self, charId) -> None:
    GetCharDB.Execute("UPDATE characters SET guild_id=0, guild_name=(null) WHERE id=%u", charId)

def DeleteGuildMember(self, guildId, charId) -> None:
    GetCharDB.Execute("DELETE FROM guild_members WHERE guild_id=%u AND char_id=%u", guildId, charId)

def RemoveAllMembersGuildFlag(self, guildId) -> None:
    GetCharDB.Execute("UPDATE characters SET guild_id=0, guild_name=(null) WHERE guild_id=%u", guildId)

def DeleteGuildMembers(self, guildId) -> None:
    GetCharDB.Execute("DELETE FROM guild_members WHERE guild_id=%u", guildId)

def DeleteGuild(self, guildId) -> None:
    GetCharDB.Execute("DELETE FROM guilds WHERE id=%u", guildId)

def UpdateSecondMaster(self, columnName, value, guildId) -> None:
    GetCharDB.Execute("UPDATE guilds SET %s=%u WHERE id=%u", columnName, value, guildId)

def UpdateGuildMaster(self, masterCharId, guildId) -> None:
    GetCharDB.Execute("UPDATE guilds SET master_char_id=%u WHERE id=%u", masterCharId, guildId)

def UpdateReputationAndFunctionFlag(self, reputation, functionFlag, guildId) -> None:
    GetCharDB.Execute("UPDATE guilds SET guild_reputation=%u, function_flag=%I64u WHERE id=%u", reputation, functionFlag, guildId)

def UpdateReputationAndPointEver(self, reputation, pointEver, guildId) -> None:
    GetCharDB.Execute("UPDATE guilds SET guild_reputation=%u, guild_point_ever=%u WHERE id=%u", reputation, pointEver, guildId)

def UpdateNotice(self, wszNoticeBy, rawMessage, guildId) -> None:
    GetCharDB.Execute("UPDATE guilds SET notice_by=\"%s\", guild_notice=\"%s\" WHERE id=%u", GetCharDB.EscapeWideString(wszNoticeBy).c_str(), GetCharDB.EscapeString(rawMessage).c_str(), guildId)

def UpdateMark(self, mark, guildId) -> None:
    GetCharDB.Execute("UPDATE guilds SET mark_in_color=%u, mark_in_line=%u, mark_main=%u, mark_main_color=%u, mark_out_color=%u, mark_out_line=%u WHERE id=%u", mark.byMarkInColor, mark.byMarkInLine, mark.byMarkMain, mark.byMarkMainColor, mark.byMarkOutColor, mark.byMarkOutLine, guildId)

def InsertNameChangeLog(self, guildId, wszCurrentName, wszNewName) -> None:
    GetLogDB.Execute("INSERT INTO guild_name_change_log (guild_id,current_name,new_name) VALUES (%u,\"%s\",\"%s\")", guildId, GetLogDB.EscapeWideString(wszCurrentName).c_str(), GetLogDB.EscapeWideString(wszNewName).c_str())

def UpdateGuildNameWait(self, wszNewName, guildId) -> "bool":
    return GetCharDB.WaitExecute("UPDATE guilds SET guild_name=\"%s\" WHERE id=%u", GetCharDB.EscapeWideString(wszNewName).c_str(), guildId)  #must be wait to avoid 2 people creating the same name in the same time

def UpdateZeni(self, zeni, guildId) -> None:
    GetCharDB.Execute("UPDATE guilds SET zeni=%u WHERE id=%u", zeni, guildId)

# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Repository/QuestRepository.py

Python module, lovingly hand-ported from `DboServer/Server/QueryServer/Repository/QuestRepository.cpp` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from QuestRepository import *  # noqa: F403 (it is fine)
from ...QueryServer import *  # noqa: F403 (it is fine)


def DeleteQuestItems(self, charId) -> None:
    GetCharDB.Execute("DELETE FROM questitems WHERE char_id=%u", charId)

def DeleteQuests(self, charId) -> None:
    GetCharDB.Execute("DELETE FROM quests WHERE char_id=%u", charId)

def UpdateQuestItemAmount(self, byCurCount, charId, byPos) -> None:
    GetCharDB.Execute("UPDATE questitems SET amount=%u WHERE char_id=%u AND pos=%u", byCurCount, charId, byPos)

def InsertQuestItem(self, charId, itemTblidx, byCurCount, byPos) -> None:
    GetCharDB.Execute("INSERT INTO questitems (char_id,tblidx,amount,pos) VALUES (%u,%u,%u,%u)", charId, itemTblidx, byCurCount, byPos)

def DeleteQuestItem(self, charId, byPos) -> None:
    GetCharDB.Execute("DELETE FROM questitems WHERE char_id=%u AND pos=%u", charId, byPos)

def UpdateQuestItemPos(self, byDestPos, charId, bySrcPos) -> None:
    GetCharDB.Execute("UPDATE questitems SET pos=%u WHERE char_id=%u AND pos=%u", byDestPos, charId, bySrcPos)

def UpdateQuestItemPosByTblidx(self, byDestPos, charId, tblidx, bySrcPos) -> None:
    GetCharDB.Execute("UPDATE questitems SET pos=%u WHERE char_id=%u AND tblidx=%u AND pos=%u", byDestPos, charId, tblidx, bySrcPos)

def DeleteQuestProgress(self, charId, questId) -> None:
    GetCharDB.Execute("DELETE FROM quests WHERE char_id=%u AND quest_id=%u", charId, questId)

def UpsertQuestProgress(self, charId, questId, tcQuestInfo, taQuestInfo, tgExcCGroup, tcPreId, tcCurId, tcId, taId, userData0, userData1, userData2, userData3, exceptTcId, exceptTaId, remainTime, qState) -> None:
    GetCharDB.Execute("INSERT INTO quests (char_id,quest_id,tc_quest_info,ta_quest_info,tg_exc_c_group,tc_pre_id,tc_cur_id,tc_id,ta_id,evt_user_data,evt_user_data_2,evt_user_data_3,evt_user_data_4,tc_time_info,ta_time_info,time_left,q_state)" "VALUES(%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u)" "ON DUPLICATE KEY UPDATE " "char_id=VALUES(char_id),quest_id=VALUES(quest_id),tc_quest_info=VALUES(tc_quest_info),ta_quest_info=VALUES(ta_quest_info),tg_exc_c_group=VALUES(tg_exc_c_group),tc_pre_id=VALUES(tc_pre_id),tc_cur_id=VALUES(tc_cur_id),tc_id=VALUES(tc_id),ta_id=VALUES(ta_id)," "evt_user_data=VALUES(evt_user_data),evt_user_data_2=VALUES(evt_user_data_2),evt_user_data_3=VALUES(evt_user_data_3),evt_user_data_4=VALUES(evt_user_data_4),tc_time_info=VALUES(tc_time_info),ta_time_info=VALUES(ta_time_info),time_left=VALUES(time_left),q_state=VALUES(q_state)", charId, questId, tcQuestInfo, taQuestInfo, tgExcCGroup, tcPreId, tcCurId, tcId, taId, userData0, userData1, userData2, userData3, exceptTcId, exceptTaId, remainTime, qState)

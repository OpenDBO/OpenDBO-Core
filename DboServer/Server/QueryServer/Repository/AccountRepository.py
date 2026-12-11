# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Repository/AccountRepository.py

Python module, lovingly hand-ported from `DboServer/Server/QueryServer/Repository/AccountRepository.cpp` (113 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from AccountRepository import *  # noqa: F403 (it is fine)
from ...QueryServer import *  # noqa: F403 (it is fine)
from ...PlayerCache import *  # noqa: F403 (it is fine)
from NtlPacketQG import *  # noqa: F403 (it is fine)
from ...GameServerSession import *  # noqa: F403 (it is fine)


def LoadAccountDataAsync(self, pAccount, accountId) -> None:
    pCallBack = SQLClassCallbackP0<CAccountCache>(pAccount, CAccountCache.OnLoadAccountInfo)
    q = AsyncQuery(pCallBack)
    q.AddQuery("SELECT mallpoints, is_gm, premium_slots, event_coins, wagu_coins FROM accounts WHERE id=%u", accountId)
    q.AddQuery("SELECT * FROM cashshop_storage WHERE account_id=%u AND is_moved=0", accountId)
    q.AddQuery("SELECT action_id, key_code FROM shortcuts WHERE account_id=%u", accountId)
    GetAccDB.QueueAsyncQuery(q)

def UpdateEventCoinsWait(self, accountId, eventCoins) -> "bool":
    return GetAccDB.WaitExecute("UPDATE accounts SET event_coins=%u WHERE id=%u", eventCoins, accountId)  #if player bought cash and did not update his cash in game.. This is why we do like this

def UpdateWaguCoinsWait(self, accountId, waguCoins) -> "bool":
    return GetAccDB.WaitExecute("UPDATE accounts SET wagu_coins=%u WHERE id=%u", waguCoins, accountId)  #if player bought cash and did not update his cash in game.. This is why we do like this

def InsertShortcut(self, accountId, wActionID, wKey) -> None:
    GetAccDB.Execute("INSERT INTO shortcuts (account_id,action_id,key_code) VALUES (%u,%u,%u)", accountId, wActionID, wKey)

def DeleteShortcut(self, accountId, wActionID) -> None:
    GetAccDB.Execute("DELETE FROM shortcuts WHERE account_id=%u AND action_id=%u", accountId, wActionID)

def UpdateShortcutKey(self, wKey, accountId, wActionID) -> None:
    GetAccDB.Execute("UPDATE shortcuts SET key_code=%u WHERE account_id=%u AND action_id=%u", wKey, accountId, wActionID)

def GetMallpoints(self, accountId) -> "smart_ptr<QueryResult>":
    return GetAccDB.Query("SELECT mallpoints FROM accounts WHERE id=%u", accountId)

def UpdateMallpointsDeductWait(self, price, accountId) -> "bool":
    return GetAccDB.WaitExecute("UPDATE accounts SET mallpoints=mallpoints-%u WHERE id=%u", price, accountId)  #if player bought cash and did not update his cash in game.. This is why we do like this

def BanAccount(self, targetAccountId) -> None:
    GetAccDB.Execute("UPDATE accounts SET acc_status='block' WHERE id=%u", targetAccountId)

def UpdateMallpointsWait(self, mallpoints, accountId) -> None:
    GetAccDB.WaitExecute("UPDATE accounts SET mallpoints=%u WHERE id=%u", mallpoints, accountId)

def UpdateEventCoins(self, accountId, eventCoins) -> None:
    GetAccDB.Execute("UPDATE accounts SET event_coins=%u WHERE id=%u", eventCoins, accountId)

def UpdateWaguCoins(self, accountId, waguCoins) -> None:
    GetAccDB.Execute("UPDATE accounts SET wagu_coins=%u WHERE id=%u", waguCoins, accountId)

def LoadEventRewardAsync(self, pAccount, accountId, handle, charId) -> None:
    pCallBack = SQLClassCallbackP2<CAccountCache, HOBJECT, CHARACTERID>(pAccount, CAccountCache.OnLoadEventReward, handle, charId)
    q = AsyncQuery(pCallBack)
    q.AddQuery("SELECT reward_tblidx, char_id, char_name FROM event_reward WHERE account_id=%u LIMIT %u", accountId, NTL_MAX_EVENT_REWARD_COUNT_IN_PACKET)
    GetAccDB.QueueAsyncQuery(q)

def DeleteEventReward(self, accountId, eventTblidx) -> None:
    GetAccDB.Execute("DELETE FROM event_reward WHERE account_id=%u AND reward_tblidx=%u", accountId, eventTblidx)

# a reward any character of the account takes once (char_id 0), an account that already has it keeps its row
def InsertAccountEventReward(self, accountId, eventTblidx) -> None:
    GetAccDB.Execute("INSERT IGNORE INTO event_reward (account_id,reward_tblidx,char_id,char_name) VALUES (%u,%u,0,\"\")", accountId, eventTblidx)

def InsertAccountEventRewardAll(self, eventTblidx) -> "DWORD":
    dwCount = 0

    result = GetAccDB.Query("SELECT COUNT(*) FROM accounts")
    if result:
        dwCount = result.Fetch()[0].GetUInt32()

    GetAccDB.Execute("INSERT IGNORE INTO event_reward (account_id,reward_tblidx,char_id,char_name) SELECT id,%u,0,\"\" FROM accounts", eventTblidx)

    return dwCount

def CheckAccountStatusAsync(self, pSession, charId, accountId) -> None:
    pCallBack3 = SQLClassCallbackP2<CGameServerSession, CHARACTERID, ACCOUNTID>(pSession, CGameServerSession.OnAccountCheck, charId, accountId)
    q3 = AsyncQuery(pCallBack3)
    q3.AddQuery("SELECT acc_status FROM accounts WHERE id=%u", accountId)
    GetAccDB.QueueAsyncQuery(q3)

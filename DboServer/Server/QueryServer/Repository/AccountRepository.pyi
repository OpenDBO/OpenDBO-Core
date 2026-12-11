# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Repository/AccountRepository.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/QueryServer/Repository/AccountRepository.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSingleton import *  # noqa: F403 (it is fine)
from DatabaseEnv import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)

CAccountCache = object  # forward declaration (python: "what is a forward declaration")
CGameServerSession = object  # forward declaration (python: "what is a forward declaration")

class CAccountRepository(CNtlSingleton<CAccountRepository>):

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __del__(self):
        pass

    # public:  (we are all consenting adults here)

    def LoadAccountDataAsync(self, pAccount, accountId) -> None: ...

    def UpdateEventCoinsWait(self, accountId, eventCoins) -> "bool": ...
    def UpdateWaguCoinsWait(self, accountId, waguCoins) -> "bool": ...

    def InsertShortcut(self, accountId, wActionID, wKey) -> None: ...
    def DeleteShortcut(self, accountId, wActionID) -> None: ...
    def UpdateShortcutKey(self, wKey, accountId, wActionID) -> None: ...

    def GetMallpoints(self, accountId) -> "smart_ptr<QueryResult>": ...
    def UpdateMallpointsDeductWait(self, price, accountId) -> "bool": ...
    def BanAccount(self, targetAccountId) -> None: ...
    def UpdateMallpointsWait(self, mallpoints, accountId) -> None: ...
    def UpdateEventCoins(self, accountId, eventCoins) -> None: ...
    def UpdateWaguCoins(self, accountId, waguCoins) -> None: ...
    def LoadEventRewardAsync(self, pAccount, accountId, handle, charId) -> None: ...
    def DeleteEventReward(self, accountId, eventTblidx) -> None: ...
    def InsertAccountEventReward(self, accountId, eventTblidx) -> None: ...
    def InsertAccountEventRewardAll(self, eventTblidx) -> "DWORD": ...
    def CheckAccountStatusAsync(self, pSession, charId, accountId) -> None: ...


GetAccountRepository = lambda : CAccountRepository.GetInstance()
g_pAccountRepository = GetAccountRepository()

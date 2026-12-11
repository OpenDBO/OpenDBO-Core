# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Repository/AuditLogRepository.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/QueryServer/Repository/AuditLogRepository.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSingleton import *  # noqa: F403 (it is fine)
from DatabaseEnv import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)

class CAuditLogRepository(CNtlSingleton<CAuditLogRepository>):

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __del__(self):
        pass

    # public:  (we are all consenting adults here)

    def InsertCharacterDeleteLog(self, accountId, charId) -> None: ...

    def InsertAccountBanLog(self, gmAccountId, targetAccountId, reason, byDuration) -> None: ...
    def InsertCharNameChangeLog(self, charId, wszOldName, wszNewName) -> None: ...
    def InsertItemUpgradeLog(self, charId, bIsSuccessful, itemId, itemTblidx, byCurGrade, byNewGrade, stoneId, stoneTblidx, bCoreItemUse, coreId, coreItemIdx) -> None: ...
    def InsertGmLog(self, charId, byLogType, message) -> None: ...

    def InsertMailDeletedLog(self, mailId, charId, bySenderType, byMailType, byTextSize, text, zenny, itemId, wszFromName, bIsAccept, bIsLock, bIsRead, endTime, year, month, day, hour, minute, second) -> None: ...

    def InsertMuteLog(self, charId, gmAccountId, durationInMinutes, wszReason, muteUntil) -> None: ...
    def DeleteMuteLog(self, charId) -> None: ...

    def InsertSlotMachineLog(self, accountId, charId, extractCount, machineType, coin, currentPoints, newPoints, productId1, productId2, productId3, productId4, productId5, productId6, productId7, productId8, productId9, productId10) -> None: ...

    def InsertTradeLog(self, charId, targetCharId, zeni, itemCount, itemId1, itemTblidx1, itemId2, itemTblidx2, itemId3, itemTblidx3, itemId4, itemTblidx4, itemId5, itemTblidx5, itemId6, itemTblidx6, itemId7, itemTblidx7, itemId8, itemTblidx8, itemId9, itemTblidx9, itemId10, itemTblidx10, itemId11, itemTblidx11, itemId12, itemTblidx12) -> None: ...

    def InsertPrivateShopLog(self, sellerCharId, buyerCharId, zeni, itemCount, itemId1, itemTblidx1, itemId2, itemTblidx2, itemId3, itemTblidx3, itemId4, itemTblidx4, itemId5, itemTblidx5, itemId6, itemTblidx6, itemId7, itemTblidx7, itemId8, itemTblidx8, itemId9, itemTblidx9, itemId10, itemTblidx10, itemId11, itemTblidx11, itemId12, itemTblidx12, bHasIssues, issueReason) -> None: ...


GetAuditLogRepository = lambda : CAuditLogRepository.GetInstance()
g_pAuditLogRepository = GetAuditLogRepository()

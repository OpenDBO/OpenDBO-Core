# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Repository/MailRepository.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/QueryServer/Repository/MailRepository.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSingleton import *  # noqa: F403 (it is fine)
from DatabaseEnv import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)

CPlayerCache = object  # forward declaration (python: "what is a forward declaration")

class CMailRepository(CNtlSingleton<CMailRepository>):

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __del__(self):
        pass

    # public:  (we are all consenting adults here)

    def DeleteMailByChar(self, charId) -> None: ...

    def InsertItemMail(self, charId, bySenderType, byMailType, textSize, wszText, itemId, createTime, endTime, remainDay, year, month, day, hour, minute, second) -> None: ...
    def InsertZennyMail(self, charId, bySenderType, byMailType, textSize, wszText, dwZenny, createTime, endTime, remainDay, year, month, day, hour, minute, second) -> None: ...
    def InsertBasicMail(self, charId, bySenderType, byMailType, textSize, wszText, wszFromName, createTime, endTime, remainDay, year, month, day, hour, minute, second) -> None: ...

    def LoadMailboxAsync(self, pCache, charId, handle, hObject) -> None: ...
    def LoadMailDetailAsync(self, pCache, charId, handle, hObject) -> None: ...
    def ReloadMailboxAsync(self, pCache, charId, handle, bIsSchedule) -> None: ...

    def InsertTargetedMail(self, targetCharId, bySenderType, byMailType, byTextSize, text, zenny, itemId, targetNameUtf8, wszFromName, remainDay, year, month, day, hour, minute, second) -> None: ...

    def UpdateReadFlag(self, mailId) -> None: ...
    def UpdateAcceptFlag(self, mailId) -> None: ...
    def UpdateLockFlag(self, bIsLock, mailId) -> None: ...
    def DeleteMailById(self, mailId) -> None: ...

    def GetFromNameById(self, mailId) -> "smart_ptr<QueryResult>": ...
    def UpdateReturnToSender(self, newCharId, fromNameUtf8, wszNewFromName, mailId) -> None: ...

    def UpdateFromNameByOldName(self, wszNewName, wszOldName) -> None: ...
    def UpdateTargetNameByOldName(self, wszNewName, wszOldName) -> None: ...


GetMailRepository = lambda : CMailRepository.GetInstance()
g_pMailRepository = GetMailRepository()

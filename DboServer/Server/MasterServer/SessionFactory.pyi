# -*- coding: utf-8 -*-
"""
DboServer/Server/MasterServer/SessionFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/MasterServer/SessionFactory.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSessionFactory import *  # noqa: F403 (it is fine)
from AuthSession import *  # noqa: F403 (it is fine)
from CharSession import *  # noqa: F403 (it is fine)
from ChatSession import *  # noqa: F403 (it is fine)
from GameSession import *  # noqa: F403 (it is fine)
from WebSession import *  # noqa: F403 (it is fine)


class CMasterSessionFactory(CNtlSessionFactory):
    # public:  (we are all consenting adults here)

    def CreateSession(self, sessionType) -> "CNtlSession":
        pSession = None
        match sessionType:
            case SESSION_SERVER_CON_AUTH_TO_MASTER:
                pSession = CAuthServerPassiveSession
            case SESSION_SERVER_CON_CHAR_TO_MASTER:
                pSession = CCharServerPassiveSession
            case SESSION_SERVER_CON_CHAT_TO_MASTER:
                pSession = CChatServerPassiveSession
            case SESSION_SERVER_CON_GAME_TO_MASTER:
                pSession = CGameServerPassiveSession
            case SESSION_SERVER_CON_WEB:
                pSession = CWebSession

            case _:
                break

        return pSession

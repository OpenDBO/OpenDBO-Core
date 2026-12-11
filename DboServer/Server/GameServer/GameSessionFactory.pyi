# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/GameSessionFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/GameSessionFactory.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSessionFactory import *  # noqa: F403 (it is fine)
from ClientSession import *  # noqa: F403 (it is fine)
from ChatServerSession import *  # noqa: F403 (it is fine)
from MasterServerSession import *  # noqa: F403 (it is fine)
from QueryServerSession import *  # noqa: F403 (it is fine)


class CGameSessionFactory(CNtlSessionFactory):
    # public:  (we are all consenting adults here)

    def CreateSession(self, sessionType) -> "CNtlSession":
        pSession = None
        match sessionType:
            case SESSION_CLIENT:
                pSession = CClientSession
            break
            case SESSION_SERVER_CON_CHAT:
                pSession = CChatServerSession
            break
            case SESSION_SERVER_CON_QUERY_GAME:
                pSession = CQueryServerSession
            break
            case SESSION_SERVER_CON_GAME_TO_MASTER:
                pSession = CMasterServerSession
            break

            case _:
                break

        return pSession

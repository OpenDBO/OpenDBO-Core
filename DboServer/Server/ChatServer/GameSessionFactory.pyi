# -*- coding: utf-8 -*-
"""
DboServer/Server/ChatServer/GameSessionFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/ChatServer/GameSessionFactory.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSession import *  # noqa: F403 (it is fine)
from NtlSessionFactory import *  # noqa: F403 (it is fine)
from ClientSession import *  # noqa: F403 (it is fine)
from ServerPassiveSession import *  # noqa: F403 (it is fine)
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
            case SESSION_SERVER_PASSIVE:
                pSession = CServerPassiveSession
            break
            case SESSION_SERVER_CON_QUERY_CHAT:
                pSession = CQueryServerSession
            break
            case SESSION_SERVER_CON_CHAT_TO_MASTER:
                pSession = CMasterServerSession
            break

            case _:
                break

        return pSession

# -*- coding: utf-8 -*-
"""
DboServer/Server/CharServer/GameSessionFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/CharServer/GameSessionFactory.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSessionFactory import *  # noqa: F403 (it is fine)
from ClientSession import *  # noqa: F403 (it is fine)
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

            case SESSION_SERVER_CON_CHAR_TO_MASTER:
                pSession = CMasterServerSession
            break

            case SESSION_SERVER_CON_QUERY_CHAR:
                pSession = CQueryServerSession
            break


            case _:
                break

        return pSession

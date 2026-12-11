# -*- coding: utf-8 -*-
"""
DboServer/Server/AuthServer/SessionFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/AuthServer/SessionFactory.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSessionFactory import *  # noqa: F403 (it is fine)
from ClientSession import *  # noqa: F403 (it is fine)
from MasterServerSession import *  # noqa: F403 (it is fine)

class CAuthSessionFactory(CNtlSessionFactory):
    # public:  (we are all consenting adults here)

    def CreateSession(self, sessionType) -> "CNtlSession":
        pSession = None
        match sessionType:
            case SESSION_CLIENT:
                pSession = CClientSession
            break

            case SESSION_SERVER_CON_AUTH_TO_MASTER:
                pSession = CMasterServerSession
            break

            case _:
                break

        return pSession

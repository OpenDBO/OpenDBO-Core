# -*- coding: utf-8 -*-
"""
NtlLib/Server/Database/CreateInterface.py

Python module, lovingly hand-ported from `NtlLib/Server/Database/CreateInterface.cpp` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from stdio import *  # noqa: F403 (it is fine)
from DatabaseEnv import *  # noqa: F403 (it is fine)
from NtlLog import *  # noqa: F403 (it is fine)

from MySQLDatabase import *  # noqa: F403 (it is fine)

# #if defined(ENABLE_DATABASE_POSTGRES)  (preprocessor? i barely know her)
from PostgresDatabase import *  # noqa: F403 (it is fine)
# #endif

# #if defined(ENABLE_DATABASE_SQLITE)
from SQLiteDatabase import *  # noqa: F403 (it is fine)
# #endif

def CreateDatabaseInterface(self, uType) -> "Database":
    match uType:
        case 1:  # MYSQL
            return MySQLDatabase()
        break

        # #if defined(ENABLE_DATABASE_POSTGRES)
        case 2:  # POSTGRES
            return PostgresDatabase()
        break
        # #endif

        # #if defined(ENABLE_DATABASE_SQLITE)
        case 3:  # SQLITE
            return SQLiteDatabase()
        break
        # #endif

    ERR_LOG(LOG_SYSTEM,"You have attempted to connect to a database that is unsupported or nonexistant.\nCheck your config and try again.")
    abort()
    #return NULL;

# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/NeighborServerInfoManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/QueryServer/NeighborServerInfoManager.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_NEIGHBORSERVERINFOMANAGER_MANAGER__  (preprocessor? i barely know her)
__SERVER_NEIGHBORSERVERINFOMANAGER_MANAGER__ = True


from NtlSingleton import *  # noqa: F403 (it is fine)
from NtlCSArchitecture import *  # noqa: F403 (it is fine)


class CNeighborServerInfoManager(CNtlSingleton<CNeighborServerInfoManager>):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    #	list<sDBO_SERVER_INFO *> m_listCharacterServerInfo;


GetServerInfoManager = lambda : CNeighborServerInfoManager.GetInstance()
g_pServerInfoManager = GetServerInfoManager()

# #endif

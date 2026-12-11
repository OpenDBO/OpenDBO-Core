# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ServerNaviLog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ServerNaviLog.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DBOG_SERVER_NAVI_LOG_H__  (preprocessor? i barely know her)
__DBOG_SERVER_NAVI_LOG_H__ = True

from NtlNavi import *  # noqa: F403 (it is fine)

class CServerNaviLog(INtlNaviLog):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self) -> "bool": ...

    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def Log(self, pLog, *args) -> None: ...


# #endif

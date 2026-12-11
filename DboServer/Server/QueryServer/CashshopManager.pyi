# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/CashshopManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/QueryServer/CashshopManager.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __CASHSHOP_MANAGER_H__  (preprocessor? i barely know her)
__CASHSHOP_MANAGER_H__ = True

from NtlSingleton import *  # noqa: F403 (it is fine)
from HLSItemTable import *  # noqa: F403 (it is fine)
from NtlMutex import *  # noqa: F403 (it is fine)

class CCashshopManager(CNtlSingleton<CCashshopManager>):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...


    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    # called from multiple QueryServer IOCP worker threads (cash shop
    # purchases, mail, slot-machine draws); ++m_qwLastProductId is not
    # atomic on its own, so concurrent callers can hand out the same id,
    # which then collides on the cashshop_storage primary key
    def AcquireProductId(self) -> "QWORD": ...

    # private:  (we are all consenting adults here)

    self.m_mutex: "CNtlMutex" = None

    self.m_qwLastProductId: "QWORD" = None


GetCashshopManager = lambda : CCashshopManager.GetInstance()
g_pCashshopManager = GetCashshopManager()

# #endif

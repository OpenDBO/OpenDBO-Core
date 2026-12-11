# -*- coding: utf-8 -*-
"""
NtlLib/Server/Database/DatabaseEnv.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/Database/DatabaseEnv.h` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef DATABASEENV_H  (preprocessor? i barely know her)
DATABASEENV_H = True

#! Our own includes.
from Field import *  # noqa: F403 (it is fine)
from Database import *  # noqa: F403 (it is fine)
from QueryResult import *  # noqa: F403 (it is fine)
from AsyncQuery import *  # noqa: F403 (it is fine)
from QueryBuffer import *  # noqa: F403 (it is fine)


db_char: "Database" = None
GetCharDB = (*db_char)

db_acc: "Database" = None
GetAccDB = (*db_acc)

db_log: "Database" = None
GetLogDB = (*db_log)


# template<class T>  (duck typing has entered the chat)
class smart_ptr:
    # public:  (we are all consenting adults here)
    self_type = smart_ptr<T>

    def __init__(self, true):
        pass  # TODO(snake): port the rest of this

    def __init__(self, m_ptr):
        sp.m_owner = False

    def __del__(self):
        if m_ptr and m_owner:
            del m_ptr
    self.operator = (T* p)
        m_ptr = p
        m_owner = True
        return *self
    self.operator = (const self_type& sp)
        m_ptr = sp.m_ptr
        sp.m_owner = False
        m_owner = True
    const T* operator . () const
        return m_ptr

    T* operator . ()
        return m_ptr

    def __operator__2a__(self) -> "T":
        return *m_ptr
    def __operator__2a__(self) -> "T":
        return *m_ptr
    operator T* ()
        return m_ptr
    operator const T* () const
        return m_ptr
    operator bool() const
        return m_ptr != None

    # private:  (we are all consenting adults here)
    self.m_owner: "bool" = None
    self.m_ptr: "T" = None



# #endif

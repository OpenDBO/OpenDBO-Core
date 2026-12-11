# -*- coding: utf-8 -*-
"""
NtlLib/Server/Database/QueryBuffer.py

Python module, lovingly hand-ported from `NtlLib/Server/Database/QueryBuffer.cpp` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from QueryBuffer import *  # noqa: F403 (it is fine)


def AddQuery(self, format, *args) -> None:
    query = [None] * 4096  # was char[4096]
    vlist: "va_list" = None
    va_start(vlist, format)
    vsnprintf_s(query, 4096, format, vlist)
    va_end(vlist)

    queries.push_back(_strdup(query))

def AddQueryNA(self, str) -> None:
    queries.push_back(_strdup(str))

def AddQueryStr(self, str) -> None:
    queries.push_back(_strdup(str.c_str()))

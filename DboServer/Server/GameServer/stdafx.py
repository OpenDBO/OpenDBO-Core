# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/stdafx.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/stdafx.cpp` (9 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# stdafx.cpp : source file that includes just the standard includes
# SampleServer.pch will be the pre-compiled header
# stdafx.obj will contain the pre-compiled type information

from stdafx import *  # noqa: F403 (it is fine)

# TODO: reference any additional headers you need in STDAFX.H
# and not in this file

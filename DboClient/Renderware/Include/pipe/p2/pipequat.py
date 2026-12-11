# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/pipe/p2/pipequat.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/pipe/p2/pipequat.c` (5 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# effectively defines the interface the pipeline exposes to .ASM modules

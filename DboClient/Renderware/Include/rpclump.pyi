# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpclump.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpclump.h` (9 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# librw compatibility header for rpclump.h

# #ifndef RPCLUMP_H  (preprocessor? i barely know her)
RPCLUMP_H = True

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

# #endif // RPCLUMP_H

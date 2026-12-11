# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/precomp_ntlcore.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/precomp_ntlcore.h` (7 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __PRECOMP_NTLCORE_H__  (preprocessor? i barely know her)
__PRECOMP_NTLCORE_H__ = True

from precomp_ntlplatform import *  # noqa: F403 (it is fine)

# #endif

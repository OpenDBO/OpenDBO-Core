# -*- coding: utf-8 -*-
"""
DboClient/Client/precomp_dboclient.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/precomp_dboclient.h` (8 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __PRECOMP_DBOCLIENT_H__  (preprocessor? i barely know her)
__PRECOMP_DBOCLIENT_H__ = True

from NtlSharedCommon import *  # noqa: F403 (it is fine)
from precomp_ntlplatform import *  # noqa: F403 (it is fine)


# #endif

# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/precomp_ntlsimulation.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/precomp_ntlsimulation.h` (12 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __PRECOMP_NTLSIMULATION_H__  (preprocessor? i barely know her)
__PRECOMP_NTLSIMULATION_H__ = True

from NtlSharedCommon import *  # noqa: F403 (it is fine)
from precomp_ntlplatform import *  # noqa: F403 (it is fine)

#core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# #endif

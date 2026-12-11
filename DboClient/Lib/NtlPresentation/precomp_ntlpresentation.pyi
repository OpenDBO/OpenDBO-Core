# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/precomp_ntlpresentation.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/precomp_ntlpresentation.h` (8 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __PRECOMP_NTLPRESENTATION_H__  (preprocessor? i barely know her)
__PRECOMP_NTLPRESENTATION_H__ = True

from NtlSharedCommon import *  # noqa: F403 (it is fine)
from precomp_ntlplatform import *  # noqa: F403 (it is fine)

# #endif

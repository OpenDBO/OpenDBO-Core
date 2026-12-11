# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlCharTitle.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlCharTitle.h` (14 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


#-----------------------------------------------------------------------------------
# CHARACTER TITLE 2.12.2014
#-----------------------------------------------------------------------------------
NTL_MAX_CHAR_TITLE_EFFECT = 3
NTL_MAX_CHAR_TITLE_FLAG_COUNT = 8
NTL_MAX_CHAR_TITLE_COUNT_IN_FLAG = 64
NTL_MAX_CHAR_TITLE_COUNT = 1

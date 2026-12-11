# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/TestBed_Interface/CountingOutputStream.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/TestBed_Interface/CountingOutputStream.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef COUNTING_OUTPUT_STREAM  (preprocessor? i barely know her)
COUNTING_OUTPUT_STREAM = True

from i_pathengine import *  # noqa: F403 (it is fine)

class cCountingOutputStream(iOutputStream):
    # public:  (we are all consenting adults here)

    def __init__(self):
        m_size = 0

    self.m_size: "tUnsigned32" = None

    def put(self, data, data_size) -> None:
        m_size += data_size

# #endif

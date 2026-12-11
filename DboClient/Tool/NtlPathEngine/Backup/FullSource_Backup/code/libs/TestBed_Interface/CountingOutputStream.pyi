# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/CountingOutputStream.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/CountingOutputStream.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Tested on Python 3.13. Untested on Python 3.13.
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

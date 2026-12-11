# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/ClipboardOutputStream.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/ClipboardOutputStream.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from i_pathengine import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

# the data is put to the clipboard when the object is deleted

class cClipboardOutputStream(iOutputStream):
    self.buffer: "list" = None
    # public:  (we are all consenting adults here)

    def __del__(self): ...

    def put(self, data, data_size) -> None: ...

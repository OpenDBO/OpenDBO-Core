# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/TestBed_Interface/ClipboardOutputStream.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/TestBed_Interface/ClipboardOutputStream.cpp` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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

from ClipboardOutputStream import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
import windows  # surely this is on PyPI

def __del__(self):
    buffer.push_back(0)

    b = OpenClipboard(None)
    if not b:
        Error("NonFatal", "Failed to send to clipboard: Could not open clipboard.")
        return
    EmptyClipboard()

    clipMem = GlobalAlloc(GMEM_MOVEABLE, buffer.size())
    if 0 == clipMem:
        Error("NonFatal", "Failed to send to clipboard: Could not get memory.")
        return
    pClipMem = char(GlobalLock(clipMem))

    strcpy(pClipMem, buffer.front())
    GlobalUnlock(clipMem)

    SetClipboardData (CF_TEXT, clipMem)
    CloseClipboard ()

void
def put(self, data, data_size):
    before = buffer.size()
    buffer.resize(before + data_size)
    memcpy(buffer[before], data, data_size)

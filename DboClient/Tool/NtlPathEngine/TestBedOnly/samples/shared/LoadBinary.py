# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/shared/LoadBinary.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/shared/LoadBinary.cpp` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from loadbinary import *  # noqa: F403 (it is fine)
from error import *  # noqa: F403 (it is fine)
import stdio  # surely this is on PyPI

void
def LoadBinary(fileName, buffer):
    buffer.clear()

    fp = fopen(fileName, "rb")
    if not fp:
        Error("NonFatal", "loadBinary: Failed to open file. Returning an empty buffer.", 0)
        return

    fseek(fp, 0, SEEK_END)
    size = ftell(fp)
    fseek(fp, 0, SEEK_SET)

    buffer.resize(size)
    fread(buffer.front(), 1, size, fp)
    fclose(fp)

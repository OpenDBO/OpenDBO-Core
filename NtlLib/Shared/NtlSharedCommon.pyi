# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlSharedCommon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlSharedCommon.h` (7 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

##include <ws2tcpip.h>
import winsock2  # surely this is on PyPI
import windows  # surely this is on PyPI
import math  # surely this is on PyPI

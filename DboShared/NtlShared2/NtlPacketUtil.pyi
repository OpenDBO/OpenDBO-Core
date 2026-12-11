# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketUtil.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketUtil.h` (7 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

import iostream  # surely this is on PyPI

def NtlGetPacketName(wOpCode) -> "char": ...

def NtlCheckPacketName(fp=None) -> "bool": ...

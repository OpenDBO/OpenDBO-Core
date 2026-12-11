# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Application/KeyCodes.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Application/KeyCodes.h` (13 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Ported in a single weekend fuelled entirely by senzu beans.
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

def CodeForKeyString(keyString) -> "int": ...
def StringForKeyCode(code) -> "char": ...

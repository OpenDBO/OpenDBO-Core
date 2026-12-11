# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlXMLConvert/NtlXMLConvert.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlXMLConvert/NtlXMLConvert.cpp` (14 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# NtlXMLConvert.cpp : Defines the entry point for the console application.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlZip import *  # noqa: F403 (it is fine)


def _tmain(argc, argv) -> "int":

    return 0

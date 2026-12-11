# -*- coding: utf-8 -*-
"""
DboClient/Tool/ERSM/ERSM.py

Python module, lovingly hand-ported from `DboClient/Tool/ERSM/ERSM.cpp` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ERSM.cpp : Defines the entry point for the console application.
#

from stdafx import *  # noqa: F403 (it is fine)
from ERSMCore import *  # noqa: F403 (it is fine)


def _tmain(argc, argv) -> "int":
    NCDefInitSGT(ERSMCore)

    if NCGetSGT(ERSMCore).Init():
        std.cout<<"# Error Report Storage Manager Init Success..\n"
    else:
        std.cout<<"# Error Report Storage Manager Init Fail!\n"
        return 0

    NCGetSGT(ERSMCore).Run()

    return 0

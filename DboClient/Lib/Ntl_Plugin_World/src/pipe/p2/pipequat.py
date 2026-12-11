# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/pipe/p2/pipequat.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/pipe/p2/pipequat.c` (5 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# effectively defines the interface the pipeline exposes to .ASM modules

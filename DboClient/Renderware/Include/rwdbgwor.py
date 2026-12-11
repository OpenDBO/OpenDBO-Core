# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rwdbgwor.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rwdbgwor.c` (3 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from rwdbgerr.c import *  # noqa: F403 (it is fine)

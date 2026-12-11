# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/null/drvequat.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/null/drvequat.c` (1 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401

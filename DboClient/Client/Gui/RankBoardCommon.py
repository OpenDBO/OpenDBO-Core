# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/RankBoardCommon.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/RankBoardCommon.cpp` (2 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from RankBoardCommon import *  # noqa: F403 (it is fine)

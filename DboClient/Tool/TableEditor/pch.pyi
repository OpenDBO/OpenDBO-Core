# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/pch.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TableEditor/pch.h` (14 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pch.h: This is a precompiled header file.
# Files listed below are compiled only once, improving build performance for future builds.
# This also affects IntelliSense performance, including code completion and many code browsing features.
# However, files listed here are ALL re-compiled if any one of them is updated between builds.
# Do not add files here that you will be updating frequently as this negates the performance advantage.

# #ifndef PCH_H  (preprocessor? i barely know her)
PCH_H = True

# add headers that you want to pre-compile here
from framework import *  # noqa: F403 (it is fine)

# #endif //PCH_H

# -*- coding: utf-8 -*-
"""
DboClient/Tool/AutoPatchTool/stdafx.py

Python module, lovingly hand-ported from `DboClient/Tool/AutoPatchTool/stdafx.cpp` (8 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# stdafx.cpp : source file that includes just the standard includes
# AutoPatchTool.pch will be the pre-compiled header
# stdafx.obj will contain the pre-compiled type information

from stdafx import *  # noqa: F403 (it is fine)

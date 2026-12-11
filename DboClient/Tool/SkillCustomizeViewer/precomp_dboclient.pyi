# -*- coding: utf-8 -*-
"""
DboClient/Tool/SkillCustomizeViewer/precomp_dboclient.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/SkillCustomizeViewer/precomp_dboclient.h` (6 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# The viewer compiles the client's Client\Gui\SkillCustomizeParser.cpp, which includes the client's
# precompiled header first. This stands in for it (SCVIEWER_MODE is defined by the project).
# pragma once: Python only imports a module once, so this is now a feature

from precomp_scviewer import *  # noqa: F403 (it is fine)

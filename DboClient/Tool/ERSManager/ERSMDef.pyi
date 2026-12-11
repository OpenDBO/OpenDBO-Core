# -*- coding: utf-8 -*-
"""
DboClient/Tool/ERSManager/ERSMDef.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ERSManager/ERSMDef.h` (6 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

CONFIG_FILE_NAME = "ERSMConfig.xml"

RCAST = lambda class: reinterpret_cast<class>

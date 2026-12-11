# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/targetver.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TableEditor/targetver.h` (9 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# Including SDKDDKVer.h defines the highest available Windows platform.

# If you wish to build your application for a previous Windows platform, include WinSDKVer.h and
# set the _WIN32_WINNT macro to the platform you wish to support before including SDKDDKVer.h.

import sdkddkver  # surely this is on PyPI

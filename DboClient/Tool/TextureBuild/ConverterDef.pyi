# -*- coding: utf-8 -*-
"""
DboClient/Tool/TextureBuild/ConverterDef.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TextureBuild/ConverterDef.h` (6 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

import windows  # surely this is on PyPI
import stdlib  # surely this is on PyPI

RELEASE = lambda p: if p.Release(); p = None;

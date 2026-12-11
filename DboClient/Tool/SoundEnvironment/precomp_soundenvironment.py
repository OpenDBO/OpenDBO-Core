# -*- coding: utf-8 -*-
"""
DboClient/Tool/SoundEnvironment/precomp_soundenvironment.py

Python module, lovingly hand-ported from `DboClient/Tool/SoundEnvironment/precomp_soundenvironment.cpp` (4 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# precomp_soundenvironment.cpp : the source file of the standard includes only

from precomp_soundenvironment import *  # noqa: F403 (it is fine)

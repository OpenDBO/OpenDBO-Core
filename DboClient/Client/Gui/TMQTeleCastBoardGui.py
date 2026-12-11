# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TMQTeleCastBoardGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/TMQTeleCastBoardGui.cpp` (2 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from TMQTeleCastBoardGui import *  # noqa: F403 (it is fine)

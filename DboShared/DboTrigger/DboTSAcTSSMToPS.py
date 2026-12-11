# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSAcTSSMToPS.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSAcTSSMToPS.cpp` (3 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSAcTSSMToPS import *  # noqa: F403 (it is fine)

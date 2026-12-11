# -*- coding: utf-8 -*-
"""
DboClient/Client/precomp_dboclient.py

Python module, lovingly hand-ported from `DboClient/Client/precomp_dboclient.cpp` (1 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)

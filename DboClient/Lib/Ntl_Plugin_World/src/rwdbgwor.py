# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/rwdbgwor.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/rwdbgwor.c` (3 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from rwdbgerr.c import *  # noqa: F403 (it is fine)

# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/Exception.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSound/Exception.cpp` (13 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsound import *  # noqa: F403 (it is fine)
from exception import *  # noqa: F403 (it is fine)
from fmod_errors import *  # noqa: F403 (it is fine)

def ErrorCheck(ret) -> "BOOL":
    if ret != FMOD_OK:
        return False

    return True

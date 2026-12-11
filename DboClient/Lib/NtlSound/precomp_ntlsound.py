# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/precomp_ntlsound.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSound/precomp_ntlsound.cpp` (1 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsound import *  # noqa: F403 (it is fine)

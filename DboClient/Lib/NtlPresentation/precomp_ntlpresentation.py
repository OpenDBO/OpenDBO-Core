# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/precomp_ntlpresentation.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/precomp_ntlpresentation.cpp` (1 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

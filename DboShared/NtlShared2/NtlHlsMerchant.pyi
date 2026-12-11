# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlHlsMerchant.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlHlsMerchant.h` (16 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


class eHLS_MERCHANT_DATA_TYPE(IntEnum):
    HLS_MERCHANT_DATA_TYPE_HLS_ITEM_DATA = 0
    HLS_MERCHANT_DATA_TYPE_HLS_WAGUWAGU_MACHINE_DATA = auto()
    HLS_MERCHANT_DATA_TYPE_HLS_EVENT_MACHINE_DATA = auto()

    HLS_MERCHANT_DATA_TYPE_COUNT = auto()
    HLS_MERCHANT_DATA_TYPE_FIRST = HLS_MERCHANT_DATA_TYPE_HLS_ITEM_DATA
    HLS_MERCHANT_DATA_TYPE_LAST = HLS_MERCHANT_DATA_TYPE_COUNT - 1

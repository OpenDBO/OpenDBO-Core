# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Expat/config.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Expat/config.h` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ================================================================
# Copyright 2000, Clark Cooper
# All rights reserved.
#
# This is free software. You are permitted to copy, distribute, or modify
# it under the terms of the MIT/X license (contained in the COPYING file
# with this distribution.)
#
#

# #ifndef WINCONFIG_H  (preprocessor? i barely know her)
WINCONFIG_H = True

import memory  # surely this is on PyPI
import string  # surely this is on PyPI

XML_NS = 1
XML_DTD = 1
XML_BYTE_ORDER = 12
XML_CONTEXT_BYTES = 1024

# #endif /* ndef WINCONFIG_H */

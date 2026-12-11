# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtfsyst/fsystapi.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtfsyst/fsystapi.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# fsystapi.h :
#
# This header is exclusively for generation of the rtfsyst.h API header
# using the inline tool.

# RWPUBLIC

# #ifndef RTFS_H  (preprocessor? i barely know her)
RTFS_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================

from rtfsyst import *  # noqa: F403 (it is fine)
from rtfsmgr import *  # noqa: F403 (it is fine)

from fsystplatform import *  # noqa: F403 (it is fine)

# #endif /* RTFS_H */

# RWPUBLICEND

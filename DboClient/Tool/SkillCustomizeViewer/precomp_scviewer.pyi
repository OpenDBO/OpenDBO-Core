# -*- coding: utf-8 -*-
"""
DboClient/Tool/SkillCustomizeViewer/precomp_scviewer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/SkillCustomizeViewer/precomp_scviewer.h` (7 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __PRECOMP_GUIDEVTOOL_H__  (preprocessor? i barely know her)
__PRECOMP_GUIDEVTOOL_H__ = True

from precomp_ntlplatform import *  # noqa: F403 (it is fine)

# #endif

# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/guicore_precomp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/guicore_precomp.h` (15 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUICORE_PRECOMP_H__  (preprocessor? i barely know her)
__GUICORE_PRECOMP_H__ = True

#: gui core
from callback_widget import *  # noqa: F403 (it is fine)
from eventlistener_win32 import *  # noqa: F403 (it is fine)
from eventtimer import *  # noqa: F403 (it is fine)
from inputdevice import *  # noqa: F403 (it is fine)
from key import *  # noqa: F403 (it is fine)
from mouse import *  # noqa: F403 (it is fine)
from position import *  # noqa: F403 (it is fine)
from rectangle import *  # noqa: F403 (it is fine)

# #endif

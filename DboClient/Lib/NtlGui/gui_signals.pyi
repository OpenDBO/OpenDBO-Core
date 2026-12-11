# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_signals.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_signals.h` (16 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_SIGNALS_H__  (preprocessor? i barely know her)
__GUI_SIGNALS_H__ = True

from gui_slot import *  # noqa: F403 (it is fine)
from gui_signalv0 import *  # noqa: F403 (it is fine)
from gui_signalv1 import *  # noqa: F403 (it is fine)
from gui_signalv2 import *  # noqa: F403 (it is fine)
from gui_signalv3 import *  # noqa: F403 (it is fine)
from gui_signalv4 import *  # noqa: F403 (it is fine)
from gui_signalv5 import *  # noqa: F403 (it is fine)
from gui_slotbufferv0 import *  # noqa: F403 (it is fine)
from gui_slotbufferv1 import *  # noqa: F403 (it is fine)
from gui_slot_container import *  # noqa: F403 (it is fine)

# #endif

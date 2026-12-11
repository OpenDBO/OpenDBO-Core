# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_slots.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_slots.h` (15 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_SLOTS_H__  (preprocessor? i barely know her)
__GUI_SLOTS_H__ = True

from gui_slot import *  # noqa: F403 (it is fine)
from gui_slotv0 import *  # noqa: F403 (it is fine)
from gui_slotv1 import *  # noqa: F403 (it is fine)
from gui_slotv2 import *  # noqa: F403 (it is fine)
from gui_slotv3 import *  # noqa: F403 (it is fine)
from gui_slotv4 import *  # noqa: F403 (it is fine)
from gui_slotv5 import *  # noqa: F403 (it is fine)
from gui_slot_container import *  # noqa: F403 (it is fine)
from gui_slot_generic import *  # noqa: F403 (it is fine)

# #endif

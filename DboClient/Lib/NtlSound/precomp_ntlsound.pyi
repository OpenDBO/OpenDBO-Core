# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/precomp_ntlsound.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSound/precomp_ntlsound.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __PRECOMP_NTLSOUND_H__  (preprocessor? i barely know her)
__PRECOMP_NTLSOUND_H__ = True

import windows  # surely this is on PyPI
import windowsx  # surely this is on PyPI
import tchar  # surely this is on PyPI

# standard
import stdio  # surely this is on PyPI
import iostream  # surely this is on PyPI
import time  # surely this is on PyPI
import cstring  # surely this is on PyPI
import cstdlib  # surely this is on PyPI
import cctype  # surely this is on PyPI
import fcntl  # surely this is on PyPI
import io  # surely this is on PyPI
import assert  # surely this is on PyPI
import mmsystem  # surely this is on PyPI

# stl
import string  # surely this is on PyPI
import map  # surely this is on PyPI
import list  # surely this is on PyPI
import vector  # surely this is on PyPI
import deque  # surely this is on PyPI

# sound
from fmod.fmod import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSoundDefines import *  # noqa: F403 (it is fine)
from NtlSoundMessage import *  # noqa: F403 (it is fine)
from NtlSoundLogic import *  # noqa: F403 (it is fine)

# #pragma warning(disable:4346)
# #pragma warning(disable:4183)
# #pragma warning(disable:4267)
# #pragma warning(disable:4786)

# #endif

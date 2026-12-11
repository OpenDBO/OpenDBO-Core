# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlFlasher/precomp_ntlflasher.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlFlasher/precomp_ntlflasher.h` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __PRECOMP_NTLFLASHER_H__  (preprocessor? i barely know her)
__PRECOMP_NTLFLASHER_H__ = True

# window
import windows  # surely this is on PyPI
import windowsx  # surely this is on PyPI
import winuser  # surely this is on PyPI
import tchar  # surely this is on PyPI
import process  # surely this is on PyPI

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
import zmouse  # surely this is on PyPI

# stl
import string  # surely this is on PyPI
import map  # surely this is on PyPI
import list  # surely this is on PyPI
import vector  # surely this is on PyPI
import deque  # surely this is on PyPI

# renderware
import rwcore  # surely this is on PyPI
import rwplcore  # surely this is on PyPI


import rpworld  # surely this is on PyPI
import rpusrdat  # surely this is on PyPI
import rphanim  # surely this is on PyPI
import rpskin  # surely this is on PyPI
import rpmatfx  # surely this is on PyPI
import rphanim  # surely this is on PyPI
import rpprtstd  # surely this is on PyPI
import rpprtadv  # surely this is on PyPI
import rpuvanim  # surely this is on PyPI
import rpusrdat  # surely this is on PyPI
import rptoon  # surely this is on PyPI
import rpcollis  # surely this is on PyPI
import rpid  # surely this is on PyPI

import rtanim  # surely this is on PyPI
import rtfsyst  # surely this is on PyPI
import rtanim  # surely this is on PyPI
import rtquat  # surely this is on PyPI
import rtpick  # surely this is on PyPI
import rtray  # surely this is on PyPI
import rtdict  # surely this is on PyPI
import rtslerp  # surely this is on PyPI
import rtimport  # surely this is on PyPI
import rtintsec  # surely this is on PyPI
import rtpng  # surely this is on PyPI
import rtbmp  # surely this is on PyPI
import rtcharse  # surely this is on PyPI

# direct-x
import dinput  # surely this is on PyPI
import d3d9  # surely this is on PyPI
import direct  # surely this is on PyPI
import d3dx9math  # surely this is on PyPI

# #endif

# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/precomp_ntlplatform.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/precomp_ntlplatform.h` (79 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __PRECOMP_NTLPLATFORM_H__  (preprocessor? i barely know her)
__PRECOMP_NTLPLATFORM_H__ = True

# window
import winsock2  # surely this is on PyPI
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
import rppvs  # surely this is on PyPI
import rpltmap  # surely this is on PyPI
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

# #pragma warning(disable:4346)
# #pragma warning(disable:4183)
# #pragma warning(disable:4267)
# #pragma warning(disable:4786)

# #endif

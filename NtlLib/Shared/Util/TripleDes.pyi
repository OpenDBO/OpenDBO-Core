# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/TripleDes.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/TripleDes.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from Cipher import *  # noqa: F403 (it is fine)
#
# FIPS-46-3 compliant 3DES implementation
#
# Copyright (C) 2001-2003  Christophe Devine
#
# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 2 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program; if not, write to the Free Software
# Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA  02111-1307  USA

# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    esk = [None] * 96  # was uint32[96]
    /* Triple-DES encryption subkeys */
    dsk = [None] * 96  # was uint32[96]
    /* Triple-DES decryption subkeys */

class CTripleDes:
    super().__init__()  # was a C++ initializer list: public CCipher
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def SetKey(self, cipherKey, cipherKeyLength) -> "int": ...
    def Encrypt(self, originalData, originalDataLength, encData, encDataSize) -> "int": ...
    def Decrypt(self, originalData, originalDataLength, decData, decDataSize) -> "int": ...
    def ReleaseCipher(self) -> None:
        return

    # private:  (we are all consenting adults here)
    self.m_ctx: "des3_context" = None
    def CryptByBlock(self, SK, originalData, outputData) -> None: ...

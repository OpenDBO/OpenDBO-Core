# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlRandomSheet.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlRandomSheet.cpp` (184 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NtlRandomSheet import *  # noqa: F403 (it is fine)
from stdio import *  # noqa: F403 (it is fine)

MAKEQWORD = lambda l, h: ((((l)) | (((h))) << 32))

# 
def __init__(self):
    state = 0x91AB248980AC1937
    GenerateSeeds()
# 
def __init__(self, seed):
    state = seed
    GenerateSeeds()
# 
def __del__(self):
    pass  # TODO(snake): port the rest of this
# 
def GetSheet(self, sheetid) -> "uint64_t":
    return table[sheetid]
# 
def GenerateSeeds(self) -> None:
    pass  # TODO(snake): port the rest of this
    # uint64_t n = 0, j = 0, nSheetNo = 0;
    # uint64_t bit, msk;
    #
    # for (j = 0; j < SHEET_SIZE; j++)
    # {
    # for (n = 0; n < TABLE_SIZE; n++)
    # {
    # nSheetNo = (j * TABLE_SIZE) + n;
    #
    # table[nSheetNo] = GenerateSimple();
    # }
    #
    # n = 3;
    # msk = -((long long)1);
    # bit = ((long long)0x8000000000000000);
    # while (bit && n < TABLE_SIZE)
    # {
    # nSheetNo = (j * TABLE_SIZE) + n;
    #
    # table[nSheetNo] = bit | msk & table[nSheetNo];
    #
    # msk >>= 1;
    # bit >>= 1;
    # n += 7;
    # }
    # }
# 
def GenerateSimple(self) -> "uint64_t":
    temp: "uint64_t" = None
    uint64_t value1, n
    temp = state

    for n in range(0, 64):
        value1 = ((temp >> 7) ^ ((temp >> 5) ^ (temp >> 3) ^ (temp >> 2) ^ (temp >> 1) ^ temp)) & 1
        temp = value1 | ((temp << 63) | (temp >> 1)) & 0xFFFFFFFFFFFFFFFE

    state = temp
    return state

    #
    # //====== Reversed step by step ======
    # uint32_t a1,a2,b1,b2,c1,c2,n;
    # a1 = LODWORD(state);
    # a2 = HIDWORD(state);
    #
    # for (n=0; n < 64; n++)
    # {
    # b1 = a1;
    # b2 = a2;
    #
    # b1 = LODWORD(MAKEQWORD(b1,b2)>>2);
    # b2 = b2 >> 2;
    # b1 = b1 ^ a1;
    # b2 = b2 ^ a2;
    #
    # b1 = LODWORD(MAKEQWORD(b1,b2)>>3);
    # b2 = b2 >> 3;
    # c1 = a1;
    # c2 = a2;
    # c1 = LODWORD(MAKEQWORD(c1,c2)>>1);
    # c2 = c2 >> 1;
    # b1 = b1 ^ c1 ^ a1;
    # b2 = b2 ^ c2 ^ a2;
    #
    # b1 = LODWORD(MAKEQWORD(b1,b2)>>1);
    # b2 = b2 >> 1;
    # b1 = b1 ^ a1;
    # b2 = b2 ^ a2;
    #
    # b1 = LODWORD(MAKEQWORD(b1,b2)>>1);
    # a2 = b1;
    # a2 = a2 ^ c1 ^ a1;
    # a1 = a1 << 31;
    # b2 = 0;
    # a2 = a2 & 0x00000001;
    # b2 = b2 | c1;
    # a1 = a1 | c2;
    # b1 = 0;
    # a2 = a2 ^ b2;
    # b1 = b1 ^ a1;
    # a1 = a2;
    # a2 = b1;
    # }
    # state = MAKEQWORD(a1,a2);
    # return state;



def __init__(self):
    state = 0x91AB248980B109E8
    GenerateSeeds()
# 
def __init__(self, seed):
    state = seed
    GenerateSeeds()
# 
def __del__(self):
    pass  # TODO(snake): port the rest of this
# 
def GetValue(self, position) -> "uint64_t":
    return table[position]
# 
def GenerateSeeds(self) -> None:
    n: "uint64_t" = None
    uint64_t msk2, bit2

        for n in range(0, TABLE_SIZE):
            table[n] = GenerateSimple()

        n = 3
        msk2 = 0xFFFFFFFFFFFFFFFE
        bit2 = 0x8000000000000000
        while bit2 and n < TABLE_SIZE:
            table[n] = bit2 | table[n] & msk2
            msk2 >>= 1
            bit2 >>= 1
            n += 7
# 
def GenerateSimple(self) -> "uint64_t":
    temp: "uint64_t" = None
    uint64_t value1, n
    temp = state
    for n in range(0, 64):
        value1 = ((temp >> 7) ^ ((temp >> 5) ^ (temp >> 3) ^ (temp >> 2) ^ (temp >> 1) ^ temp)) & 1
        temp = value1 | ((temp << 63) | (temp >> 1)) & 0xFFFFFFFFFFFFFFFE

    state = temp
    return state

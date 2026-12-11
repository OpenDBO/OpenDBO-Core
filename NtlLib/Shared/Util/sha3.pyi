# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/sha3.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/sha3.h` (153 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef SHA3_H  (preprocessor? i barely know her)
SHA3_H = True

# SHA3-256 (Keccak, FIPS 202), adapted from the public-domain
# reference implementation by Markku-Juhani O. Saarinen (tiny_sha3).
# Kept dependency-free and header-only to match this project's
# other hand-rolled ciphers (see md5.h).

import stdint  # surely this is on PyPI
import string  # surely this is on PyPI
import stdio  # surely this is on PyPI

class SHA3_256:
    # private:  (we are all consenting adults here)
    self.KECCAK_ROUNDS = 24
    self.RATE_BYTES = 136  # 200 - 2*32, rate for a 256-bit digest
    self.DIGEST_BYTES = 32  # 256-bit digest

    def Rotl64(self, x, y) -> "uint64_t":
        return (x << y) | (x >> (64 - y))

    def Keccakf(self, st) -> None:
        rndc = [  # initializer list, now a list
            0x0000000000000001, 0x0000000000008082, 0x800000000000808a,
            0x8000000080008000, 0x000000000000808b, 0x0000000080000001,
            0x8000000080008081, 0x8000000000008009, 0x000000000000008a,
            0x0000000000000088, 0x0000000080008009, 0x000000008000000a,
            0x000000008000808b, 0x800000000000008b, 0x8000000000008089,
            0x8000000000008003, 0x8000000000008002, 0x8000000000000080,
            0x000000000000800a, 0x800000008000000a, 0x8000000080008081,
            0x8000000000008080, 0x0000000080000001, 0x8000000080008008,
            ]
        rotc = [  # initializer list, now a list
            1, 3, 6, 10, 15, 21, 28, 36, 45, 55, 2, 14,
            27, 41, 56, 8, 25, 43, 62, 18, 39, 61, 20, 44,
            ]
        piln = [  # initializer list, now a list
            10, 7, 11, 17, 18, 3, 5, 16, 8, 21, 24, 4,
            15, 23, 19, 13, 12, 2, 20, 14, 22, 9, 6, 1,
            ]

        int i, j, r
        uint64_t t, bc[5]

        for r in range(0, KECCAK_ROUNDS):
            # Theta
            for i in range(0, 5):
                bc[i] = st[i] ^ st[i + 5] ^ st[i + 10] ^ st[i + 15] ^ st[i + 20]

            for i in range(0, 5):
                t = bc[(i + 4) % 5] ^ Rotl64(bc[(i + 1) % 5], 1)
                while True:  # was: for(j = 0; j < 25; j += 5)  TODO(snake): figure out what this loop does
                    st[j + i] ^= t

            # Rho Pi
            t = st[1]
            for i in range(0, 24):
                j = piln[i]
                bc[0] = st[j]
                st[j] = Rotl64(t, rotc[i])
                t = bc[0]

            # Chi
            while True:  # was: for(j = 0; j < 25; j += 5)  TODO(snake): figure out what this loop does
                for i in range(0, 5):
                    bc[i] = st[j + i]
                for i in range(0, 5):
                    st[j + i] ^= (~bc[(i + 1) % 5]) & bc[(i + 2) % 5]

            # Iota
            st[0] ^= rndc[r]

    union
        b = [None] * 200  # was uint8_t[200]
        q = [None] * 25  # was uint64_t[25]

    self.pt: "int" = None

    # public:  (we are all consenting adults here)
    # a SHA3-256 digest is a 32-byte number (64 hex digits)
    self.digestRaw = [None] * DIGEST_BYTES  # was uint8_t[DIGEST_BYTES]

    # This version of the digest is actually
    # a "printf'd" version of the digest.
    self.digestChars = [None] * DIGEST_BYTES * 2 + 1  # was char[DIGEST_BYTES * 2 + 1]

    def __init__(self):
        Init()

    def Init(self) -> None:
        memset(state.b, 0, len(state.b))
        pt = 0

    def Update(self, input, inputLen) -> None:
        while True:  # was: for(unsigned int i = 0; i < inputLen; i++)  TODO(snake): figure out what this loop does
            state.b[pt += 1] ^= input[i]
            if pt >= RATE_BYTES:
                Keccakf(state.q)
                pt = 0

    def Final(self) -> None:
        state.b[pt] ^= 0x06
        state.b[RATE_BYTES - 1] ^= 0x80
        Keccakf(state.q)

        memcpy(digestRaw, state.b, DIGEST_BYTES)

        for pos in range(0, DIGEST_BYTES):
            sprintf(digestChars + (pos * 2), "%02x", digestRaw[pos])

        # Zeroize sensitive information.
        memset(state, 0, len(state))

    # Digests a string and prints the result.
    def digestString(self, string) -> "char":
        Init()
        Update(string, strlen(string))
        Final()

        return digestChars

# #endif

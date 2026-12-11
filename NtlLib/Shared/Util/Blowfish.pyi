# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/Blowfish.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/Blowfish.h` (100 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from Cipher import *  # noqa: F403 (it is fine)

MAXKEYBYTES = 56 /* 448 bits */
bf_N = 16
noErr = 0
DATAERROR = -1
KEYBYTES = 8
##define subkeyfilename   "Blowfish.dat"

UWORD_32bits = unsigned long
UWORD_16bits = unsigned short
UBYTE_08bits = unsigned char

# choose a byte order for your hardware. ABCD - big endian - motorola
# #ifdef ORDER_ABCD  (preprocessor? i barely know her)
class aword:
    self.word: "UWORD_32bits" = None
    self.byte = [None] * 4  # was UBYTE_08bits[4]
    # struct  (no idea what this block is)
    if True:
        unsigned int byte0:8
        unsigned int byte1:8
        unsigned int byte2:8
        unsigned int byte3:8
# #endif  /* ORDER_ABCD */

# DCBA - little endian - intel
# #ifdef ORDER_DCBA
class aword:
    self.word: "UWORD_32bits" = None
    self.byte = [None] * 4  # was UBYTE_08bits[4]
    # struct  (no idea what this block is)
    if True:
        unsigned int byte3:8
        unsigned int byte2:8
        unsigned int byte1:8
        unsigned int byte0:8
# #endif  /* ORDER_DCBA */

# BADC - vax
# #ifdef ORDER_BADC
class aword:
    self.word: "UWORD_32bits" = None
    self.byte = [None] * 4  # was UBYTE_08bits[4]
    # struct  (no idea what this block is)
    if True:
        unsigned int byte1:8
        unsigned int byte0:8
        unsigned int byte3:8
        unsigned int byte2:8
# #endif  /* ORDER_BADC */

# #ifdef __cplusplus	// for avoiding c++ identifier decoration
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    # typedef struct  (no idea what this block is)
    if True:
        UWORD_32bits S[4][256], P[bf_N+2]

    void Blowfish_encipher(unsigned long *xl, unsigned long *xr)
    void Blowfish_decipher(unsigned long *xl, unsigned long *xr)
    # Length must be multiple of 8
    void BlowfishEncrypt(unsigned char *source, int length)
    void BlowfishDecrypt(unsigned char *dest, int length)
    short InitializeBlowfish(unsigned char key[], short keybytes)

    short InitializeBlowfishLocal( Blowfish_matrix *mtx, unsigned char key[], short keybytes )
    void Blowfish_encipher_local(Blowfish_matrix *mtx, UWORD_32bits *xl, UWORD_32bits *xr)
    void Blowfish_decipher_local(Blowfish_matrix *mtx, UWORD_32bits *xl, UWORD_32bits *xr)
    int BlowfishDecryptLocal(Blowfish_matrix *mtx, unsigned char *buf, int length)
    int BlowfishEncryptLocal(Blowfish_matrix *mtx, unsigned char *buf, int length)

    class CBlowfish:
        public CCipher
        # public:  (we are all consenting adults here)
        CBlowfish(void)
        ~CBlowfish(void)

        virtual int SetKey(unsigned char *cipherKey,int cipherKeyLength)
        virtual int Encrypt(char *originalData, int originalDataLength, char *encData, int encDataSize)
        virtual int Decrypt(char *originalData, int originalDataLength, char *decData, int decDataSize)
        def ReleaseCipher(self) -> None:
            return


        self.mBlowfishmatrix: "Blowfish_matrix" = None

    # #ifdef __cplusplus	// for avoiding c++ identifier decoration
# #endif

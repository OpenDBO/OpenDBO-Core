# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/CDes.py

Python module, lovingly hand-ported from `NtlLib/Shared/Util/CDes.cpp` (519 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from CDes import *  # noqa: F403 (it is fine)

static char IP[] /* initial permutation P */
= [  # initializer list, now a list
    58, 50, 42, 34, 26, 18, 10, 2,
    60, 52, 44, 36, 28, 20, 12, 4,
    62, 54, 46, 38, 30, 22, 14, 6,
    64, 56, 48, 40, 32, 24, 16, 8,
    57, 49, 41, 33, 25, 17, 9, 1,
    59, 51, 43, 35, 27, 19, 11, 3,
    61, 53, 45, 37, 29, 21, 13, 5,
    63, 55, 47, 39, 31, 23, 15, 7,
    ]

static char FP[] /* final permutation F */
= [  # initializer list, now a list
    40, 8, 48, 16, 56, 24, 64, 32,
    39, 7, 47, 15, 55, 23, 63, 31,
    38, 6, 46, 14, 54, 22, 62, 30,
    37, 5, 45, 13, 53, 21, 61, 29,
    36, 4, 44, 12, 52, 20, 60, 28,
    35, 3, 43, 11, 51, 19, 59, 27,
    34, 2, 42, 10, 50, 18, 58, 26,
    33, 1, 41, 9, 49, 17, 57, 25,
    ]


static char PCT[] /* permuted choice table (key) */
= [  # initializer list, now a list
    57, 49, 41, 33, 25, 17, 9,
    1, 58, 50, 42, 34, 26, 18,
    10, 2, 59, 51, 43, 35, 27,
    19, 11, 3, 60, 52, 44, 36,

    63, 55, 47, 39, 31, 23, 15,
    7, 62, 54, 46, 38, 30, 22,
    14, 6, 61, 53, 45, 37, 29,
    21, 13, 5, 28, 20, 12, 4,
    ]

# number left rotations of pc1
TOTROT = [1, 2, 4, 6, 8, 10, 12, 14, 15, 17, 19, 21, 23, 25, 27, 28]

static char PCK[] /* permuted choice key (table) */
= [  # initializer list, now a list
    14, 17, 11, 24, 1, 5,
    3, 28, 15, 6, 21, 10,
    23, 19, 12, 4, 26, 8,
    16, 7, 27, 20, 13, 2,
    41, 52, 31, 37, 47, 55,
    30, 40, 51, 45, 33, 48,
    44, 49, 39, 56, 34, 53,
    46, 42, 50, 36, 29, 32,
    ]

static char SI[8][64] /* 48.32 bit compression tables*/
= [  # initializer list, now a list
    # S[1]
    14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7,
    0, 15, 7, 4, 14, 2, 13, 1, 10, 6, 12, 11, 9, 5, 3, 8,
    4, 1, 14, 8, 13, 6, 2, 11, 15, 12, 9, 7, 3, 10, 5, 0,
    15, 12, 8, 2, 4, 9, 1, 7, 5, 11, 3, 14, 10, 0, 6, 13,
    # S[2]
    15, 1, 8, 14, 6, 11, 3, 4, 9, 7, 2, 13, 12, 0, 5, 10,
    3, 13, 4, 7, 15, 2, 8, 14, 12, 0, 1, 10, 6, 9, 11, 5,
    0, 14, 7, 11, 10, 4, 13, 1, 5, 8, 12, 6, 9, 3, 2, 15,
    13, 8, 10, 1, 3, 15, 4, 2, 11, 6, 7, 12, 0, 5, 14, 9,
    # S[3]
    10, 0, 9, 14, 6, 3, 15, 5, 1, 13, 12, 7, 11, 4, 2, 8,
    13, 7, 0, 9, 3, 4, 6, 10, 2, 8, 5, 14, 12, 11, 15, 1,
    13, 6, 4, 9, 8, 15, 3, 0, 11, 1, 2, 12, 5, 10, 14, 7,
    1, 10, 13, 0, 6, 9, 8, 7, 4, 15, 14, 3, 11, 5, 2, 12,
    # S[4]
    7, 13, 14, 3, 0, 6, 9, 10, 1, 2, 8, 5, 11, 12, 4, 15,
    13, 8, 11, 5, 6, 15, 0, 3, 4, 7, 2, 12, 1, 10, 14, 9,
    10, 6, 9, 0, 12, 11, 7, 13, 15, 1, 3, 14, 5, 2, 8, 4,
    3, 15, 0, 6, 10, 1, 13, 8, 9, 4, 5, 11, 12, 7, 2, 14,
    # S[5]
    2, 12, 4, 1, 7, 10, 11, 6, 8, 5, 3, 15, 13, 0, 14, 9,
    14, 11, 2, 12, 4, 7, 13, 1, 5, 0, 15, 10, 3, 9, 8, 6,
    4, 2, 1, 11, 10, 13, 7, 8, 15, 9, 12, 5, 6, 3, 0, 14,
    11, 8, 12, 7, 1, 14, 2, 13, 6, 15, 0, 9, 10, 4, 5, 3,
    # S[6]
    12, 1, 10, 15, 9, 2, 6, 8, 0, 13, 3, 4, 14, 7, 5, 11,
    10, 15, 4, 2, 7, 12, 9, 5, 6, 1, 13, 14, 0, 11, 3, 8,
    9, 14, 15, 5, 2, 8, 12, 3, 7, 0, 4, 10, 1, 13, 11, 6,
    4, 3, 2, 12, 9, 5, 15, 10, 11, 14, 1, 7, 6, 0, 8, 13,
    # S[7]
    4, 11, 2, 14, 15, 0, 8, 13, 3, 12, 9, 7, 5, 10, 6, 1,
    13, 0, 11, 7, 4, 9, 1, 10, 14, 3, 5, 12, 2, 15, 8, 6,
    1, 4, 11, 13, 12, 3, 7, 14, 10, 15, 6, 8, 0, 5, 9, 2,
    6, 11, 13, 8, 1, 4, 10, 7, 9, 5, 0, 15, 14, 2, 3, 12,
    # S[8]
    13, 2, 8, 4, 6, 15, 11, 1, 10, 9, 3, 14, 5, 0, 12, 7,
    1, 15, 13, 8, 10, 3, 7, 4, 12, 5, 6, 11, 0, 14, 9, 2,
    7, 11, 4, 1, 9, 12, 14, 2, 0, 6, 10, 13, 15, 3, 5, 8,
    2, 1, 14, 7, 4, 10, 8, 13, 15, 12, 9, 0, 3, 5, 6, 11,
    ]

static char P32[] /* 32-bit permutation function */
= [  # initializer list, now a list
    16, 7, 20, 21,
    29, 12, 28, 17,
    1, 15, 23, 26,
    5, 18, 31, 10,
    2, 8, 24, 14,
    32, 27, 3, 9,
    19, 13, 30, 6,
    22, 11, 4, 25,
    ]

# bit 0 is left-most in byte
BYTEBIT = [0200, 0100, 040, 020, 010, 04, 02, 01]

NIBBLEBIT = [010, 04, 02, 01]

REGISTER = register


DesObject: "CDes" = None

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


# permute inblock with perm : inblock, perm, outblock)
# char perm[16][16][8],     2K bytes defining perm.
# char *outblock)            result into outblock,64 bits
def permute(self, inblock, perm, outblock) -> None:
    REGISTER int i, j
    REGISTER char *ib, *ob
    /* ptr to input or output block */
    REGISTER char *p, *q

    for i in range(0, ob = outblock, 8):
        *ob += 1 = 0
        /* clear output block */
    ib = inblock
    while True:  # was: for(j = 0; j < 16; j += 2, ib++)  TODO(snake): figure out what this loop does
        { /* for each input nibble */
    ob = outblock
    p = perm[j][(*ib >> 4) & 0x0f]
    q = perm[j + 1][*ib & 0x0f]
    for i in range(0, 8):
        /* and each output byte */
    *ob += 1 |= *p += 1 | *q += 1
    /* OR the masks together*/

#    char *inblock, *outblock;          of the f crypto function
void CDes.perm32(char *inblock, char *outblock) /* 32-bit permutation at end */
    REGISTER int j

    REGISTER char *ib, *ob
    REGISTER char *q

    ob = outblock
    /* clear output block */
    *ob += 1 = 0
    *ob += 1 = 0
    *ob += 1 = 0
    *ob += 1 = 0
    ib = inblock
    /* ptr to 1st byte of input */
    while True:  # was: for(j = 0; j < 4; j++, ib++)  TODO(snake): figure out what this loop does
        { /* for each input byte */
    q = mp32[j][*ib & 0xff]
    ob = outblock
    /* and each output byte */
    *ob += 1 |= *q += 1
    /* OR the 16 masks together */
    *ob += 1 |= *q += 1
    *ob += 1 |= *q += 1
    *ob += 1 |= *q += 1


#    char *right, *bigright;           right is 32, bigright 48
void CDes.expand(char *right, char *bigright) /* 32 to 48 bits with E oper */
    REGISTER char *bb, *r, r0, r1, r2, r3

    bb = bigright
    r = right
    r0 = *r += 1
    r1 = *r += 1
    r2 = *r += 1
    r3 = *r += 1
    *bb += 1 = ((r3 & 0001) << 7) | /* 32 */
    ((r0 & 0370) >> 1) | /* 1 2 3 4 5 */
    ((r0 & 0030) >> 3); /* 4 5 */
    *bb += 1 = ((r0 & 0007) << 5) | /* 6 7 8 */
    ((r1 & 0200) >> 3) | /* 9 */
    ((r0 & 0001) << 3) | /* 8 */
    ((r1 & 0340) >> 5); /* 9 10 11 */
    *bb += 1 = ((r1 & 0030) << 3) | /* 12 13 */
    ((r1 & 0037) << 1) | /* 12 13 14 15 16 */
    ((r2 & 0200) >> 7); /* 17 */
    *bb += 1 = ((r1 & 0001) << 7) | /* 16 */
    ((r2 & 0370) >> 1) | /* 17 18 19 20 21 */
    ((r2 & 0030) >> 3); /* 20 21 */
    *bb += 1 = ((r2 & 0007) << 5) | /* 22 23 24 */
    ((r3 & 0200) >> 3) | /* 25 */
    ((r2 & 0001) << 3) | /* 24 */
    ((r3 & 0340) >> 5); /* 25 26 27 */
    *bb += 1 = ((r3 & 0030) << 3) | /* 28 29 */
    ((r3 & 0037) << 1) | /* 28 29 30 31 32 */
    ((r0 & 0200) >> 7); /* 1 */

#    char *in48, *out32;                        using 12-bit pieces into bytes
void CDes.contract(char *in48, char *out32) /* contract f from 48 to 32 bits*/
    REGISTER char *c
    REGISTER char *i
    REGISTER int i0, i1, i2, i3, i4, i5

    i = in48
    i0 = *i += 1
    i1 = *i += 1
    i2 = *i += 1
    i3 = *i += 1
    i4 = *i += 1
    i5 = *i += 1
    c = out32
    /* do output a byte at a time */
    *c += 1 = ms[0][0xfff & ((i0 << 4) | ((i1 >> 4) & 0x0f))]
    *c += 1 = ms[1][0xfff & ((i1 << 8) | (i2 & 0xff))]
    *c += 1 = ms[2][0xfff & ((i3 << 4) | ((i4 >> 4) & 0x0f))]
    *c += 1 = ms[3][0xfff & ((i4 << 8) | (i5 & 0xff))]

void CDes.f(char *right, int num, char *fret) /* critical cryptographic trans */
    REGISTER char *kb, *rb, *bb
    /* ptr to key selection c */
    bigright = [None] * 6  # was char[6]
    /* right expanded to 48 bits */
    char result[6]; /* expandXOR keyselect[num] */
    preout = [None] * 4  # was char[4]
    /* result of 32-bit permutation */

    kb = mkn[num]
    /* fast version of iteration */
    bb = bigright
    rb = result
    expand(right, bb); /* expand to 48 bits */
    *rb += 1 = *bb += 1 ^ *kb += 1
    /* expanded R XOR chunk of key */
    *rb += 1 = *bb += 1 ^ *kb += 1
    *rb += 1 = *bb += 1 ^ *kb += 1
    *rb += 1 = *bb += 1 ^ *kb += 1
    *rb += 1 = *bb += 1 ^ *kb += 1
    *rb += 1 = *bb += 1 ^ *kb += 1
    contract(result, preout); /* use S fns to get 32 bits */
    perm32(preout, fret); /* and do final 32-bit perm */


void CDes.iter(int num, char *inblock, char *outblock) /* 1 churning operation */
    char fret[4]; /* return from f(R[i-1],key) */
    REGISTER char *ib, *ob, *fb

    ob = outblock
    ib = inblock[4]
    f(ib, num, fret); /* the primary transformation */
    *ob += 1 = *ib += 1
    /* L[i] = R[i-1] */
    *ob += 1 = *ib += 1
    *ob += 1 = *ib += 1
    *ob += 1 = *ib += 1
    ib = inblock
    fb = fret; /* R[i]=L[i] XOR f(R[i-1],key) */
    *ob += 1 = *ib += 1 ^ *fb += 1
    *ob += 1 = *ib += 1 ^ *fb += 1
    *ob += 1 = *ib += 1 ^ *fb += 1
    *ob += 1 = *ib += 1 ^ *fb += 1

int CDes.getcomp(int k, int v) /* 1 compression value for sinit*/
    REGISTER int i, j
    /* correspond to i and j in FIPS*/

    i = ((v & 040) >> 4) | (v & 1); /* first and last bits make row */
    j = (v & 037) >> 1; /* middle 4 bits are column */
    return SI[k][(i << 4) + j]; /* result is ith row, jth col */

def sinit(self) -> None:
    { /* initialize s1-s8 arrays */
REGISTER int i, j

for i in range(0, 4):
    /* each 12-bit position */
for j in range(0, 4096):
    /* each possible 12-bit value */
ms[i][j] = ((getcomp(i * 2, j >> 6) << 4) | (0x0f & getcomp(i * 2 + 1, j & 077)))
# store 2 compressions per char


#    char *key;                                64 bits (will use only 56)
void CDes.kinit(char *key64bit) /* initialize key schedule array*/
    REGISTER int i, j, l
    m: "int" = None

    for j in range(0, 56):
        { /* convert pc1 to bits of key */
    l = PCT[j] - 1
    /* integer bit location */
    m = l & 07
    /* find bit */
    mpc1m[j] = ( ( key64bit[l >> 3] & BYTEBIT[m] ) ? 1 : 0 )
    # find which key byte l is in and which bit of that byte and store 1-bit result
for i in range(0, 16):
    { /* for each key sched section */
for j in range(0, 6):
    /* and each byte of the kn */
mkn[i][j] = 0
/* clear it for accumulation */
for i in range(0, 16):
    { /* key chunk for each iteration */
for j in range(0, 56):
    /* rotate pc1 the right amount */
mpcr[j] = mpc1m[(l = j + TOTROT[i]) < (j < 28 ? 28 : 56) ? l : l - 28]
# rotate left and right halves independently
for j in range(0, 48):
    /* select bits individually */
if mpcr[PCK[j] - 1]:
    { /* check bit that goes to kn[j] */
l = j & 07
mkn[i][j >> 3] |= BYTEBIT[l]
/* mask it in if it's there */

def p32init(self) -> None:
    { /* initialize 32-bit permutation*/
REGISTER int l, j, k
int i, m

for i in range(0, 4):
    /* each input byte position */
for j in range(0, 256):
    /* all possible input bytes */
for k in range(0, 4):
    /* each byte of the mask */
mp32[i][j][k] = 0
/* clear permutation array */
for i in range(0, 4):
    /* each input byte position */
for j in range(0, 256):
    /* each possible input byte */
for k in range(0, 32):
    { /* each output bit position */
l = P32[k] - 1; /* invert self bit (0-31) */
if (l >> 3) != i:
    /* does it come from input posn?*/
continue
/* if not, bit k is 0 */
if not (j & BYTEBIT[l & 07]):
    continue
    /* any such bit in input? */
m = k & 07
/* which bit is it? */
mp32[i][j][k >> 3] |= BYTEBIT[m]

#    char perm[16][16][8];             64-bit, either init or final
#    char p[64];
void CDes.perminit(char perm[16][16][8], char p[64]) /* initialize a perm array */
    REGISTER int l, j, k
    int i, m

    for i in range(0, 16):
        /* each input nibble position */
    for j in range(0, 16):
        /* all possible input nibbles */
    for k in range(0, 8):
        /* each byte of the mask */
    perm[i][j][k] = 0
    /* clear permutation array */
    for i in range(0, 16):
        /* each input nibble position */
    for j in range(0, 16):
        /* each possible input nibble */
    for k in range(0, 64):
        { /* each output bit position */
    l = p[k] - 1
    /* where does self bit come from*/
    if (l >> 2) != i:
        /* does it come from input posn?*/
    continue
    /* if not, bit k is 0 */
    if not (j & NIBBLEBIT[l & 3]):
        continue
        /* any such bit in input? */
    m = k & 07
    /* which bit is self in the byte*/
    perm[i][j][k >> 3] |= BYTEBIT[m]


void CDes.endes(char *inblock, char *outblock) /* encrypt 64-bit inblock */
    char iters[17][8]
    /* workspace for each iteration */
    swap = [None] * 8  # was char[8]
    /* place to interchange L and R */
    REGISTER int i
    REGISTER char *s, *t

    permute(inblock, miperm, iters[0]); /* apply initial permutation */
    for i in range(0, 16):
        /* 16 churning operations */
    iter(i, iters[i], iters[i + 1])
    # don't re-copy to save space
    s = swap
    t = iters[16][4]
    /* interchange left */
    *s += 1 = *t += 1
    *s += 1 = *t += 1
    *s += 1 = *t += 1
    *s += 1 = *t += 1
    t = iters[16][0]
    /* and right */
    *s += 1 = *t += 1
    *s += 1 = *t += 1
    *s += 1 = *t += 1
    *s += 1 = *t += 1
    permute(swap, mfperm, outblock); /* apply final permutation */

#    char *inblock, *outblock;
void CDes.dedes(char *inblock, char *outblock) /* decrypt 64-bit inblock */
    char iters[17][8]
    /* workspace for each iteration */
    swap = [None] * 8  # was char[8]
    /* place to interchange L and R */
    REGISTER int i
    REGISTER char *s, *t

    permute(inblock, miperm, iters[0]); /* apply initial permutation */
    for i in range(0, 16):
        /* 16 churning operations */
    iter(15 - i, iters[i], iters[i + 1])
    # reverse order from encrypting
    s = swap
    t = iters[16][4]
    /* interchange left */
    *s += 1 = *t += 1
    *s += 1 = *t += 1
    *s += 1 = *t += 1
    *s += 1 = *t += 1
    t = iters[16][0]
    /* and right */
    *s += 1 = *t += 1
    *s += 1 = *t += 1
    *s += 1 = *t += 1
    *s += 1 = *t += 1
    permute(swap, mfperm, outblock); /* apply final permutation */

def DesWriteBlock(self, buf, len) -> None:
    outString: "char" = None

    mLen = len & 0xfffffff8
    while True:  # was: for(outString = (char*)buf; mLen > 0 ; mLen -=8, outString +=8)  TODO(snake): figure out what this loop does
        endes(outString,outString)

def DesReadBlock(buf, len) -> "void CDes.":
    outString: "char" = None
    mLen = len & 0xfffffff8
    while True:  # was: for(outString = (char*)buf; mLen > 0 ; mLen -=8, outString +=8)  TODO(snake): figure out what this loop does
        dedes(outString,outString)

def DesKeyInit(self, keyValue) -> None:
    { /* initialize all des arrays */
key64bit = [None] * 8  # was char[8]
key: "char" = None
i: "int" = None

memset(key64bit, 0, len(key64bit))

key = key64bit
while True:  # was: for(i = 0; *keyValue && i < 40; i++)  TODO(snake): figure out what this loop does
    key[i % 8] ^= *keyValue
    keyValue += 1

# ip, fp

perminit(miperm, IP); /* initial permutation */
perminit(mfperm, FP); /* final permutation */
kinit(key64bit); /* key schedule */
sinit(); /* compression functions */
p32init(); /* 32-bit permutation in f */

def SetKey(self, cipherKey, cipherKeyLength) -> "int":
    if (not cipherKey ) or (cipherKeyLength> 40):
        return INVALID_KEY_LENGTH

    DesKeyInit(cipherKey)
    return CIPHER_SUCCESS

def Encrypt(self, originalData, originalDataLength, encData, encDataSize) -> "int":
    retLength = 0
    blockLen = 0

    if not originalData:
        return NULL_INPUTDATA

    if not encData:
        return NULL_OUTPUTDATA

    if originalDataLength< 0:
        return INVALID_INPUTDATA_LENGTH

    if encDataSize < originalDataLength:
        return INVALID_OUTPUTDATA_SIZE

    blockLen = DES_BLOCK_SIZE - (originalDataLength % DES_BLOCK_SIZE)
    retLength = originalDataLength + blockLen

    if retLength > encDataSize:
        return INVALID_OUTPUTDATA_SIZE

    ZeroMemory(encData, encDataSize)

    #Minium Block Size of des cipher algorithm  is  8
    memcpy(encData, originalData, originalDataLength)

    DesWriteBlock(encData,retLength)
    #memcpy(encData,buf,retLength);

    return retLength

def Decrypt(self, originalData, originalDataLength, decData, decDataSize) -> "int":
    if not originalData:
        return NULL_INPUTDATA
    if not decData:
        return NULL_OUTPUTDATA

    if originalDataLength > decDataSize:
        return INVALID_INPUTDATA_LENGTH

    ZeroMemory(decData, decDataSize)

    memcpy(decData,originalData,originalDataLength)
    DesReadBlock(decData,originalDataLength)

    return originalDataLength

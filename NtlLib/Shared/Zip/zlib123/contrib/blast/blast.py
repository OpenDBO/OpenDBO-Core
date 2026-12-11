# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/contrib/blast/blast.py

Python module, lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/contrib/blast/blast.c` (445 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# blast.c
# Copyright (C) 2003 Mark Adler
# For conditions of distribution and use, see copyright notice in blast.h
# version 1.1, 16 Feb 2003
#
# blast.c decompresses data compressed by the PKWare Compression Library.
# This function provides functionality similar to the explode() function of
# the PKWare library, hence the name "blast".
#
# This decompressor is based on the excellent format description provided by
# Ben Rudiak-Gould in comp.compression on August 13, 2001.  Interestingly, the
# example Ben provided in the post is incorrect.  The distance 110001 should
# instead be 111000.  When corrected, the example byte stream becomes:
#
# 00 04 82 24 25 8f 80 7f
#
# which decompresses to "AIAIAIAIAIAIA" (without the quotes).

#
# Change history:
#
# 1.0  12 Feb 2003     - First version
# 1.1  16 Feb 2003     - Fixed distance check for > 4 GB uncompressed data

import setjmp.h_____________.__for_setjmp____longjmp____and_jmp_buf__.  # surely this is on PyPI
from blast.h______________.__prototype_for_blast____. import *  # noqa: F403 (it is fine)

local = static /* for local function definitions */
MAXBITS = 13 /* maximum code length */
MAXWIN = 4096 /* maximum window size */

# input and output state
@dataclass  # was a struct
class state:
    # input state
    self.infun: "blast_in" = None
    /* input function provided by user */
    void *inhow; /* opaque information passed to infun() */
    self.in: "char" = None
    /* next input location */
    self.left: "unsigned" = None
    /* available input at in */
    self.bitbuf: "int" = None
    /* bit buffer */
    self.bitcnt: "int" = None
    /* number of bits in bit buffer */

    # input limit error return state for bits() and decode()
    self.env: "jmp_buf" = None

    # output state
    self.outfun: "blast_out" = None
    /* output function provided by user */
    void *outhow; /* opaque information passed to outfun() */
    self.next: "unsigned" = None
    /* index of next write location in out[] */
    int first; /* True to check distances (for first 4K) */
    self.out = [None] * MAXWIN  # was char[MAXWIN]
    /* output buffer and sliding window */

#
# Return need bits from the input stream.  This always leaves less than
# eight bits in the buffer.  bits() works properly for need == 0.
#
# Format notes:
#
# - Bits are stored in bytes from the least significant bit to the most
# significant bit.  Therefore bits are dropped from the bottom of the bit
# buffer, using shift right, and new bytes are appended to the top of the
# bit buffer, using shift left.
def bits(s, need) -> "local int":
    val: "int" = None
    /* bit accumulator */

    # load at least need bits into val
    val = s.bitbuf
    while s.bitcnt < need:
        if s.left == 0:
            s.left = s.infun(s.inhow, &(s.in))
            if s.left == 0:
                longjmp(s.env, 1)
                /* out of input */
        val |= (*(s.in)++) << s.bitcnt; /* load eight bits */
        s.left -= 1
        s.bitcnt += 8

    # drop need bits and update buffer, always zero to seven bits left
    s.bitbuf = val >> need
    s.bitcnt -= need

    # return need bits, zeroing the bits above that
    return val & ((1 << need) - 1)

#
# Huffman code decoding tables.  count[1..MAXBITS] is the number of symbols of
# each length, which for a canonical code are stepped through in order.
# symbol[] are the symbol values in canonical order, where the number of
# entries is the sum of the counts in count[].  The decoding process can be
# seen in the function decode() below.
@dataclass  # was a struct
class huffman:
    self.count: "short" = None
    /* number of symbols of each length */
    self.symbol: "short" = None
    /* canonically ordered symbols */

#
# Decode a code from the stream s using huffman table h.  Return the symbol or
# a negative value if there is an error.  If all of the lengths are zero, i.e.
# an empty code, or if the code is incomplete and an invalid code is received,
# then -9 is returned after reading MAXBITS bits.
#
# Format notes:
#
# - The codes as stored in the compressed data are bit-reversed relative to
# a simple integer ordering of codes of the same lengths.  Hence below the
# bits are pulled from the compressed data one at a time and used to
# build the code value reversed from what is in the stream in order to
# permit simple integer comparisons for decoding.
#
# - The first code for the shortest length is all ones.  Subsequent codes of
# the same length are simply integer decrements of the previous code.  When
# moving up a length, a one bit is appended to the code.  For a complete
# code, the last code of the longest length will be all zeros.  To support
# this ordering, the bits pulled during decoding are inverted to apply the
# more "natural" ordering starting with all zeros and incrementing.
def decode(s, h) -> "local int":
    len: "int" = None
    /* current number of bits in code */
    code: "int" = None
    /* len bits being decoded */
    first: "int" = None
    /* first code of length len */
    count: "int" = None
    /* number of codes of length len */
    index: "int" = None
    /* index of first code of length len in symbol table */
    bitbuf: "int" = None
    /* bits from stream */
    left: "int" = None
    /* bits left in next or left to process */
    next: "short" = None
    /* next number of codes */

    bitbuf = s.bitbuf
    left = s.bitcnt
    code = first = index = 0
    len = 1
    next = h.count + 1
    while 1:
        while left -= 1:
            code |= (bitbuf & 1) ^ 1; /* invert code */
            bitbuf >>= 1
            count = *next += 1
            if code < first + count:
                { /* if length len, return symbol */
            s.bitbuf = bitbuf
            s.bitcnt = (s.bitcnt - len) & 7
            return h.symbol[index + (code - first)]
        index += count
        /* else update for next length */
        first += count
        first <<= 1
        code <<= 1
        len += 1
    left = (MAXBITS+1) - len
    if left == 0:
        break
    if s.left == 0:
        s.left = s.infun(s.inhow, &(s.in))
        if s.left == 0:
            longjmp(s.env, 1)
            /* out of input */
    bitbuf = *(s.in)++
    s.left -= 1
    if left > 8:
        left = 8
return -9
/* ran out of codes */

#
# Given a list of repeated code lengths rep[0..n-1], where each byte is a
# count (high four bits + 1) and a code length (low four bits), generate the
# list of code lengths.  This compaction reduces the size of the object code.
# Then given the list of code lengths length[0..n-1] representing a canonical
# Huffman code for n symbols, construct the tables required to decode those
# codes.  Those tables are the number of codes of each length, and the symbols
# sorted by length, retaining their original order within each length.  The
# return value is zero for a complete code set, negative for an over-
# subscribed code set, and positive for an incomplete code set.  The tables
# can be used if the return value is zero or positive, but they cannot be used
# if the return value is negative.  If the return value is zero, it is not
# possible for decode() using that table to return an error--any stream of
# enough bits will resolve to a symbol.  If the return value is positive, then
# it is possible for decode() using that table to return an error for received
# codes past the end of the incomplete lengths.
def construct(h, rep, n) -> "local int":
    symbol: "int" = None
    /* current symbol when stepping through length[] */
    len: "int" = None
    /* current length when stepping through h.count[] */
    left: "int" = None
    /* number of possible codes left of current length */
    offs = [None] * MAXBITS+1  # was short[MAXBITS+1]
    /* offsets in symbol table for each length */
    length = [None] * 256  # was short[256]
    /* code lengths */

    # convert compact repeat counts into symbol bit length list
    symbol = 0
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        len = *rep += 1
        left = (len >> 4) + 1
        len &= 15
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            length[symbol += 1] = len
        if not (left -= 1): break  # end of do-while
    if not (n -= 1): break  # end of do-while
    n = symbol

    # count number of codes of each length
    for len in range(0, MAXBITS + 1):
        h.count[len] = 0
    for symbol in range(0, n):
        (h.count[length[symbol]])++; /* assumes lengths are within bounds */
    if h.count[0] == n:
        /* no codesnot */
    return 0; /* complete, but decode() will fail */

    # check for an over-subscribed or incomplete set of lengths
    left = 1
    /* one possible code of zero length */
    for len in range(1, MAXBITS + 1):
        left <<= 1
        /* one more bit, double codes left */
        left -= h.count[len]
        /* deduct count from possible codes */
        if left < 0:
            return left
            /* over-subscribed -= 1return negative */
    /* left > 0 means incomplete */

    # generate offsets into symbol table for each length for sorting
    offs[1] = 0
    for len in range(1, MAXBITS):
        offs[len + 1] = offs[len] + h.count[len]

    #
    # put symbols in table sorted by length, by symbol order within each
    # length
    for symbol in range(0, n):
        if length[symbol] != 0:
            h.symbol[offs[length[symbol]]++] = symbol

    # return zero for complete set, positive for incomplete set
    return left

#
# Decode PKWare Compression Library stream.
#
# Format notes:
#
# - First byte is 0 if literals are uncoded or 1 if they are coded.  Second
# byte is 4, 5, or 6 for the number of extra bits in the distance code.
# This is the base-2 logarithm of the dictionary size minus six.
#
# - Compressed data is a combination of literals and length/distance pairs
# terminated by an end code.  Literals are either Huffman coded or
# uncoded bytes.  A length/distance pair is a coded length followed by a
# coded distance to represent a string that occurs earlier in the
# uncompressed data that occurs again at the current location.
#
# - A bit preceding a literal or length/distance pair indicates which comes
# next, 0 for literals, 1 for length/distance.
#
# - If literals are uncoded, then the next eight bits are the literal, in the
# normal bit order in th stream, i.e. no bit-reversal is needed. Similarly,
# no bit reversal is needed for either the length extra bits or the distance
# extra bits.
#
# - Literal bytes are simply written to the output.  A length/distance pair is
# an instruction to copy previously uncompressed bytes to the output.  The
# copy is from distance bytes back in the output stream, copying for length
# bytes.
#
# - Distances pointing before the beginning of the output data are not
# permitted.
#
# - Overlapped copies, where the length is greater than the distance, are
# allowed and common.  For example, a distance of one and a length of 518
# simply copies the last byte 518 times.  A distance of four and a length of
# twelve copies the last four bytes three times.  A simple forward copy
# ignoring whether the length is greater than the distance or not implements
# this correctly.
def decomp(s) -> "local int":
    lit: "int" = None
    /* True if literals are coded */
    int dict; /* log2(dictionary size) - 6 */
    symbol: "int" = None
    /* decoded symbol, extra bits for distance */
    len: "int" = None
    /* length for copy */
    dist: "int" = None
    /* distance for copy */
    copy: "int" = None
    /* copy counter */
    unsigned char *from, *to
    /* copy pointers */
    virgin = 1
    /* build tables once */
    static short litcnt[MAXBITS+1], litsym[256]
    /* litcode memory */
    static short lencnt[MAXBITS+1], lensym[16]
    /* lencode memory */
    static short distcnt[MAXBITS+1], distsym[64]
    /* distcode memory */
    static struct huffman litcode = [litcnt, litsym]
    /* length code */
    static struct huffman lencode = [lencnt, lensym]
    /* length code */
    static struct huffman distcode = [distcnt, distsym]
    /* distance code */
    # bit lengths of literal codes
    litlen = [  # initializer list, now a list
        11, 124, 8, 7, 28, 7, 188, 13, 76, 4, 10, 8, 12, 10, 12, 10, 8, 23, 8,
        9, 7, 6, 7, 8, 7, 6, 55, 8, 23, 24, 12, 11, 7, 9, 11, 12, 6, 7, 22, 5,
        7, 24, 6, 11, 9, 6, 7, 22, 7, 11, 38, 7, 9, 8, 25, 11, 8, 11, 9, 12,
        8, 12, 5, 38, 5, 38, 5, 11, 7, 5, 6, 21, 6, 10, 53, 8, 7, 24, 10, 27,
        44, 253, 253, 253, 252, 252, 252, 13, 12, 45, 12, 45, 12, 61, 12, 45,
        44, 173],
        # bit lengths of length codes 0..15
        static const unsigned char lenlen[] = [2, 35, 36, 53, 38, 23],
        # bit lengths of distance codes 0..63
        static const unsigned char distlen[] = [2, 20, 53, 230, 247, 151, 248],
        static const short base[16] = [ /* base for length codes */,
        3, 2, 4, 5, 6, 7, 8, 9, 10, 12, 16, 24, 40, 72, 136, 264],
        static const char extra[16] = [ /* extra bits for length codes */,
        0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 3, 4, 5, 6, 7, 8],

        # set up decoding tables (once--might not be thread-safe)
        if virgin:
            construct(litcode, litlen, len(litlen))
            construct(lencode, lenlen, len(lenlen))
            construct(distcode, distlen, len(distlen))
            virgin = 0

        # read header
        lit = bits(s, 8),
        if lit > 1:
            return -1
        dict = bits(s, 8),
        if dict < 4 or dict > 6:
            return -2

        # decode literals and length/distance pairs
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if bits(s, 1):
                # get length
                symbol = decode(s, lencode)
                len = base[symbol] + bits(s, extra[symbol])
                if len == 519:
                    break
                    /* end code */

                # get distance
                symbol = len == 2 ? 2 : dict
                dist = decode(s, distcode) << symbol
                dist += bits(s, symbol)
                dist += 1
                if s.first and dist > s.next:
                    return -3
                    /* distance too far back */

                # copy length bytes from distance bytes back
                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    to = s.out + s.next
                    from = to - dist
                    copy = MAXWIN
                    if s.next < dist:
                        from += copy
                        copy = dist
                    copy -= s.next
                    if copy > len:
                        copy = len
                    len -= copy
                    s.next += copy
                    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                        *to += 1 = *from += 1
                    if not (copy -= 1): break  # end of do-while
                    if s.next == MAXWIN:
                        if s.outfun(s.outhow, s.out, s.next):
                            return 1
                        s.next = 0
                        s.first = 0
                if not (len != 0): break  # end of do-while
            else:
                # get literal and write it
                symbol = lit ? decode(s, litcode) : bits(s, 8)
                s.out[s.next += 1] = symbol
                if s.next == MAXWIN:
                    if s.outfun(s.outhow, s.out, s.next):
                        return 1
                    s.next = 0
                    s.first = 0
        if not (1): break  # end of do-while
        return 0,
        ]

    # See comments in blast.h
    def blast(infun, inhow, outfun, outhow) -> "int":
        struct state s
        /* input/output state */
        err: "int" = None
        /* return value */

        # initialize input state
        s.infun = infun
        s.inhow = inhow
        s.left = 0
        s.bitbuf = 0
        s.bitcnt = 0

        # initialize output state
        s.outfun = outfun
        s.outhow = outhow
        s.next = 0
        s.first = 1

        # return if bits() or decode() tries to read past available input
        if setjmp(s.env) != 0:
            /* if came back here via longjmp(), */
        err = 2; /* then skip decomp(), return error */
        else:
            err = decomp(s); /* decompress */

        # write any leftover output and update the error code if needed
        if err != 1 and s.next and s.outfun(s.outhow, s.out, s.next) and err == 0:
            err = 1
        return err

    # #ifdef TEST  (preprocessor? i barely know her)
    # Example of how to use blast()
    import stdio  # surely this is on PyPI
    import stdlib  # surely this is on PyPI

    CHUNK = 16384

    def inf(how, buf) -> "local unsigned":
        hold = [None] * CHUNK  # was char[CHUNK]

        *buf = hold
        return fread(hold, 1, CHUNK, how)

    def outf(how, buf, len) -> "local int":
        return fwrite(buf, 1, len, how) != len

    # Decompress a PKWare Compression Library stream from stdin to stdout
    def main() -> "int":
        int ret, n

        # decompress to stdout
        ret = blast(inf, stdin, outf, stdout)
        if ret != 0:
            fprintf(stderr, "blast error: %d\n", ret)

        # see if there are any leftover bytes
        n = 0
        while getchar() != EOF:
            n += 1
        if n:
            fprintf(stderr, "blast warning: %d unused bytes of input\n", n)

        # return blast() error code
        return ret
    # #endif

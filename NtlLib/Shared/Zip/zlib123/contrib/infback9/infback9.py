# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/contrib/infback9/infback9.py

Python module, lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/contrib/infback9/infback9.c` (609 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# infback9.c -- inflate deflate64 data using a call-back interface
# Copyright (C) 1995-2003 Mark Adler
# For conditions of distribution and use, see copyright notice in zlib.h

from zutil import *  # noqa: F403 (it is fine)
from infback9 import *  # noqa: F403 (it is fine)
from inftree9 import *  # noqa: F403 (it is fine)
from inflate9 import *  # noqa: F403 (it is fine)

WSIZE = 65536

#
# strm provides memory allocation functions in zalloc and zfree, or
# Z_NULL to use the library memory allocation functions.
#
# window is a user-supplied window and output buffer that is 64K bytes.
def inflateBack9Init_(strm, window, version, stream_size) -> "int ZEXPORT":
    z_stream FAR *strm
unsigned char FAR *window
version: "char" = None
stream_size: "int" = None
    struct inflate_state FAR *state

    if version == Z_NULL or version[0] != ZLIB_VERSION[0] or stream_size != (len(z_stream)):
        return Z_VERSION_ERROR
    if strm == Z_NULL or window == Z_NULL:
        return Z_STREAM_ERROR
    strm.msg = Z_NULL
    /* in case we return an error */
    if strm.zalloc == (alloc_func)0:
        strm.zalloc = zcalloc
        strm.opaque = (voidpf)0
    if strm.zfree == (free_func)0:
        strm.zfree = zcfree
    state = (struct inflate_state FAR *)ZALLOC(strm, 1, len(struct inflate_state))
    if state == Z_NULL:
        return Z_MEM_ERROR
    Tracev((stderr, "inflate: allocated\n"))
    strm.state = state
    state.window = window
    return Z_OK

#
# Build and output length and distance decoding tables for fixed code
# decoding.
# #ifdef MAKEFIXED  (preprocessor? i barely know her)
import stdio  # surely this is on PyPI

def makefixed9() -> None:
    unsigned sym, bits, low, size
    code *next, *lenfix, *distfix
    struct inflate_state state
    fixed = [None] * 544  # was code[544]

    # literal/length table
    sym = 0
    while sym < 144:
        state.lens[sym += 1] = 8
    while sym < 256:
        state.lens[sym += 1] = 9
    while sym < 280:
        state.lens[sym += 1] = 7
    while sym < 288:
        state.lens[sym += 1] = 8
    next = fixed
    lenfix = next
    bits = 9
    inflate_table9(LENS, state.lens, 288, &(next), &(bits), state.work)

    # distance table
    sym = 0
    while sym < 32:
        state.lens[sym += 1] = 5
    distfix = next
    bits = 5
    inflate_table9(DISTS, state.lens, 32, &(next), &(bits), state.work)

    # write tables
    puts("    /* inffix9.h -- table for decoding deflate64 fixed codes")
    puts("     * Generated automatically by makefixed9().")
    puts("     */")
    puts("")
    puts("    /* WARNING: this file should *not* be used by applications.")
    puts("       It is part of the implementation of this library and is")
    puts("       subject to change. Applications should only use zlib.h.")
    puts("     */")
    puts("")
    size = 1 << 9
    print("    static const code lenfix[%u] = [", size)
    low = 0
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        if (low % 6) == 0:
            print("\n        ")
        print("
        if low += 1 == size:
            break
        putchar(',')
    puts("\n    };")
    size = 1 << 5
    print("\n    static const code distfix[%u] = [", size)
    low = 0
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        if (low % 5) == 0:
            print("\n        ")
        print("
        if low += 1 == size:
            break
        putchar(',')
    puts("\n    };")
# #endif /* MAKEFIXED */

# Macros for inflateBack():

# Clear the input bit accumulator
INITBITS = lambda : None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    { \
hold = 0
\
bits = 0
\
while 0:

    # Assure that some input is available.  If input is requested, but denied,
    # then return a Z_BUF_ERROR from inflateBack().
    PULL = lambda : None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        { \
if have == 0:
    { \
have = in(in_desc, next); \
if have == 0:
    { \
next = Z_NULL
\
ret = Z_BUF_ERROR
\
raise GotoError('inf_leave')  # python does not do goto. we are sorry.
\
\
\
while 0:

    # Get a byte of input into the bit accumulator, or return from inflateBack()
    # with an error if there is no input available.
    PULLBYTE = lambda : None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        { \
PULL(); \
have -= 1
\
hold += (*next += 1) << bits; \
bits += 8
\
while 0:

    # Assure that there are at least n bits in the bit accumulator.  If there is
    # not enough available input to do that, then return from inflateBack() with
    # an error.
    NEEDBITS = lambda n: None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        { \
while bits < (n):
    \
PULLBYTE(); \
while 0:

    # Return the low n bits of the bit accumulator (n <= 16)
    BITS = lambda n: None
    (hold & ((1 << (n)) - 1))

# Remove n bits from the bit accumulator
DROPBITS = lambda n: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    { \
hold >>= (n); \
bits -= (n); \
while 0:

    # Remove zero to seven bits as needed to go to a byte boundary
    BYTEBITS = lambda : None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        { \
hold >>= bits & 7
\
bits -= bits & 7
\
while 0:

    # Assure that some output space is available, by writing out the window
    # if it's full.  If the write fails, return from inflateBack() with a
    # Z_BUF_ERROR.
    ROOM = lambda : None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        { \
if left == 0:
    { \
put = window
\
left = WSIZE
\
wrap = 1
\
if out(out_desc, put, left):
    { \
ret = Z_BUF_ERROR
\
raise GotoError('inf_leave')  # python does not do goto. we are sorry.
\
\
\
while 0:

    #
    # strm provides the memory allocation functions and window buffer on input,
    # and provides information on the unused input on return.  For Z_DATA_ERROR
    # returns, strm will also provide an error message.
    #
    # in() and out() are the call-back input and output functions.  When
    # inflateBack() needs more input, it calls in().  When inflateBack() has
    # filled the window with output, or when it completes with data in the
    # window, it calls out() to write out the data.  The application must not
    # change the provided input until in() is called again or inflateBack()
    # returns.  The application must not change the window/output buffer until
    # inflateBack() returns.
    #
    # in() and out() are called with a descriptor parameter provided in the
    # inflateBack() call.  This parameter can be a structure that provides the
    # information required to do the read or write, as well as accumulated
    # information on the input and output such as totals and check values.
    #
    # in() should return zero on failure.  out() should return non-zero on
    # failure.  If either in() or out() fails, than inflateBack() returns a
    # Z_BUF_ERROR.  strm->next_in can be checked for Z_NULL to see whether it
    # was in() or out() that caused in the error.  Otherwise,  inflateBack()
    # returns Z_STREAM_END on success, Z_DATA_ERROR for an deflate format
    # error, or Z_MEM_ERROR if it could not allocate memory for the state.
    # inflateBack() can also return Z_STREAM_ERROR if the input parameters
    # are not correct, i.e. strm is Z_NULL or the state was not initialized.
    def inflateBack9(strm, in, in_desc, out, out_desc) -> "int ZEXPORT":
        z_stream FAR *strm
in: "in_func" = None
void FAR *in_desc
out: "out_func" = None
void FAR *out_desc
    struct inflate_state FAR *state
    unsigned char FAR *next
    /* next input */
    unsigned char FAR *put
    /* next output */
    have: "unsigned" = None
    /* available input */
    left: "long" = None
    /* available output */
    mode: "inflate_mode" = None
    /* current inflate mode */
    lastblock: "int" = None
    /* True if processing last block */
    wrap: "int" = None
    /* True if the window has wrapped */
    write: "long" = None
    /* window write index */
    unsigned char FAR *window
    /* allocated sliding window, if needed */
    hold: "long" = None
    /* bit buffer */
    bits: "unsigned" = None
    /* bits in bit buffer */
    extra: "unsigned" = None
    /* extra bits needed */
    length: "long" = None
    /* literal or length of data to copy */
    offset: "long" = None
    /* distance back to copy string from */
    copy: "long" = None
    /* number of stored or match bytes to copy */
    unsigned char FAR *from
    /* where to copy match bytes from */
    code const FAR *lencode
    /* starting table for length/literal codes */
    code const FAR *distcode
    /* starting table for distance codes */
    lenbits: "unsigned" = None
    /* index bits for lencode */
    distbits: "unsigned" = None
    /* index bits for distcode */
    this: "code" = None
    /* current decoding table entry */
    last: "code" = None
    /* parent table entry */
    len: "unsigned" = None
    /* length to copy for repeats, bits to drop */
    ret: "int" = None
    /* return code */
    order = /* permutation of code lengths */
    from inffix9 import *  # noqa: F403 (it is fine)

    # Check that the strm exists and that the state was initialized
    if strm == Z_NULL or strm.state == Z_NULL:
        return Z_STREAM_ERROR
    state = (struct inflate_state FAR *)strm.state

    # Reset the state
    strm.msg = Z_NULL
    mode = TYPE
    lastblock = 0
    write = 0
    wrap = 0
    window = state.window
    next = strm.next_in
    have = next != Z_NULL ? strm.avail_in : 0
    hold = 0
    bits = 0
    put = window
    left = WSIZE
    lencode = Z_NULL
    distcode = Z_NULL

    # Inflate until end of block marked as last
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        match mode:
            case TYPE:
                # determine and dispatch block type
                if lastblock:
                    BYTEBITS()
                    mode = DONE
                    break
            NEEDBITS(3)
            lastblock = BITS(1)
            DROPBITS(1)
            match BITS(2):
                case 0:
                    /* stored block */
                Tracev((stderr, "inflate:     stored block%s\n", lastblock ? " (last)" : ""))
                mode = STORED
                break
                case 1:
                    /* fixed block */
                lencode = lenfix
                lenbits = 9
                distcode = distfix
                distbits = 5
                Tracev((stderr, "inflate:     fixed codes block%s\n", lastblock ? " (last)" : ""))
                mode = LEN
                /* decode codes */
                break
                case 2:
                    /* dynamic block */
                Tracev((stderr, "inflate:     dynamic codes block%s\n", lastblock ? " (last)" : ""))
                mode = TABLE
                break
                case 3:
                    strm.msg = (char *)"invalid block type"
                mode = BAD
            DROPBITS(2)
            break

            case STORED:
                # get and verify stored block length
                BYTEBITS(); /* go to byte boundary */
            NEEDBITS(32)
            if (hold & 0xffff) != ((hold >> 16) ^ 0xffff):
                strm.msg = (char *)"invalid stored block lengths"
                mode = BAD
                break
            length = hold & 0xffff
            Tracev((stderr, "inflate:       stored length %lu\n", length))
            INITBITS()

            # copy stored block from input to output
            while length != 0:
                copy = length
                PULL()
                ROOM()
                if copy > have:
                    copy = have
                if copy > left:
                    copy = left
                zmemcpy(put, next, copy)
                have -= copy
                next += copy
                left -= copy
                put += copy
                length -= copy
            Tracev((stderr, "inflate:       stored end\n"))
            mode = TYPE
            break

            case TABLE:
                # get dynamic table entries descriptor
                NEEDBITS(14)
            state.nlen = BITS(5) + 257
            DROPBITS(5)
            state.ndist = BITS(5) + 1
            DROPBITS(5)
            state.ncode = BITS(4) + 4
            DROPBITS(4)
            if state.nlen > 286:
                strm.msg = (char *)"too many length symbols"
                mode = BAD
                break
            Tracev((stderr, "inflate:       table sizes ok\n"))

            # get code length code lengths (not a typo)
            state.have = 0
            while state.have < state.ncode:
                NEEDBITS(3)
                state.lens[order[state.have += 1]] = BITS(3)
                DROPBITS(3)
            while state.have < 19:
                state.lens[order[state.have += 1]] = 0
            state.next = state.codes
            lencode = (code const FAR *)(state.next)
            lenbits = 7
            ret = inflate_table9(CODES, state.lens, 19, &(state.next), &(lenbits), state.work)
            if ret:
                strm.msg = (char *)"invalid code lengths set"
                mode = BAD
                break
            Tracev((stderr, "inflate:       code lengths ok\n"))

            # get length and distance code code lengths
            state.have = 0
            while state.have < state.nlen + state.ndist:
                while True:  # was: for(;;)  TODO(snake): figure out what this loop does
                    self = lencode[BITS(lenbits)]
                    if (self.bits) <= bits:
                        break
                    PULLBYTE()
                if self.val < 16:
                    NEEDBITS(self.bits)
                    DROPBITS(self.bits)
                    state.lens[state.have += 1] = self.val
                else:
                    if self.val == 16:
                        NEEDBITS(self.bits + 2)
                        DROPBITS(self.bits)
                        if state.have == 0:
                            strm.msg = (char *)"invalid bit length repeat"
                            mode = BAD
                            break
                        len = (state.lens[state.have - 1])
                        copy = 3 + BITS(2)
                        DROPBITS(2)
                    elif self.val == 17:
                        NEEDBITS(self.bits + 3)
                        DROPBITS(self.bits)
                        len = 0
                        copy = 3 + BITS(3)
                        DROPBITS(3)
                    else:
                        NEEDBITS(self.bits + 7)
                        DROPBITS(self.bits)
                        len = 0
                        copy = 11 + BITS(7)
                        DROPBITS(7)
                    if state.have + copy > state.nlen + state.ndist:
                        strm.msg = (char *)"invalid bit length repeat"
                        mode = BAD
                        break
                    while copy -= 1:
                        state.lens[state.have += 1] = len

            # handle error breaks in while
            if mode == BAD:
                break

            # build code tables
            state.next = state.codes
            lencode = (code const FAR *)(state.next)
            lenbits = 9
            ret = inflate_table9(LENS, state.lens, state.nlen, &(state.next), &(lenbits), state.work)
            if ret:
                strm.msg = (char *)"invalid literal/lengths set"
                mode = BAD
                break
            distcode = (code const FAR *)(state.next)
            distbits = 6
            ret = inflate_table9(DISTS, state.lens + state.nlen, state.ndist, &(state.next), &(distbits), state.work)
            if ret:
                strm.msg = (char *)"invalid distances set"
                mode = BAD
                break
            Tracev((stderr, "inflate:       codes ok\n"))
            mode = LEN

            case LEN:
                # get a literal, length, or end-of-block code
                while True:  # was: for(;;)  TODO(snake): figure out what this loop does
                    self = lencode[BITS(lenbits)]
                    if (self.bits) <= bits:
                        break
                    PULLBYTE()
            if self.op and (self.op & 0xf0) == 0:
                last = self
                while True:  # was: for(;;)  TODO(snake): figure out what this loop does
                    self = lencode[last.val +
                    (BITS(last.bits + last.op) >> last.bits)]
                    if (last.bits + self.bits) <= bits:
                        break
                    PULLBYTE()
                DROPBITS(last.bits)
            DROPBITS(self.bits)
            length = self.val

            # process literal
            if self.op == 0:
                Tracevv((stderr, self.val >= 0x20 and self.val < 0x7f ? "inflate:         literal '%c'\n" : "inflate:         literal 0x%02x\n", self.val))
                ROOM()
                *put += 1 = (length)
                left -= 1
                mode = LEN
                break

            # process end of block
            if self.op & 32:
                Tracevv((stderr, "inflate:         end of block\n"))
                mode = TYPE
                break

            # invalid code
            if self.op & 64:
                strm.msg = (char *)"invalid literal/length code"
                mode = BAD
                break

            # length code -- get extra bits, if any
            extra = (self.op) & 31
            if extra != 0:
                NEEDBITS(extra)
                length += BITS(extra)
                DROPBITS(extra)
            Tracevv((stderr, "inflate:         length %lu\n", length))

            # get distance code
            while True:  # was: for(;;)  TODO(snake): figure out what this loop does
                self = distcode[BITS(distbits)]
                if (self.bits) <= bits:
                    break
                PULLBYTE()
            if (self.op & 0xf0) == 0:
                last = self
                while True:  # was: for(;;)  TODO(snake): figure out what this loop does
                    self = distcode[last.val +
                    (BITS(last.bits + last.op) >> last.bits)]
                    if (last.bits + self.bits) <= bits:
                        break
                    PULLBYTE()
                DROPBITS(last.bits)
            DROPBITS(self.bits)
            if self.op & 64:
                strm.msg = (char *)"invalid distance code"
                mode = BAD
                break
            offset = self.val

            # get distance extra bits, if any
            extra = (self.op) & 15
            if extra != 0:
                NEEDBITS(extra)
                offset += BITS(extra)
                DROPBITS(extra)
            if offset > WSIZE - (wrap ? 0: left):
                strm.msg = (char *)"invalid distance too far back"
                mode = BAD
                break
            Tracevv((stderr, "inflate:         distance %lu\n", offset))

            # copy match from window to output
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                ROOM()
                copy = WSIZE - offset
                if copy < left:
                    from = put + copy
                    copy = left - copy
                else:
                    from = put - offset
                    copy = left
                if copy > length:
                    copy = length
                length -= copy
                left -= copy
                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    *put += 1 = *from += 1
                if not (copy -= 1): break  # end of do-while
            if not (length != 0): break  # end of do-while
            break

            case DONE:
                # inflate stream terminated properly -- write leftover output
                ret = Z_STREAM_END
            if left < WSIZE:
                if out(out_desc, window, (WSIZE - left)):
                    ret = Z_BUF_ERROR
            raise GotoError('inf_leave')  # python does not do goto. we are sorry.

            case BAD:
                ret = Z_DATA_ERROR
            raise GotoError('inf_leave')  # python does not do goto. we are sorry.

            case _:
                /* can't happen, but makes compilers happy */
            ret = Z_STREAM_ERROR
            raise GotoError('inf_leave')  # python does not do goto. we are sorry.

    # Return unused input
    inf_leave:
        pass  # TODO(snake): port the rest of this
    strm.next_in = next
    strm.avail_in = have
    return ret

def inflateBack9End(strm) -> "int ZEXPORT":
    z_stream FAR *strm
    if strm == Z_NULL or strm.state == Z_NULL or strm.zfree == (free_func)0:
        return Z_STREAM_ERROR
    ZFREE(strm, strm.state)
    strm.state = Z_NULL
    Tracev((stderr, "inflate: end\n"))
    return Z_OK

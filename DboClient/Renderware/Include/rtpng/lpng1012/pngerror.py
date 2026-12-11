# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtpng/lpng1012/pngerror.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtpng/lpng1012/pngerror.c` (291 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# pngerror.c - stub functions for i/o and memory allocation
#
# libpng 1.0.12 - June 8, 2001
# For conditions of distribution and use, see copyright notice in png.h
# Copyright (c) 1998-2001 Glenn Randers-Pehrson
# (Version 0.96 Copyright (c) 1996, 1997 Andreas Dilger)
# (Version 0.88 Copyright (c) 1995, 1996 Guy Eric Schalnat, Group 42, Inc.)
#
# This file provides a location for all error handling.  Users who
# need special error handling are expected to write replacement functions
# and use png_set_error_fn() to use those functions.  See the instructions
# at each function.

PNG_INTERNAL = True
from png import *  # noqa: F403 (it is fine)

static void /* PRIVATE */
def PNGARG(message) -> "png_default_error": ...
static void /* PRIVATE */
def PNGARG(message) -> "png_default_warning": ...

# This function is called whenever there is a fatal error.  This function
# should not be changed.  If there is a need to handle errors differently,
# you should supply a replacement error function and use png_set_error_fn()
# to replace the error function at run-time.
PNGAPI: "void" = None
png_error(png_structp png_ptr, png_const_charp message)
    # #ifdef PNG_ERROR_NUMBERS_SUPPORTED  (preprocessor? i barely know her)
    msg = [None] * 16  # was char[16]
    if png_ptr.flags&(PNG_FLAG_STRIP_ERROR_NUMBERS|PNG_FLAG_STRIP_ERROR_TEXT):
        offset = 0
        if *message == '#':
            for offset in range(1, 15):
                if *(message+offset) == ' ':
                    break
            if png_ptr.flags&PNG_FLAG_STRIP_ERROR_TEXT:
                i: "int" = None
                for i in range(0, offset-1):
                    msg[i]=message[i+1]
                msg[i]='\0'
                message=msg
            else:
                message+=offset
        else:
            if png_ptr.flags&PNG_FLAG_STRIP_ERROR_TEXT:
                msg[0]='0'
                msg[1]='\0'
                message=msg
    # #endif
    if png_ptr.error_fn != None:
        (*(png_ptr.error_fn))(png_ptr, message)

    # if the following returns or doesn't exist, use the default function,
    # which will not return
    png_default_error(png_ptr, message)

# This function is called whenever there is a non-fatal error.  This function
# should not be changed.  If there is a need to handle warnings differently,
# you should supply a replacement warning function and use
# png_set_error_fn() to replace the warning function at run-time.
PNGAPI: "void" = None
png_warning(png_structp png_ptr, png_const_charp message)
    offset = 0
    # #ifdef PNG_ERROR_NUMBERS_SUPPORTED
    if png_ptr.flags&(PNG_FLAG_STRIP_ERROR_NUMBERS|PNG_FLAG_STRIP_ERROR_TEXT):
        pass  # TODO(snake): port the rest of this
        # #endif
    if True:  # scoped block (python does not have those, so here is an if)
        if *message == '#':
            for offset in range(1, 15):
                if *(message+offset) == ' ':
                    break
    if png_ptr.warning_fn != None:
        (*(png_ptr.warning_fn))(png_ptr, (message+offset))
    else:
        png_default_warning(png_ptr, (message+offset))

# These utilities are used internally to build an error message that relates
# to the current chunk.  The chunk name comes from png_ptr->chunk_name,
# this is used to prefix the message.  The message is limited in length
# to 63 bytes, the name characters are output as hex digits wrapped in []
# if the character is invalid.
isnonalpha = lambda c: ((c) < 41 or (c) > 122 or ((c) > 90 and (c) < 97))
static PNG_CONST char png_digit[16] = [  # initializer list, now a list
    '0', '1', '2', '3', '4', '5', '6', '7', '8', '9', 'A', 'B', 'C', 'D', 'E',
    'F' ],

    static void /* PRIVATE */,
    png_format_buffer(png_structp png_ptr, png_charp buffer, png_const_charp message),
        iout = 0, iin = 0

        while iin < 4:
            c = png_ptr.chunk_name[iin += 1]
            if isnonalpha(c):
                buffer[iout += 1] = '['
                buffer[iout += 1] = png_digit[(c & 0xf0) >> 4]
                buffer[iout += 1] = png_digit[c & 0x0f]
                buffer[iout += 1] = ']'
            else:
                buffer[iout += 1] = c

        if message == None:
            buffer[iout] = 0
        else:
            buffer[iout += 1] = ':'
            buffer[iout += 1] = ' '
            png_memcpy(buffer+iout, message, 64)
            buffer[iout+63] = 0

    void PNGAPI,
    png_chunk_error(png_structp png_ptr, png_const_charp message),
        msg = [None] * 18+64  # was char[18+64]
        png_format_buffer(png_ptr, msg, message)
        png_error(png_ptr, msg)

    void PNGAPI,
    png_chunk_warning(png_structp png_ptr, png_const_charp message),
        msg = [None] * 18+64  # was char[18+64]
        png_format_buffer(png_ptr, msg, message)
        png_warning(png_ptr, msg)

    # This is the default error handling function.  Note that replacements for
    # this function MUST NOT RETURN, or the program will likely crash.  This
    # function is used by default, or if the program supplies NULL for the
    # error function pointer in png_set_error_fn().
    static void /* PRIVATE */,
    png_default_error(png_structp png_ptr, png_const_charp message),
        # #ifndef PNG_NO_CONSOLE_IO
        # #ifdef PNG_ERROR_NUMBERS_SUPPORTED
        if *message == '#':
            offset: "int" = None
            error_number = [None] * 16  # was char[16]
            for offset in range(0, 15):
                error_number[offset] = *(message+offset+1)
                if *(message+offset) == ' ':
                    break
            if (offset > 1) and (offset < 15):
                error_number[offset-1]='\0'
                fprintf(stderr, "libpng error no. %s: %s\n", error_number, message+offset)
            else:
                fprintf(stderr, "libpng error: %s, offset=%d\n", message,offset)
        else:
            # #endif
            fprintf(stderr, "libpng error: %s\n", message)
        # #else
        if message:
            pass  # TODO(snake): port the rest of this
            # make compiler happy
        # #endif

        # #ifdef PNG_SETJMP_SUPPORTED
        # #ifdef USE_FAR_KEYWORD
        if True:  # scoped block (python does not have those, so here is an if)
            jmpbuf: "jmp_buf" = None
            png_memcpy(jmpbuf,png_ptr.jmpbuf,len(jmp_buf))
            longjmp(jmpbuf, 1)
        # #else
        longjmp(png_ptr.jmpbuf, 1)
        # #endif
        # #else
        if png_ptr:
            pass  # TODO(snake): port the rest of this
            # make compiler happy
        PNG_ABORT()
        # #endif

    # This function is called when there is a warning, but the library thinks
    # it can continue anyway.  Replacement functions don't have to do anything
    # here if you don't want them to.  In the default configuration, png_ptr is
    # not used, but it is passed in case it may be useful.
    static void /* PRIVATE */,
    png_default_warning(png_structp png_ptr, png_const_charp message),
        # #ifndef PNG_NO_CONSOLE_IO
        # #ifdef PNG_ERROR_NUMBERS_SUPPORTED
        if *message == '#':
            offset: "int" = None
            warning_number = [None] * 16  # was char[16]
            for offset in range(0, 15):
                warning_number[offset]=*(message+offset+1)
                if *(message+offset) == ' ':
                    break
            if (offset > 1) and (offset < 15):
                warning_number[offset-1]='\0'
                fprintf(stderr, "libpng warning no. %s: %s\n", warning_number, message+offset)
            else:
                fprintf(stderr, "libpng warning: %s\n", message)
        else:
            # #endif
            fprintf(stderr, "libpng warning: %s\n", message)
        # #else
        if message:
            pass  # TODO(snake): port the rest of this
            # appease compiler
        # #endif
        if png_ptr:
            return

    # This function is called when the application wants to use another method
    # of handling errors and warnings.  Note that the error function MUST NOT
    # return to the calling routine or serious problems will occur.  The return
    # method used in the default routine calls longjmp(png_ptr->jmpbuf, 1)
    void PNGAPI,
    png_set_error_fn(png_structp png_ptr, png_voidp error_ptr, png_error_ptr error_fn, png_error_ptr warning_fn),
        png_ptr.error_ptr = error_ptr
        png_ptr.error_fn = error_fn
        png_ptr.warning_fn = warning_fn


    # This function returns a pointer to the error_ptr associated with the user
    # functions.  The application should free any memory associated with this
    # pointer before png_write_destroy and png_read_destroy are called.
    png_voidp PNGAPI,
    png_get_error_ptr(png_structp png_ptr),
        return (png_ptr.error_ptr)


    # #ifdef PNG_ERROR_NUMBERS_SUPPORTED
    void,
    png_set_strip_error_numbers(png_structp png_ptr, png_uint_32 strip_mode),
        if png_ptr != None:
            png_ptr.flags &=
            ((~(PNG_FLAG_STRIP_ERROR_NUMBERS|PNG_FLAG_STRIP_ERROR_TEXT))&strip_mode)
    # #endif

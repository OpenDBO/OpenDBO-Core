# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtpng/lpng1012/pngmem.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtpng/lpng1012/pngmem.c` (532 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# pngmem.c - stub functions for memory allocation
#
# libpng 1.0.12 - June 8, 2001
# For conditions of distribution and use, see copyright notice in png.h
# Copyright (c) 1998-2001 Glenn Randers-Pehrson
# (Version 0.96 Copyright (c) 1996, 1997 Andreas Dilger)
# (Version 0.88 Copyright (c) 1995, 1996 Guy Eric Schalnat, Group 42, Inc.)
#
# This file provides a location for all memory allocation.  Users who
# need special memory handling are expected to supply replacement
# functions for png_malloc() and png_free(), and to use
# png_create_read_struct_2() and png_create_write_struct_2() to
# identify the replacement functions.

PNG_INTERNAL = True
from png import *  # noqa: F403 (it is fine)

# Borland DOS special memory handler
# #if defined(__TURBOC__) && !defined(_Windows) && !defined(__FLAT__)  (preprocessor? i barely know her)
# if you change this, be sure to change the one in png.h also

# Allocate memory for a png_struct.  The malloc and memset can be replaced
# by a single call to calloc() if this is thought to improve performance.
png_voidp /* PRIVATE */
png_create_struct(int type)
    # #ifdef PNG_USER_MEM_SUPPORTED
    return (png_create_struct_2(type, None, None))

# Alternate version of png_create_struct, for use with user-defined malloc.
png_voidp /* PRIVATE */
png_create_struct_2(int type, png_malloc_ptr malloc_fn, png_voidp mem_ptr)
    # #endif /* PNG_USER_MEM_SUPPORTED */
    size: "png_size_t" = None
    struct_ptr: "png_voidp" = None

    if type == PNG_STRUCT_INFO:
        size = len(png_info)
    elif type == PNG_STRUCT_PNG:
        size = len(png_struct)
    else:
        return (None)

    # #ifdef PNG_USER_MEM_SUPPORTED
    if malloc_fn != None:
        if mem_ptr != None:
            dummy_struct: "png_struct" = None
            png_ptr = &dummy_struct
            png_ptr.mem_ptr=mem_ptr
            struct_ptr = (*(malloc_fn))(png_ptr, size)
        else:
            struct_ptr = (*(malloc_fn))(None, size)
        if struct_ptr != None:
            png_memset(struct_ptr, 0, size)
        return (struct_ptr)
    # #endif /* PNG_USER_MEM_SUPPORTED */
    if (struct_ptr = farmalloc(size)) != None:
        png_memset(struct_ptr, 0, size)
    return (struct_ptr)


# Free memory allocated by a png_create_struct() call
void /* PRIVATE */
png_destroy_struct(png_voidp struct_ptr)
    # #ifdef PNG_USER_MEM_SUPPORTED
    png_destroy_struct_2(struct_ptr, None, None)

# Free memory allocated by a png_create_struct() call
void /* PRIVATE */
png_destroy_struct_2(png_voidp struct_ptr, png_free_ptr free_fn, png_voidp mem_ptr)
    # #endif
    if struct_ptr != None:
        # #ifdef PNG_USER_MEM_SUPPORTED
        if free_fn != None:
            dummy_struct: "png_struct" = None
            png_ptr = &dummy_struct
            png_ptr.mem_ptr=mem_ptr
            (*(free_fn))(png_ptr, struct_ptr)
            return
        # #endif /* PNG_USER_MEM_SUPPORTED */
        farfree (struct_ptr)

# Allocate memory.  For reasonable files, size should never exceed
# 64K.  However, zlib may allocate more then 64K if you don't tell
# it not to.  See zconf.h and png.h for more information. zlib does
# need to allocate exactly 64K, so whatever you call here must
# have the ability to do that.
#
# Borland seems to have a problem in DOS mode for exactly 64K.
# It gives you a segment with an offset of 8 (perhaps to store its
# memory stuff).  zlib doesn't like this at all, so we have to
# detect and deal with it.  This code should not be needed in
# Windows or OS/2 modes, and only in 16 bit mode.  This code has
# been updated by Alexander Lehmann for version 0.89 to waste less
# memory.
#
# Note that we can't use png_size_t for the "size" declaration,
# since on some systems a png_size_t is a 16-bit quantity, and as a
# result, we would be truncating potentially larger memory requests
# (which should cause a fatal error) and introducing major problems.
PNGAPI: "png_voidp" = None
png_malloc(png_structp png_ptr, png_uint_32 size)
    # #ifndef PNG_USER_MEM_SUPPORTED
    ret: "png_voidp" = None
    # #endif
    if png_ptr == None or size == 0:
        return (None)

    # #ifdef PNG_USER_MEM_SUPPORTED
    if png_ptr.malloc_fn != None:
        ret = ((*(png_ptr.malloc_fn))(png_ptr, size))
        if ret == None:
            png_error(png_ptr, "Out of memory!")
        return (ret)
    else:
        return png_malloc_default(png_ptr, size)

PNGAPI: "png_voidp" = None
png_malloc_default(png_structp png_ptr, png_uint_32 size)
    ret: "png_voidp" = None
    # #endif /* PNG_USER_MEM_SUPPORTED */

    # #ifdef PNG_MAX_MALLOC_64K
    if size > (png_uint_32)65536:
        png_error(png_ptr, "Cannot Allocate > 64K")
    # #endif

    if size == (png_uint_32)65536:
        if png_ptr.offset_table == None:
            # try to see if we need to do any of this fancy stuff
            ret = farmalloc(size)
            if ret == None or (ret & 0xffff):
                num_blocks: "int" = None
                total_size: "png_uint_32" = None
                table: "png_bytep" = None
                i: "int" = None
                png_byte huge * hptr

                if ret != None:
                    farfree(ret)
                    ret = None

                if png_ptr.zlib_window_bits > 14:
                    num_blocks = (1 << (png_ptr.zlib_window_bits - 14))
                else:
                    num_blocks = 1
                if png_ptr.zlib_mem_level >= 7:
                    num_blocks += (1 << (png_ptr.zlib_mem_level - 7))
                else:
                    num_blocks += 1

                total_size = ((png_uint_32)65536) * num_blocks+16

                table = farmalloc(total_size)

                if table == None:
                    png_error(png_ptr, "Out Of Memory."); /* Note "O" and "M" */

                if table & 0xfff0:
                    png_error(png_ptr, "Farmalloc didn't return normalized pointer")

                png_ptr.offset_table = table
                png_ptr.offset_table_ptr = farmalloc(num_blocks * len(png_bytep))

                if png_ptr.offset_table_ptr == None:
                    png_error(png_ptr, "Out Of memory.")

                hptr = (png_byte huge *)table
                if hptr & 0xf:
                    hptr = (png_byte huge *)((hptr) & 0xfffffff0)
                    hptr = hptr + 16
                    /* "hptr += 16L" fails on Turbo C += 1 3.0 */
                for i in range(0, num_blocks):
                    png_ptr.offset_table_ptr[i] = hptr
                    hptr = hptr + (png_uint_32)65536; /* "+=" fails on TC += 13.0 */

                png_ptr.offset_table_number = num_blocks
                png_ptr.offset_table_count = 0
                png_ptr.offset_table_count_free = 0

        if png_ptr.offset_table_count >= png_ptr.offset_table_number:
            png_error(png_ptr, "Out of Memory.")

        ret = png_ptr.offset_table_ptr[png_ptr.offset_table_count += 1]
    else:
        ret = farmalloc(size)

    if ret == None:
        png_error(png_ptr, "Out of memory."); /* Note "o" and "m" */

    return (ret)

# free a pointer allocated by png_malloc().  In the default
# configuration, png_ptr is not used, but is passed in case it
# is needed.  If ptr is NULL, return without taking any action.
PNGAPI: "void" = None
png_free(png_structp png_ptr, png_voidp ptr)
    if png_ptr == None or ptr == None:
        return

    # #ifdef PNG_USER_MEM_SUPPORTED
    if png_ptr.free_fn != None:
        (*(png_ptr.free_fn))(png_ptr, ptr)
        return
    else:
        png_free_default(png_ptr, ptr)

PNGAPI: "void" = None
png_free_default(png_structp png_ptr, png_voidp ptr)
    # #endif /* PNG_USER_MEM_SUPPORTED */

    if png_ptr.offset_table != None:
        i: "int" = None

        for i in range(0, png_ptr.offset_table_count):
            if ptr == png_ptr.offset_table_ptr[i]:
                ptr = None
                png_ptr.offset_table_count_free += 1
                break
        if png_ptr.offset_table_count_free == png_ptr.offset_table_count:
            farfree(png_ptr.offset_table)
            farfree(png_ptr.offset_table_ptr)
            png_ptr.offset_table = None
            png_ptr.offset_table_ptr = None

    if ptr != None:
        farfree(ptr)

# #else /* Not the Borland DOS special memory handler */

# Allocate memory for a png_struct or a png_info.  The malloc and
# memset can be replaced by a single call to calloc() if this is thought
# to improve performance noticably.
png_voidp /* PRIVATE */
png_create_struct(int type)
    # #ifdef PNG_USER_MEM_SUPPORTED
    return (png_create_struct_2(type, None, None))

# Allocate memory for a png_struct or a png_info.  The malloc and
# memset can be replaced by a single call to calloc() if this is thought
# to improve performance noticably.
png_voidp /* PRIVATE */
png_create_struct_2(int type, png_malloc_ptr malloc_fn, png_voidp mem_ptr)
    # #endif /* PNG_USER_MEM_SUPPORTED */
    size: "png_size_t" = None
    struct_ptr: "png_voidp" = None

    if type == PNG_STRUCT_INFO:
        size = len(png_info)
    elif type == PNG_STRUCT_PNG:
        size = len(png_struct)
    else:
        return (None)

    # #ifdef PNG_USER_MEM_SUPPORTED
    if malloc_fn != None:
        if mem_ptr != None:
            dummy_struct: "png_struct" = None
            png_ptr = &dummy_struct
            png_ptr.mem_ptr=mem_ptr
            struct_ptr = (*(malloc_fn))(png_ptr, size)
        else:
            struct_ptr = (*(malloc_fn))(None, size)
        if struct_ptr != None:
            png_memset(struct_ptr, 0, size)
        return (struct_ptr)
    # #endif /* PNG_USER_MEM_SUPPORTED */

    # #if defined(__TURBOC__) && !defined(__FLAT__)
    if (struct_ptr = farmalloc(size)) != None:
        # #else
        # #if defined(_MSC_VER) && defined(MAXSEG_64K)
        if (struct_ptr = halloc(size,1)) != None:
            # #else
            if (struct_ptr = malloc(size)) != None:
                pass  # TODO(snake): port the rest of this
                # #endif
                # #endif
            if True:  # scoped block (python does not have those, so here is an if)
                png_memset(struct_ptr, 0, size)

    return (struct_ptr)


# Free memory allocated by a png_create_struct() call
void /* PRIVATE */
png_destroy_struct(png_voidp struct_ptr)
    # #ifdef PNG_USER_MEM_SUPPORTED
    png_destroy_struct_2(struct_ptr, None, None)

# Free memory allocated by a png_create_struct() call
void /* PRIVATE */
png_destroy_struct_2(png_voidp struct_ptr, png_free_ptr free_fn, png_voidp mem_ptr)
    # #endif /* PNG_USER_MEM_SUPPORTED */
    if struct_ptr != None:
        # #ifdef PNG_USER_MEM_SUPPORTED
        if free_fn != None:
            dummy_struct: "png_struct" = None
            png_ptr = &dummy_struct
            png_ptr.mem_ptr=mem_ptr
            (*(free_fn))(png_ptr, struct_ptr)
            return
        # #endif /* PNG_USER_MEM_SUPPORTED */
        # #if defined(__TURBOC__) && !defined(__FLAT__)
        farfree(struct_ptr)
        # #else
        # #if defined(_MSC_VER) && defined(MAXSEG_64K)
        hfree(struct_ptr)
        # #else
        free(struct_ptr)
        # #endif
        # #endif


# Allocate memory.  For reasonable files, size should never exceed
# 64K.  However, zlib may allocate more then 64K if you don't tell
# it not to.  See zconf.h and png.h for more information.  zlib does
# need to allocate exactly 64K, so whatever you call here must
# have the ability to do that.

PNGAPI: "png_voidp" = None
png_malloc(png_structp png_ptr, png_uint_32 size)
    ret: "png_voidp" = None
    if png_ptr == None or size == 0:
        return (None)

    # #ifdef PNG_USER_MEM_SUPPORTED
    if png_ptr.malloc_fn != None:
        ret = ((*(png_ptr.malloc_fn))(png_ptr, size))
        if ret == None:
            png_error(png_ptr, "Out of Memory!")
        return (ret)
    else:
        return (png_malloc_default(png_ptr, size))
png_voidp /* PRIVATE */
png_malloc_default(png_structp png_ptr, png_uint_32 size)
    ret: "png_voidp" = None
    # #endif /* PNG_USER_MEM_SUPPORTED */

    # #ifdef PNG_MAX_MALLOC_64K
    if size > (png_uint_32)65536:
        png_error(png_ptr, "Cannot Allocate > 64K")
    # #endif

    # #if defined(__TURBOC__) && !defined(__FLAT__)
    ret = farmalloc(size)
    # #else
    # #if defined(_MSC_VER) && defined(MAXSEG_64K)
    ret = halloc(size, 1)
    # #else
    ret = malloc(size)
    # #endif
    # #endif

    if ret == None:
        png_error(png_ptr, "Out of Memory")

    return (ret)

# Free a pointer allocated by png_malloc().  If ptr is NULL, return
# without taking any action.
PNGAPI: "void" = None
png_free(png_structp png_ptr, png_voidp ptr)
    if png_ptr == None or ptr == None:
        return

    # #ifdef PNG_USER_MEM_SUPPORTED
    if png_ptr.free_fn != None:
        (*(png_ptr.free_fn))(png_ptr, ptr)
        return
    else:
        png_free_default(png_ptr, ptr)
void /* PRIVATE */
png_free_default(png_structp png_ptr, png_voidp ptr)
    if png_ptr == None or ptr == None:
        return

    # #endif /* PNG_USER_MEM_SUPPORTED */

    # #if defined(__TURBOC__) && !defined(__FLAT__)
    farfree(ptr)
    # #else
    # #if defined(_MSC_VER) && defined(MAXSEG_64K)
    hfree(ptr)
    # #else
    free(ptr)
    # #endif
    # #endif

# #endif /* Not Borland DOS special memory handler */

png_voidp /* PRIVATE */
png_memcpy_check (png_structp png_ptr, png_voidp s1, png_voidp s2, png_uint_32 length)
    size: "png_size_t" = None

    size = length
    if size != length:
        png_error(png_ptr,"Overflow in png_memcpy_check.")

    return (png_memcpy (s1, s2, size))

png_voidp /* PRIVATE */
png_memset_check (png_structp png_ptr, png_voidp s1, int value, png_uint_32 length)
    size: "png_size_t" = None

    size = length
    if size != length:
        png_error(png_ptr,"Overflow in png_memset_check.")

    return (png_memset (s1, value, size))


# #ifdef PNG_USER_MEM_SUPPORTED
# This function is called when the application wants to use another method
# of allocating and freeing memory.
PNGAPI: "void" = None
png_set_mem_fn(png_structp png_ptr, png_voidp mem_ptr, png_malloc_ptr malloc_fn, png_free_ptr free_fn)
    png_ptr.mem_ptr = mem_ptr
    png_ptr.malloc_fn = malloc_fn
    png_ptr.free_fn = free_fn

# This function returns a pointer to the mem_ptr associated with the user
# functions.  The application should free any memory associated with this
# pointer before png_write_destroy and png_read_destroy are called.
PNGAPI: "png_voidp" = None
png_get_mem_ptr(png_structp png_ptr)
    return (png_ptr.mem_ptr)
# #endif /* PNG_USER_MEM_SUPPORTED */

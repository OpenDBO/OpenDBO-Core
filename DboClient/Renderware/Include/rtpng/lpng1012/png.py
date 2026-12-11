# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtpng/lpng1012/png.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtpng/lpng1012/png.c` (732 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# png.c - location for general purpose libpng functions
#
# libpng version 1.0.12 - June 8, 2001
# Copyright (c) 1998-2001 Glenn Randers-Pehrson
# (Version 0.96 Copyright (c) 1996, 1997 Andreas Dilger)
# (Version 0.88 Copyright (c) 1995, 1996 Guy Eric Schalnat, Group 42, Inc.)
#

PNG_INTERNAL = True
PNG_NO_EXTERN = True
from png import *  # noqa: F403 (it is fine)

# Generate a compiler error if there is an old png.h in the search path.
Your_png_h_is_not_version_1_0_12 = version_1_0_12

# Version information for C files.  This had better match the version
# string defined in png.h.

# #ifdef PNG_USE_GLOBAL_ARRAYS  (preprocessor? i barely know her)
# png_libpng_ver was changed to a function in version 1.0.5c
png_libpng_ver = "1.0.12"

# png_sig was changed to a function in version 1.0.5c
# Place to hold the signature string for a PNG file.
const png_byte FARDATA png_sig[8] = [137, 80, 78, 71, 13, 10, 26, 10]

# Invoke global declarations for constant strings for known chunk types
PNG_IHDR
PNG_IDAT
PNG_IEND
PNG_PLTE
PNG_bKGD
PNG_cHRM
PNG_gAMA
PNG_hIST
PNG_iCCP
PNG_iTXt
PNG_oFFs
PNG_pCAL
PNG_sCAL
PNG_pHYs
PNG_sBIT
PNG_sPLT
PNG_sRGB
PNG_tEXt
PNG_tIME
PNG_tRNS
PNG_zTXt

# arrays to facilitate easy interlacing - use pass (0 - 6) as index

# start of interlace block
const int FARDATA png_pass_start[] = [0, 4, 0, 2, 0, 1, 0]

# offset to next interlace block
const int FARDATA png_pass_inc[] = [8, 8, 4, 4, 2, 2, 1]

# start of interlace block in the y direction
const int FARDATA png_pass_ystart[] = [0, 0, 4, 0, 2, 0, 1]

# offset to next interlace block in the y direction
const int FARDATA png_pass_yinc[] = [8, 8, 8, 4, 4, 2, 2]

# width of interlace block (used in assembler routines only)
# #ifdef PNG_HAVE_ASSEMBLER_COMBINE_ROW
const int FARDATA png_pass_width[] = [8, 4, 4, 2, 2, 1, 1]
# #endif

# Height of interlace block.  This is not currently used - if you need
# it, uncomment it here and in png.h
# const int FARDATA png_pass_height[] = {8, 8, 4, 4, 2, 2, 1};

# Mask to determine which pixels are valid in a pass
const int FARDATA png_pass_mask[] = [0x80, 0x08, 0x88, 0x22, 0xaa, 0x55, 0xff]

# Mask to determine which pixels to overwrite while displaying
const int FARDATA png_pass_dsp_mask[]
= [0xff, 0x0f, 0xff, 0x33, 0xff, 0x55, 0xff]

# #endif

# Tells libpng that we have already handled the first "num_bytes" bytes
# of the PNG file signature.  If the PNG data is embedded into another
# stream we can set num_bytes = 8 so that libpng will not attempt to read
# or write any of the magic bytes before it starts on the IHDR.

PNGAPI: "void" = None
png_set_sig_bytes(png_structp png_ptr, int num_bytes)
    png_debug(1, "in png_set_sig_bytes\n")
    if num_bytes > 8:
        png_error(png_ptr, "Too many bytes for PNG signature.")

    png_ptr.sig_bytes = (num_bytes < 0 ? 0 : num_bytes)

# Checks whether the supplied bytes match the PNG signature.  We allow
# checking less than the full 8-byte signature so that those apps that
# already read the first few bytes of a file to determine the file type
# can simply check the remaining bytes for extra assurance.  Returns
# an integer less than, equal to, or greater than zero if sig is found,
# respectively, to be less than, to match, or be greater than the correct
# PNG signature (this is the same behaviour as strcmp, memcmp, etc).
PNGAPI: "int" = None
png_sig_cmp(png_bytep sig, png_size_t start, png_size_t num_to_check)
    png_signature = [137, 80, 78, 71, 13, 10, 26, 10]
    if num_to_check > 8:
        num_to_check = 8
    elif num_to_check < 1:
        return (0)

    if start > 7:
        return (0)

    if start + num_to_check > 8:
        num_to_check = 8 - start

    return ((png_memcmp(sig[start], png_signature[start], num_to_check)))

# (Obsolete) function to check signature bytes.  It does not allow one
# to check a partial signature.  This function might be removed in the
# future - use png_sig_cmp().  Returns true (nonzero) if the file is a PNG.
PNGAPI: "int" = None
png_check_sig(png_bytep sig, int num)
    return ((int)not png_sig_cmp(sig, (png_size_t)0, num))

# Function to allocate memory for zlib and clear it to 0.
voidpf /* PRIVATE */
png_zalloc(voidpf png_ptr, uInt items, uInt size)
    num_bytes = items * size
    ptr = png_malloc(png_ptr, num_bytes)

    # #ifndef PNG_NO_ZALLOC_ZERO
    if num_bytes > (png_uint_32)0x8000:
        png_memset(ptr, 0, (png_size_t)0x8000)
        png_memset(ptr + (png_size_t)0x8000, 0, (num_bytes - (png_uint_32)0x8000))
    else:
        png_memset(ptr, 0, num_bytes)
    # #endif
    return (ptr)

# function to free memory for zlib
void /* PRIVATE */
png_zfree(voidpf png_ptr, voidpf ptr)
    png_free(png_ptr, ptr)

# Reset the CRC variable to 32 bits of 1's.  Care must be taken
# in case CRC is > 32 bits to leave the top bits 0.
void /* PRIVATE */
png_reset_crc(png_structp png_ptr)
    png_ptr.crc = crc32(0, Z_NULL, 0)

# Calculate the CRC over a section of data.  We can only pass as
# much data to this routine as the largest single buffer size.  We
# also check that this data will actually be used before going to the
# trouble of calculating it.
void /* PRIVATE */
png_calculate_crc(png_structp png_ptr, png_bytep ptr, png_size_t length)
    need_crc = 1

    if png_ptr.chunk_name[0] & 0x20:
        /* ancillary */
        if (png_ptr.flags & PNG_FLAG_CRC_ANCILLARY_MASK) == (PNG_FLAG_CRC_ANCILLARY_USE | PNG_FLAG_CRC_ANCILLARY_NOWARN):
            need_crc = 0
    else:
        /* critical */
        if png_ptr.flags & PNG_FLAG_CRC_CRITICAL_IGNORE:
            need_crc = 0

    if need_crc:
        png_ptr.crc = crc32(png_ptr.crc, ptr, length)

# Allocate the memory for an info_struct for the application.  We don't
# really need the png_ptr, but it could potentially be useful in the
# future.  This should be used in favour of malloc(sizeof(png_info))
# and png_info_init() so that applications that want to use a shared
# libpng don't have to be recompiled if png_info changes size.
PNGAPI: "png_infop" = None
png_create_info_struct(png_structp png_ptr)
    info_ptr: "png_infop" = None

    png_debug(1, "in png_create_info_struct\n")
    if png_ptr == None:
        return (None)
    # #ifdef PNG_USER_MEM_SUPPORTED
    if (info_ptr = png_create_struct_2(PNG_STRUCT_INFO, png_ptr.malloc_fn, png_ptr.mem_ptr)) != None:
        # #else
        if (info_ptr = png_create_struct(PNG_STRUCT_INFO)) != None:
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            png_info_init_3(info_ptr, len(png_info))

    return (info_ptr)

# This function frees the memory associated with a single info struct.
# Normally, one would use either png_destroy_read_struct() or
# png_destroy_write_struct() to free an info struct, but this may be
# useful for some applications.
PNGAPI: "void" = None
png_destroy_info_struct(png_structp png_ptr, png_infopp info_ptr_ptr)
    info_ptr = None

    png_debug(1, "in png_destroy_info_struct\n")
    if info_ptr_ptr != None:
        info_ptr = *info_ptr_ptr

    if info_ptr != None:
        png_info_destroy(png_ptr, info_ptr)

        # #ifdef PNG_USER_MEM_SUPPORTED
        png_destroy_struct_2(info_ptr, png_ptr.free_fn, png_ptr.mem_ptr)
        # #else
        png_destroy_struct(info_ptr)
        # #endif
        *info_ptr_ptr = None

# Initialize the info structure.  This is now an internal function (0.89)
# and applications using it are urged to use png_create_info_struct()
# instead.
# #undef png_info_init
PNGAPI: "void" = None
png_info_init(png_infop info_ptr)
    # We only come here via pre-1.0.12-compiled applications
    png_info_init_3(info_ptr, 0)

PNGAPI: "void" = None
png_info_init_3(png_infopp ptr_ptr, png_size_t png_info_struct_size)
    info_ptr = *ptr_ptr

    png_debug(1, "in png_info_init_3\n")

    if len(png_info) > png_info_struct_size:
        png_destroy_struct(info_ptr)
        info_ptr = png_create_struct(PNG_STRUCT_INFO)
        *ptr_ptr = info_ptr

    # set everything to 0
    png_memset(info_ptr, 0, len(png_info))

# #ifdef PNG_FREE_ME_SUPPORTED
PNGAPI: "void" = None
png_data_freer(png_structp png_ptr, png_infop info_ptr, int freer, png_uint_32 mask)
    png_debug(1, "in png_data_freer\n")
    if png_ptr == None or info_ptr == None:
        return
    if freer == PNG_DESTROY_WILL_FREE_DATA:
        info_ptr.free_me |= mask
    elif freer == PNG_USER_WILL_FREE_DATA:
        info_ptr.free_me &= ~mask
    else:
        png_warning(png_ptr, "Unknown freer parameter in png_data_freer.")
# #endif

PNGAPI: "void" = None
png_free_data(png_structp png_ptr, png_infop info_ptr, png_uint_32 mask, int num)
    png_debug(1, "in png_free_data\n")
    if png_ptr == None or info_ptr == None:
        return

    # #if defined(PNG_TEXT_SUPPORTED)
    # free text item num or (if num == -1) all text items
    # #ifdef PNG_FREE_ME_SUPPORTED
    if (mask & PNG_FREE_TEXT) & info_ptr.free_me:
        # #else
        if mask & PNG_FREE_TEXT:
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            if num != -1:
                if info_ptr.text and info_ptr.text[num].key:
                    png_free(png_ptr, info_ptr.text[num].key)
                    info_ptr.text[num].key = None
            else:
                i: "int" = None
                for i in range(0, info_ptr.num_text):
                    png_free_data(png_ptr, info_ptr, PNG_FREE_TEXT, i)
                png_free(png_ptr, info_ptr.text)
                info_ptr.text = None
                info_ptr.num_text=0
    # #endif

    # #if defined(PNG_tRNS_SUPPORTED)
    # free any tRNS entry
    # #ifdef PNG_FREE_ME_SUPPORTED
    if (mask & PNG_FREE_TRNS) & info_ptr.free_me:
        # #else
        if (mask & PNG_FREE_TRNS) and (png_ptr.flags & PNG_FLAG_FREE_TRNS):
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            png_free(png_ptr, info_ptr.trans)
            info_ptr.valid &= ~PNG_INFO_tRNS
            info_ptr.trans = None
    # #endif

    # #if defined(PNG_sCAL_SUPPORTED)
    # free any sCAL entry
    # #ifdef PNG_FREE_ME_SUPPORTED
    if (mask & PNG_FREE_SCAL) & info_ptr.free_me:
        # #else
        if mask & PNG_FREE_SCAL:
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            # #if defined(PNG_FIXED_POINT_SUPPORTED) && !defined(PNG_FLOATING_POINT_SUPPORTED)
            png_free(png_ptr, info_ptr.scal_s_width)
            png_free(png_ptr, info_ptr.scal_s_height)
            info_ptr.scal_s_width = None
            info_ptr.scal_s_height = None
            # #endif
            info_ptr.valid &= ~PNG_INFO_sCAL
    # #endif

    # #if defined(PNG_pCAL_SUPPORTED)
    # free any pCAL entry
    # #ifdef PNG_FREE_ME_SUPPORTED
    if (mask & PNG_FREE_PCAL) & info_ptr.free_me:
        # #else
        if mask & PNG_FREE_PCAL:
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            png_free(png_ptr, info_ptr.pcal_purpose)
            png_free(png_ptr, info_ptr.pcal_units)
            info_ptr.pcal_purpose = None
            info_ptr.pcal_units = None
            if info_ptr.pcal_params != None:
                i: "int" = None
                for i in range(0, info_ptr.pcal_nparams):
                    png_free(png_ptr, info_ptr.pcal_params[i])
                    info_ptr.pcal_params[i]=None
                png_free(png_ptr, info_ptr.pcal_params)
                info_ptr.pcal_params = None
            info_ptr.valid &= ~PNG_INFO_pCAL
    # #endif

    # #if defined(PNG_iCCP_SUPPORTED)
    # free any iCCP entry
    # #ifdef PNG_FREE_ME_SUPPORTED
    if (mask & PNG_FREE_ICCP) & info_ptr.free_me:
        # #else
        if mask & PNG_FREE_ICCP:
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            png_free(png_ptr, info_ptr.iccp_name)
            png_free(png_ptr, info_ptr.iccp_profile)
            info_ptr.iccp_name = None
            info_ptr.iccp_profile = None
            info_ptr.valid &= ~PNG_INFO_iCCP
    # #endif

    # #if defined(PNG_sPLT_SUPPORTED)
    # free a given sPLT entry, or (if num == -1) all sPLT entries
    # #ifdef PNG_FREE_ME_SUPPORTED
    if (mask & PNG_FREE_SPLT) & info_ptr.free_me:
        # #else
        if mask & PNG_FREE_SPLT:
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            if num != -1:
                if info_ptr.splt_palettes:
                    png_free(png_ptr, info_ptr.splt_palettes[num].name)
                    png_free(png_ptr, info_ptr.splt_palettes[num].entries)
                    info_ptr.splt_palettes[num].name = None
                    info_ptr.splt_palettes[num].entries = None
            else:
                if info_ptr.splt_palettes_num:
                    i: "int" = None
                    for i in range(0, info_ptr.splt_palettes_num):
                        png_free_data(png_ptr, info_ptr, PNG_FREE_SPLT, i)

                    png_free(png_ptr, info_ptr.splt_palettes)
                    info_ptr.splt_palettes = None
                    info_ptr.splt_palettes_num = 0
                info_ptr.valid &= ~PNG_INFO_sPLT
    # #endif

    # #if defined(PNG_UNKNOWN_CHUNKS_SUPPORTED)
    # #ifdef PNG_FREE_ME_SUPPORTED
    if (mask & PNG_FREE_UNKN) & info_ptr.free_me:
        # #else
        if mask & PNG_FREE_UNKN:
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            if num != -1:
                if info_ptr.unknown_chunks:
                    png_free(png_ptr, info_ptr.unknown_chunks[num].data)
                    info_ptr.unknown_chunks[num].data = None
            else:
                i: "int" = None

                if info_ptr.unknown_chunks_num:
                    for i in range(0, info_ptr.unknown_chunks_num):
                        png_free_data(png_ptr, info_ptr, PNG_FREE_UNKN, i)

                    png_free(png_ptr, info_ptr.unknown_chunks)
                    info_ptr.unknown_chunks = None
                    info_ptr.unknown_chunks_num = 0
    # #endif

    # #if defined(PNG_hIST_SUPPORTED)
    # free any hIST entry
    # #ifdef PNG_FREE_ME_SUPPORTED
    if (mask & PNG_FREE_HIST) & info_ptr.free_me:
        # #else
        if (mask & PNG_FREE_HIST) and (png_ptr.flags & PNG_FLAG_FREE_HIST):
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            png_free(png_ptr, info_ptr.hist)
            info_ptr.hist = None
            info_ptr.valid &= ~PNG_INFO_hIST
    # #endif

    # free any PLTE entry that was internally allocated
    # #ifdef PNG_FREE_ME_SUPPORTED
    if (mask & PNG_FREE_PLTE) & info_ptr.free_me:
        # #else
        if (mask & PNG_FREE_PLTE) and (png_ptr.flags & PNG_FLAG_FREE_PLTE):
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            png_zfree(png_ptr, info_ptr.palette)
            info_ptr.palette = None
            info_ptr.valid &= ~PNG_INFO_PLTE
            info_ptr.num_palette = 0

    # #if defined(PNG_INFO_IMAGE_SUPPORTED)
    # free any image bits attached to the info structure
    # #ifdef PNG_FREE_ME_SUPPORTED
    if (mask & PNG_FREE_ROWS) & info_ptr.free_me:
        # #else
        if mask & PNG_FREE_ROWS:
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            if info_ptr.row_pointers:
                row: "int" = None
                for row in range(0, info_ptr.height):
                    png_free(png_ptr, info_ptr.row_pointers[row])
                    info_ptr.row_pointers[row]=None
                png_free(png_ptr, info_ptr.row_pointers)
                info_ptr.row_pointers=None
            info_ptr.valid &= ~PNG_INFO_IDAT
    # #endif

    # #ifdef PNG_FREE_ME_SUPPORTED
    if num == -1:
        info_ptr.free_me &= ~mask
    else:
        info_ptr.free_me &= ~(mask & ~PNG_FREE_MUL)
    # #endif

# This is an internal routine to free any memory that the info struct is
# pointing to before re-using it or freeing the struct itself.  Recall
# that png_free() checks for NULL pointers for us.
void /* PRIVATE */
png_info_destroy(png_structp png_ptr, png_infop info_ptr)
    png_debug(1, "in png_info_destroy\n")

    png_free_data(png_ptr, info_ptr, PNG_FREE_ALL, -1)

    # #if defined(PNG_UNKNOWN_CHUNKS_SUPPORTED)
    if png_ptr.num_chunk_list:
        png_free(png_ptr, png_ptr.chunk_list)
        png_ptr.chunk_list=None
        png_ptr.num_chunk_list=0
    # #endif

    png_info_init_3(info_ptr, len(png_info))

# This function returns a pointer to the io_ptr associated with the user
# functions.  The application should free any memory associated with this
# pointer before png_write_destroy() or png_read_destroy() are called.
PNGAPI: "png_voidp" = None
png_get_io_ptr(png_structp png_ptr)
    return (png_ptr.io_ptr)

# #if !defined(PNG_NO_STDIO)
# Initialize the default input/output functions for the PNG file.  If you
# use your own read or write routines, you can call either png_set_read_fn()
# or png_set_write_fn() instead of png_init_io().  If you have defined
# PNG_NO_STDIO, you must use a function of your own because "FILE *" isn't
# necessarily available.
PNGAPI: "void" = None
png_init_io(png_structp png_ptr, png_FILE_p fp)
    png_debug(1, "in png_init_io\n")
    png_ptr.io_ptr = fp
# #endif

# #if defined(PNG_TIME_RFC1123_SUPPORTED)
# Convert the supplied time into an RFC 1123 string suitable for use in
# a "Creation Time" or other text-based time string.
PNGAPI: "png_charp" = None
png_convert_to_rfc1123(png_structp png_ptr, png_timep ptime)
    static PNG_CONST char short_months[12][4] =
    {"Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"}

    if png_ptr.time_buffer == None:
        png_ptr.time_buffer = png_malloc(png_ptr, (29* len(char)))

    # #if defined(_WIN32_WCE)
    if True:  # scoped block (python does not have those, so here is an if)
        time_buf = [None] * 29  # was wchar_t[29]
        wsprintf(time_buf, TEXT("%d %S %d %02d:%02d:%02d +0000"), ptime.day % 32, short_months[(ptime.month - 1) % 12], ptime.year, ptime.hour % 24, ptime.minute % 60, ptime.second % 61)
        WideCharToMultiByte(CP_ACP, 0, time_buf, -1, png_ptr.time_buffer, 29, None, None)
    # #else
    # #ifdef USE_FAR_KEYWORD
    if True:  # scoped block (python does not have those, so here is an if)
        near_time_buf = [None] * 29  # was char[29]
        sprintf(near_time_buf, "%d %s %d %02d:%02d:%02d +0000", ptime.day % 32, short_months[(ptime.month - 1) % 12], ptime.year, ptime.hour % 24, ptime.minute % 60, ptime.second % 61)
        png_memcpy(png_ptr.time_buffer, near_time_buf, 29*len(char))
    # #else
    sprintf(png_ptr.time_buffer, "%d %s %d %02d:%02d:%02d +0000", ptime.day % 32, short_months[(ptime.month - 1) % 12], ptime.year, ptime.hour % 24, ptime.minute % 60, ptime.second % 61)
    # #endif
    # #endif /* _WIN32_WCE */
    return (png_ptr.time_buffer)
# #endif /* PNG_TIME_RFC1123_SUPPORTED */

# #if 0
# Signature string for a PNG file.
PNGAPI: "png_bytep" = None
png_sig_bytes(void)
    return ((png_bytep)"\211\120\116\107\015\012\032\012")
# #endif

PNGAPI: "png_charp" = None
png_get_copyright(png_structp png_ptr)
    if png_ptr != None or png_ptr == None:
        /* silence compiler warning */
    return ((png_charp) "\n libpng version 1.0.12 - June 8, 2001\n\ Copyright (c) 1998-2001 Glenn Randers-Pehrson\n\ Copyright (c) 1996, 1997 Andreas Dilger\n\ Copyright (c) 1995, 1996 Guy Eric Schalnat, Group 42, Inc.\n")
    return ((png_charp) "")

# The following return the library version as a short string in the
# format 1.0.0 through 99.99.99zz.  To get the version of *.h files used
# with your application, print out PNG_LIBPNG_VER_STRING, which is defined
# in png.h.

PNGAPI: "png_charp" = None
png_get_libpng_ver(png_structp png_ptr)
    # Version of *.c files used when building libpng
    if png_ptr != None:
        /* silence compiler warning about unused png_ptr */
    return ((png_charp) "1.0.12")
    return ((png_charp) "1.0.12")

PNGAPI: "png_charp" = None
png_get_header_ver(png_structp png_ptr)
    # Version of *.h files used when building libpng
    if png_ptr != None:
        /* silence compiler warning about unused png_ptr */
    return (PNG_LIBPNG_VER_STRING)
    return (PNG_LIBPNG_VER_STRING)

PNGAPI: "png_charp" = None
png_get_header_version(png_structp png_ptr)
    # Returns longer string containing both version and date
    if png_ptr != None:
        /* silence compiler warning about unused png_ptr */
    return (PNG_HEADER_VERSION_STRING)
    return (PNG_HEADER_VERSION_STRING)

# #ifdef PNG_HANDLE_AS_UNKNOWN_SUPPORTED
int /* PRIVATE */
png_handle_as_unknown(png_structp png_ptr, png_bytep chunk_name)
    # check chunk_name and return "keep" value if it's on the list, else 0
    i: "int" = None
    p: "png_bytep" = None
    if (png_ptr == None and chunk_name == None) or png_ptr.num_chunk_list<=0:
        return 0
    p=png_ptr.chunk_list+png_ptr.num_chunk_list*5-5
    while True:  # was: for(i = png_ptr->num_chunk_list; i; i--, p-=5)  TODO(snake): figure out what this loop does
        if not png_memcmp(chunk_name, p, 4):
            return ((int)*(p+4))
    return 0
# #endif

# This function, added to libpng-1.0.6g, is untested.
PNGAPI: "int" = None
png_reset_zstream(png_structp png_ptr)
    return (inflateReset(png_ptr.zstream))

# This function was added to libpng-1.0.7
PNGAPI: "png_uint_32" = None
png_access_version_number(void)
    # Version of *.c files used when building libpng
    return ((png_uint_32) 10012)

# this function was added to libpng 1.2.0
# #if !defined(PNG_USE_PNGGCCRD) && \
not (defined(PNG_ASSEMBLER_CODE_SUPPORTED) and defined(PNG_USE_PNGVCRD))
# #if 0
PNGAPI: "int" = None
png_mmx_support(void)
    return -1
# #endif
# #endif

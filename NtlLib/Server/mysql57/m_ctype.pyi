# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/m_ctype.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/m_ctype.h` (807 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2000, 2016, Oracle and/or its affiliates. All rights reserved.
#
# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; version 2 of the License.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program; if not, write to the Free Software
# Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA

#
# A better inplementation of the UNIX ctype(3) library.

# #ifndef _m_ctype_h  (preprocessor? i barely know her)
_m_ctype_h = True

from my_global.h__________________________.__uint16__uchar__. import *  # noqa: F403 (it is fine)

# #ifdef	__cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    MY_CS_NAME_SIZE = 32
    MY_CS_CTYPE_TABLE_SIZE = 257
    MY_CS_TO_LOWER_TABLE_SIZE = 256
    MY_CS_TO_UPPER_TABLE_SIZE = 256
    MY_CS_SORT_ORDER_TABLE_SIZE = 256
    MY_CS_TO_UNI_TABLE_SIZE = 256

    CHARSET_DIR = "charsets/"

    my_wc_t = ulong

    MY_CS_REPLACEMENT_CHARACTER = 0xFFFD

    #
    # On i386 we store Unicode->CS conversion tables for
    # some character sets using Big-endian order,
    # to copy two bytes at onces.
    # This gives some performance improvement.
    # #ifdef __i386__
    MB2 = lambda x: (((x) >> 8) + (((x) & 0xFF) << 8))
    MY_PUT_MB2 = lambda s, code: { *((s))= (code); }
    # #else
    MB2 = lambda x: (x)
    MY_PUT_MB2 = lambda s, code: { (s)[0]= code >> 8; (s)[1]= code & 0xFF; }
    # #endif



    @dataclass  # was a struct
    class unicase_info_char_st:
        self.toupper: "uint32" = None
        self.tolower: "uint32" = None
        self.sort: "uint32" = None


    @dataclass  # was a struct
    class unicase_info_st:
        self.maxchar: "my_wc_t" = None
        self.page: "MY_UNICASE_CHARACTER" = None


    my_unicase_default: "MY_UNICASE_INFO" = None
    my_unicase_turkish: "MY_UNICASE_INFO" = None
    my_unicase_mysql500: "MY_UNICASE_INFO" = None
    my_unicase_unicode520: "MY_UNICASE_INFO" = None

    MY_UCA_MAX_CONTRACTION = 6
    MY_UCA_MAX_WEIGHT_SIZE = 8
    MY_UCA_WEIGHT_LEVELS = 1

    @dataclass  # was a struct
    class my_contraction_t:
        self.ch = [None] * MY_UCA_MAX_CONTRACTION  # was my_wc_t[MY_UCA_MAX_CONTRACTION]
        /* Character sequence */
        self.weight = [None] * MY_UCA_MAX_WEIGHT_SIZE  # was uint16[MY_UCA_MAX_WEIGHT_SIZE]
        /* Its weight string, 0-terminated */
        self.with_context: "my_bool" = None



    @dataclass  # was a struct
    class my_contraction_list_t:
        self.nitems: "size_t" = None
        /* Number of items in the list */
        self.item: "MY_CONTRACTION" = None
        /* List of contractions */
        self.flags: "char" = None
        /* Character flags, e.g. "is contraction head") */


    my_bool my_uca_can_be_contraction_head(const MY_CONTRACTIONS *c, my_wc_t wc)
    my_bool my_uca_can_be_contraction_tail(const MY_CONTRACTIONS *c, my_wc_t wc)
    uint16 *my_uca_contraction2_weight(const MY_CONTRACTIONS *c, my_wc_t wc1, my_wc_t wc2)


    # Collation weights on a single level (e.g. primary, secondary, tertiarty)
    @dataclass  # was a struct
    class my_uca_level_info_st:
        self.maxchar: "my_wc_t" = None
        self.lengths: "uchar" = None
        self.weights: "uint16" = None
        self.contractions: "MY_CONTRACTIONS" = None


    @dataclass  # was a struct
    class uca_info_st:
        self.level = [None] * MY_UCA_WEIGHT_LEVELS  # was MY_UCA_WEIGHT_LEVEL[MY_UCA_WEIGHT_LEVELS]

        # Logical positions
        self.first_non_ignorable: "my_wc_t" = None
        self.last_non_ignorable: "my_wc_t" = None
        self.first_primary_ignorable: "my_wc_t" = None
        self.last_primary_ignorable: "my_wc_t" = None
        self.first_secondary_ignorable: "my_wc_t" = None
        self.last_secondary_ignorable: "my_wc_t" = None
        self.first_tertiary_ignorable: "my_wc_t" = None
        self.last_tertiary_ignorable: "my_wc_t" = None
        self.first_trailing: "my_wc_t" = None
        self.last_trailing: "my_wc_t" = None
        self.first_variable: "my_wc_t" = None
        self.last_variable: "my_wc_t" = None




    my_uca_v400: "MY_UCA_INFO" = None


    @dataclass  # was a struct
    class uni_ctype_st:
        self.pctype: "uchar" = None
        self.ctype: "uchar" = None

    my_uni_ctype = [None] * 256  # was MY_UNI_CTYPE[256]

    # wm_wc and wc_mb return codes
    MY_CS_ILSEQ = 0 /* Wrong by sequence: wb_wc */
    MY_CS_ILUNI = 0 /* Cannot encode Unicode to charset: wc_mb */
    MY_CS_TOOSMALL = -101 /* Need at least one byte: wc_mb and mb_wc */
    MY_CS_TOOSMALL2 = -102 /* Need at least two bytes: wc_mb and mb_wc */
    MY_CS_TOOSMALL3 = -103 /* Need at least three bytes: wc_mb and mb_wc */
    # These following three are currently not really used
    MY_CS_TOOSMALL4 = -104 /* Need at least 4 bytes: wc_mb and mb_wc */
    MY_CS_TOOSMALL5 = -105 /* Need at least 5 bytes: wc_mb and mb_wc */
    MY_CS_TOOSMALL6 = -106 /* Need at least 6 bytes: wc_mb and mb_wc */
    # A helper macros for "need at least n bytes"
    MY_CS_TOOSMALLN = lambda n: (-100-(n))

    MY_SEQ_INTTAIL = 1
    MY_SEQ_SPACES = 2

    # My charsets_list flags
    MY_CS_COMPILED = 1 /* compiled-in sets */
    MY_CS_CONFIG = 2 /* sets that have a *.conf file */
    MY_CS_INDEX = 4 /* sets listed in the Index file */
    MY_CS_LOADED = 8 /* sets that are currently loaded */
    MY_CS_BINSORT = 16 /* if binary sort order */
    MY_CS_PRIMARY = 32 /* if primary collation */
    MY_CS_STRNXFRM = 64 /* if strnxfrm is used for sort */
    MY_CS_UNICODE = 128 /* is a charset is BMP Unicode */
    MY_CS_READY = 256 /* if a charset is initialized */
    MY_CS_AVAILABLE = 512 /* If either compiled-in or loaded*/
    MY_CS_CSSORT = 1024 /* if case sensitive sort order */
    MY_CS_HIDDEN = 2048 /* don't display in SHOW */
    MY_CS_PUREASCII = 4096 /* if a charset is pure ascii */
    MY_CS_NONASCII = 8192 /* if not ASCII-compatible */
    MY_CS_UNICODE_SUPPLEMENT = 16384 /* Non-BMP Unicode characters */
    MY_CS_LOWER_SORT = 32768 /* If use lower case as weight */
    MY_CHARSET_UNDEFINED = 0

    # Character repertoire flags
    MY_REPERTOIRE_ASCII = 1 /* Pure ASCII U+0000..U+007F */
    MY_REPERTOIRE_EXTENDED = 2 /* Extended characters: U+0080..U+FFFF */
    MY_REPERTOIRE_UNICODE30 = 3 /* ASCII | EXTENDED: U+0000..U+FFFF */

    # Flags for strxfrm
    MY_STRXFRM_LEVEL1 = 0x00000001 /* for primary weights */
    MY_STRXFRM_LEVEL2 = 0x00000002 /* for secondary weights */
    MY_STRXFRM_LEVEL3 = 0x00000004 /* for tertiary weights */
    MY_STRXFRM_LEVEL4 = 0x00000008 /* fourth level weights */
    MY_STRXFRM_LEVEL5 = 0x00000010 /* fifth level weights */
    MY_STRXFRM_LEVEL6 = 0x00000020 /* sixth level weights */
    MY_STRXFRM_LEVEL_ALL = 0x0000003F /* Bit OR for the above six */
    MY_STRXFRM_NLEVELS = 6 /* Number of possible levels*/

    MY_STRXFRM_PAD_WITH_SPACE = 0x00000040 /* if pad result with spaces */
    MY_STRXFRM_PAD_TO_MAXLEN = 0x00000080 /* if pad tail(for filesort) */

    MY_STRXFRM_DESC_LEVEL1 = 0x00000100 /* if desc order for level1 */
    MY_STRXFRM_DESC_LEVEL2 = 0x00000200 /* if desc order for level2 */
    MY_STRXFRM_DESC_LEVEL3 = 0x00000300 /* if desc order for level3 */
    MY_STRXFRM_DESC_LEVEL4 = 0x00000800 /* if desc order for level4 */
    MY_STRXFRM_DESC_LEVEL5 = 0x00001000 /* if desc order for level5 */
    MY_STRXFRM_DESC_LEVEL6 = 0x00002000 /* if desc order for level6 */
    MY_STRXFRM_DESC_SHIFT = 8

    MY_STRXFRM_UNUSED_00004000 = 0x00004000 /* for future extensions */
    MY_STRXFRM_UNUSED_00008000 = 0x00008000 /* for future extensions */

    MY_STRXFRM_REVERSE_LEVEL1 = 0x00010000 /* if reverse order for level1 */
    MY_STRXFRM_REVERSE_LEVEL2 = 0x00020000 /* if reverse order for level2 */
    MY_STRXFRM_REVERSE_LEVEL3 = 0x00040000 /* if reverse order for level3 */
    MY_STRXFRM_REVERSE_LEVEL4 = 0x00080000 /* if reverse order for level4 */
    MY_STRXFRM_REVERSE_LEVEL5 = 0x00100000 /* if reverse order for level5 */
    MY_STRXFRM_REVERSE_LEVEL6 = 0x00200000 /* if reverse order for level6 */
    MY_STRXFRM_REVERSE_SHIFT = 16


    @dataclass  # was a struct
    class my_uni_idx_st:
        self.from: "uint16" = None
        self.to: "uint16" = None
        self.tab: "uchar" = None

    # typedef struct
    if True:  # scoped block (python does not have those, so here is an if)
        beg: "uint" = None
        end: "uint" = None
        mb_len: "uint" = None

    charset_info_st = object  # forward declaration (python: "what is a forward declaration")

    @dataclass  # was a struct
    class my_charset_loader_st:
        self.error = [None] * 128  # was char[128]
        void *(*once_alloc)(size_t)
        void *(*mem_malloc)(size_t)
        void *(*mem_realloc)(void *, size_t)
        void (*mem_free)(void *)
        void (*reporter)(enum loglevel, const char *format, ...)
        int (*add_collation)(struct charset_info_st *cs)


    extern int (*my_string_stack_guard)(int)

    # See strings/CHARSET_INFO.txt for information about this structure
    @dataclass  # was a struct
    class my_collation_handler_st:
        my_bool (*init)(struct charset_info_st *, MY_CHARSET_LOADER *)
        # Collation routines
        int (*strnncoll)(const struct charset_info_st *, const uchar *, size_t, const uchar *, size_t, my_bool)
        int (*strnncollsp)(const struct charset_info_st *, const uchar *, size_t, const uchar *, size_t, my_bool diff_if_only_endspace_difference)
        size_t (*strnxfrm)(const struct charset_info_st *, uchar *dst, size_t dstlen, uint nweights, const uchar *src, size_t srclen, uint flags)
        size_t (*strnxfrmlen)(const struct charset_info_st *, size_t)
        my_bool (*like_range)(const struct charset_info_st *, const char *s, size_t s_length, pchar w_prefix, pchar w_one, pchar w_many, size_t res_length, char *min_str, char *max_str, size_t *min_len, size_t *max_len)
        int (*wildcmp)(const struct charset_info_st *, const char *str,const char *str_end, const char *wildstr,const char *wildend, int escape,int w_one, int w_many)

        int (*strcasecmp)(const struct charset_info_st *, const char *, const char *)

        uint (*instr)(const struct charset_info_st *, const char *b, size_t b_length, const char *s, size_t s_length, my_match_t *match, uint nmatch)

        # Hash calculation
        void (*hash_sort)(const struct charset_info_st *cs, const uchar *key, size_t len, ulong *nr1, ulong *nr2)
        my_bool (*propagate)(const struct charset_info_st *cs, const uchar *str, size_t len)

    my_collation_mb_bin_handler: "MY_COLLATION_HANDLER" = None
    my_collation_8bit_bin_handler: "MY_COLLATION_HANDLER" = None
    my_collation_8bit_simple_ci_handler: "MY_COLLATION_HANDLER" = None
    my_collation_ucs2_uca_handler: "MY_COLLATION_HANDLER" = None

    # Some typedef to make it easy for C++ to make function pointers
    # typedef int (*my_charset_conv_mb_wc)(const struct charset_info_st *, my_wc_t *, const uchar *, const uchar *)
    # typedef int (*my_charset_conv_wc_mb)(const struct charset_info_st *, my_wc_t, uchar *, uchar *)
    # typedef size_t (*my_charset_conv_case)(const struct charset_info_st *, char *, size_t, char *, size_t)


    # See strings/CHARSET_INFO.txt about information on this structure
    @dataclass  # was a struct
    class my_charset_handler_st:
        my_bool (*init)(struct charset_info_st *, MY_CHARSET_LOADER *loader)
        # Multibyte routines
        uint (*ismbchar)(const struct charset_info_st *, const char *, const char *)
        uint (*mbcharlen)(const struct charset_info_st *, uint c)
        size_t (*numchars)(const struct charset_info_st *, const char *b, const char *e)
        size_t (*charpos)(const struct charset_info_st *, const char *b, const char *e, size_t pos)
        size_t (*well_formed_len)(const struct charset_info_st *, const char *b,const char *e, size_t nchars, int *error)
        size_t (*lengthsp)(const struct charset_info_st *, const char *ptr, size_t length)
        size_t (*numcells)(const struct charset_info_st *, const char *b, const char *e)

        # Unicode conversion
        self.mb_wc: "my_charset_conv_mb_wc" = None
        self.wc_mb: "my_charset_conv_wc_mb" = None

        # CTYPE scanner
        int (*ctype)(const struct charset_info_st *cs, int *ctype, const uchar *s, const uchar *e)

        # Functions for case and sort conversion
        size_t (*caseup_str)(const struct charset_info_st *, char *)
        size_t (*casedn_str)(const struct charset_info_st *, char *)

        self.caseup: "my_charset_conv_case" = None
        self.casedn: "my_charset_conv_case" = None

        # Charset dependant snprintf()
        size_t (*snprintf)(const struct charset_info_st *, char *to, size_t n, const char *fmt, ...) MY_ATTRIBUTE((format(printf, 4, 5)))
        size_t (*long10_to_str)(const struct charset_info_st *, char *to, size_t n, int radix, long int val)
        size_t (*longlong10_to_str)(const struct charset_info_st *, char *to, size_t n, int radix, longlong val)

        void (*fill)(const struct charset_info_st *, char *to, size_t len, int fill)

        # String-to-number conversion routines
        long (*strntol)(const struct charset_info_st *, const char *s, size_t l, int base, char **e, int *err)
        ulong (*strntoul)(const struct charset_info_st *, const char *s, size_t l, int base, char **e, int *err)
        longlong (*strntoll)(const struct charset_info_st *, const char *s, size_t l, int base, char **e, int *err)
        ulonglong (*strntoull)(const struct charset_info_st *, const char *s, size_t l, int base, char **e, int *err)
        double (*strntod)(const struct charset_info_st *, char *s, size_t l, char **e, int *err)
        longlong (*strtoll10)(const struct charset_info_st *cs, const char *nptr, char **endptr, int *error)
        ulonglong (*strntoull10rnd)(const struct charset_info_st *cs, const char *str, size_t length, int unsigned_fl, char **endptr, int *error)
        size_t (*scan)(const struct charset_info_st *, const char *b, const char *e, int sq)

    my_charset_8bit_handler: "MY_CHARSET_HANDLER" = None
    my_charset_ascii_handler: "MY_CHARSET_HANDLER" = None
    my_charset_ucs2_handler: "MY_CHARSET_HANDLER" = None


    #
    # We define this CHARSET_INFO_DEFINED here to prevent a repeat of the
    # typedef in hash.c, which will cause a compiler error.
    CHARSET_INFO_DEFINED = True

    # See strings/CHARSET_INFO.txt about information on this structure
    @dataclass  # was a struct
    class charset_info_st:
        self.number: "uint" = None
        self.primary_number: "uint" = None
        self.binary_number: "uint" = None
        self.state: "uint" = None
        self.csname: "char" = None
        self.name: "char" = None
        self.comment: "char" = None
        self.tailoring: "char" = None
        self.ctype: "uchar" = None
        self.to_lower: "uchar" = None
        self.to_upper: "uchar" = None
        self.sort_order: "uchar" = None
        MY_UCA_INFO *uca; /* This can be changed in apply_one_rule() */
        self.tab_to_uni: "uint16" = None
        self.tab_from_uni: "MY_UNI_IDX" = None
        self.caseinfo: "MY_UNICASE_INFO" = None
        const struct lex_state_maps_st *state_maps
        /* parser internal data */
        self.ident_map: "uchar" = None
        /* parser internal data */
        self.strxfrm_multiply: "uint" = None
        self.caseup_multiply: "uchar" = None
        self.casedn_multiply: "uchar" = None
        self.mbminlen: "uint" = None
        self.mbmaxlen: "uint" = None
        self.mbmaxlenlen: "uint" = None
        self.min_sort_char: "my_wc_t" = None
        self.max_sort_char: "my_wc_t" = None
        /* For LIKE optimization */
        self.pad_char: "uchar" = None
        self.escape_with_backslash_is_dangerous: "my_bool" = None
        self.levels_for_compare: "uchar" = None
        self.levels_for_order: "uchar" = None

        self.cset: "MY_CHARSET_HANDLER" = None
        self.coll: "MY_COLLATION_HANDLER" = None

    ILLEGAL_CHARSET_INFO_NUMBER = (~0)


    extern MYSQL_PLUGIN_IMPORT CHARSET_INFO my_charset_bin
    extern MYSQL_PLUGIN_IMPORT CHARSET_INFO my_charset_latin1
    extern MYSQL_PLUGIN_IMPORT CHARSET_INFO my_charset_filename

    my_charset_big5_chinese_ci: "CHARSET_INFO" = None
    my_charset_big5_bin: "CHARSET_INFO" = None
    my_charset_cp932_japanese_ci: "CHARSET_INFO" = None
    my_charset_cp932_bin: "CHARSET_INFO" = None
    my_charset_cp1250_czech_ci: "CHARSET_INFO" = None
    my_charset_eucjpms_japanese_ci: "CHARSET_INFO" = None
    my_charset_eucjpms_bin: "CHARSET_INFO" = None
    my_charset_euckr_korean_ci: "CHARSET_INFO" = None
    my_charset_euckr_bin: "CHARSET_INFO" = None
    my_charset_gb2312_chinese_ci: "CHARSET_INFO" = None
    my_charset_gb2312_bin: "CHARSET_INFO" = None
    my_charset_gbk_chinese_ci: "CHARSET_INFO" = None
    my_charset_gbk_bin: "CHARSET_INFO" = None
    my_charset_gb18030_chinese_ci: "CHARSET_INFO" = None
    my_charset_gb18030_bin: "CHARSET_INFO" = None
    my_charset_latin1_german2_ci: "CHARSET_INFO" = None
    my_charset_latin1_bin: "CHARSET_INFO" = None
    my_charset_latin2_czech_ci: "CHARSET_INFO" = None
    my_charset_sjis_japanese_ci: "CHARSET_INFO" = None
    my_charset_sjis_bin: "CHARSET_INFO" = None
    my_charset_tis620_thai_ci: "CHARSET_INFO" = None
    my_charset_tis620_bin: "CHARSET_INFO" = None
    my_charset_ucs2_general_ci: "CHARSET_INFO" = None
    my_charset_ucs2_bin: "CHARSET_INFO" = None
    my_charset_ucs2_unicode_ci: "CHARSET_INFO" = None
    my_charset_ucs2_general_mysql500_ci: "CHARSET_INFO" = None
    my_charset_ujis_japanese_ci: "CHARSET_INFO" = None
    my_charset_ujis_bin: "CHARSET_INFO" = None
    my_charset_utf16_bin: "CHARSET_INFO" = None
    my_charset_utf16_general_ci: "CHARSET_INFO" = None
    my_charset_utf16_unicode_ci: "CHARSET_INFO" = None
    my_charset_utf16le_bin: "CHARSET_INFO" = None
    my_charset_utf16le_general_ci: "CHARSET_INFO" = None
    my_charset_utf32_bin: "CHARSET_INFO" = None
    my_charset_utf32_general_ci: "CHARSET_INFO" = None
    my_charset_utf32_unicode_ci: "CHARSET_INFO" = None

    extern MYSQL_PLUGIN_IMPORT CHARSET_INFO my_charset_utf8_general_ci
    my_charset_utf8_tolower_ci: "CHARSET_INFO" = None
    my_charset_utf8_unicode_ci: "CHARSET_INFO" = None
    my_charset_utf8_bin: "CHARSET_INFO" = None
    my_charset_utf8_general_mysql500_ci: "CHARSET_INFO" = None
    my_charset_utf8mb4_bin: "CHARSET_INFO" = None
    extern MYSQL_PLUGIN_IMPORT CHARSET_INFO my_charset_utf8mb4_general_ci
    my_charset_utf8mb4_unicode_ci: "CHARSET_INFO" = None
    MY_UTF8MB3 = "utf8"
    MY_UTF8MB4 = "utf8mb4"


    # declarations for simple charsets
    extern size_t my_strnxfrm_simple(const CHARSET_INFO *, uchar *dst, size_t dstlen, uint nweights, const uchar *src, size_t srclen, uint flags)
    size_t my_strnxfrmlen_simple(const CHARSET_INFO *, size_t)
    extern int my_strnncoll_simple(const CHARSET_INFO *, const uchar *, size_t, const uchar *, size_t, my_bool)

    extern int my_strnncollsp_simple(const CHARSET_INFO *, const uchar *, size_t, const uchar *, size_t, my_bool diff_if_only_endspace_difference)

    extern void my_hash_sort_simple(const CHARSET_INFO *cs, const uchar *key, size_t len, ulong *nr1, ulong *nr2)

    extern size_t my_lengthsp_8bit(const CHARSET_INFO *cs, const char *ptr, size_t length)

    extern uint my_instr_simple(const struct charset_info_st *, const char *b, size_t b_length, const char *s, size_t s_length, my_match_t *match, uint nmatch)


    # Functions for 8bit
    extern size_t my_caseup_str_8bit(const CHARSET_INFO *, char *)
    extern size_t my_casedn_str_8bit(const CHARSET_INFO *, char *)
    extern size_t my_caseup_8bit(const CHARSET_INFO *, char *src, size_t srclen, char *dst, size_t dstlen)
    extern size_t my_casedn_8bit(const CHARSET_INFO *, char *src, size_t srclen, char *dst, size_t dstlen)

    extern int my_strcasecmp_8bit(const CHARSET_INFO * cs, const char *, const char *)

    int my_mb_wc_8bit(const CHARSET_INFO *cs,my_wc_t *wc, const uchar *s, const uchar *e)
    int my_wc_mb_8bit(const CHARSET_INFO *cs,my_wc_t wc, uchar *s, uchar *e)

    int my_mb_ctype_8bit(const CHARSET_INFO *,int *, const uchar *,const uchar *)
    int my_mb_ctype_mb(const CHARSET_INFO *,int *, const uchar *,const uchar *)

    size_t my_scan_8bit(const CHARSET_INFO *cs, const char *b, const char *e, int sq)

    def my_snprintf_8bit(charset_info_st, to, n, fmt, *args) -> "size_t":
        MY_ATTRIBUTE((format(printf, 4, 5)))

    long my_strntol_8bit(const CHARSET_INFO *, const char *s, size_t l, int base, char **e, int *err)
    ulong my_strntoul_8bit(const CHARSET_INFO *, const char *s, size_t l, int base, char **e, int *err)
    longlong my_strntoll_8bit(const CHARSET_INFO *, const char *s, size_t l, int base, char **e, int *err)
    ulonglong my_strntoull_8bit(const CHARSET_INFO *, const char *s, size_t l, int base, char **e, int *err)
    double my_strntod_8bit(const CHARSET_INFO *, char *s, size_t l, char **e, int *err)
    size_t my_long10_to_str_8bit(const CHARSET_INFO *, char *to, size_t l, int radix, long int val)
    size_t my_longlong10_to_str_8bit(const CHARSET_INFO *, char *to, size_t l, int radix, longlong val)

    longlong my_strtoll10_8bit(const CHARSET_INFO *cs, const char *nptr, char **endptr, int *error)
    longlong my_strtoll10_ucs2(const CHARSET_INFO *cs, const char *nptr, char **endptr, int *error)

    ulonglong my_strntoull10rnd_8bit(const CHARSET_INFO *cs, const char *str, size_t length, int unsigned_fl, char **endptr, int *error)
    ulonglong my_strntoull10rnd_ucs2(const CHARSET_INFO *cs, const char *str, size_t length, int unsigned_fl, char **endptr, int *error)

    void my_fill_8bit(const CHARSET_INFO *cs, char* to, size_t l, int fill)

    # For 8-bit character set
    my_bool my_like_range_simple(const CHARSET_INFO *cs, const char *ptr, size_t ptr_length, pbool escape, pbool w_one, pbool w_many, size_t res_length, char *min_str, char *max_str, size_t *min_length, size_t *max_length)

    # For ASCII-based multi-byte character sets with mbminlen=1
    my_bool my_like_range_mb(const CHARSET_INFO *cs, const char *ptr, size_t ptr_length, pbool escape, pbool w_one, pbool w_many, size_t res_length, char *min_str, char *max_str, size_t *min_length, size_t *max_length)

    # For other character sets, with arbitrary mbminlen and mbmaxlen numbers
    my_bool my_like_range_generic(const CHARSET_INFO *cs, const char *ptr, size_t ptr_length, pbool escape, pbool w_one, pbool w_many, size_t res_length, char *min_str, char *max_str, size_t *min_length, size_t *max_length)

    int my_wildcmp_8bit(const CHARSET_INFO *, const char *str,const char *str_end, const char *wildstr,const char *wildend, int escape, int w_one, int w_many)

    int my_wildcmp_bin(const CHARSET_INFO *, const char *str,const char *str_end, const char *wildstr,const char *wildend, int escape, int w_one, int w_many)

    size_t my_numchars_8bit(const CHARSET_INFO *, const char *b, const char *e)
    size_t my_numcells_8bit(const CHARSET_INFO *, const char *b, const char *e)
    size_t my_charpos_8bit(const CHARSET_INFO *, const char *b, const char *e, size_t pos)
    size_t my_well_formed_len_8bit(const CHARSET_INFO *, const char *b, const char *e, size_t pos, int *error)
    uint my_mbcharlen_8bit(const CHARSET_INFO *, uint c)


    # Functions for multibyte charsets
    extern size_t my_caseup_str_mb(const CHARSET_INFO *, char *)
    extern size_t my_casedn_str_mb(const CHARSET_INFO *, char *)
    extern size_t my_caseup_mb(const CHARSET_INFO *, char *src, size_t srclen, char *dst, size_t dstlen)
    extern size_t my_casedn_mb(const CHARSET_INFO *, char *src, size_t srclen, char *dst, size_t dstlen)
    extern size_t my_caseup_mb_varlen(const CHARSET_INFO *, char *src, size_t srclen, char *dst, size_t dstlen)
    extern size_t my_casedn_mb_varlen(const CHARSET_INFO *, char *src, size_t srclen, char *dst, size_t dstlen)
    extern size_t my_caseup_ujis(const CHARSET_INFO *, char *src, size_t srclen, char *dst, size_t dstlen)
    extern size_t my_casedn_ujis(const CHARSET_INFO *, char *src, size_t srclen, char *dst, size_t dstlen)
    extern int my_strcasecmp_mb(const CHARSET_INFO * cs,const char *, const char *)

    int my_wildcmp_mb(const CHARSET_INFO *, const char *str,const char *str_end, const char *wildstr,const char *wildend, int escape, int w_one, int w_many)
    size_t my_numchars_mb(const CHARSET_INFO *, const char *b, const char *e)
    size_t my_numcells_mb(const CHARSET_INFO *, const char *b, const char *e)
    size_t my_charpos_mb(const CHARSET_INFO *, const char *b, const char *e, size_t pos)
    size_t my_well_formed_len_mb(const CHARSET_INFO *, const char *b, const char *e, size_t pos, int *error)
    uint my_instr_mb(const struct charset_info_st *, const char *b, size_t b_length, const char *s, size_t s_length, my_match_t *match, uint nmatch)

    int my_strnncoll_mb_bin(const CHARSET_INFO * cs, const uchar *s, size_t slen, const uchar *t, size_t tlen, my_bool t_is_prefix)

    int my_strnncollsp_mb_bin(const CHARSET_INFO *cs, const uchar *a, size_t a_length, const uchar *b, size_t b_length, my_bool diff_if_only_endspace_difference)

    int my_wildcmp_mb_bin(const CHARSET_INFO *cs, const char *str,const char *str_end, const char *wildstr,const char *wildend, int escape, int w_one, int w_many)

    int my_strcasecmp_mb_bin(const CHARSET_INFO * cs MY_ATTRIBUTE((unused)), const char *s, const char *t)

    void my_hash_sort_mb_bin(const CHARSET_INFO *cs MY_ATTRIBUTE((unused)), const uchar *key, size_t len,ulong *nr1, ulong *nr2)

    size_t my_strnxfrm_mb(const CHARSET_INFO *, uchar *dst, size_t dstlen, uint nweights, const uchar *src, size_t srclen, uint flags)

    size_t my_strnxfrm_unicode(const CHARSET_INFO *, uchar *dst, size_t dstlen, uint nweights, const uchar *src, size_t srclen, uint flags)

    size_t my_strnxfrm_unicode_full_bin(const CHARSET_INFO *, uchar *dst, size_t dstlen, uint nweights, const uchar *src, size_t srclen, uint flags)
    size_t my_strnxfrmlen_unicode_full_bin(const CHARSET_INFO *, size_t)

    int my_wildcmp_unicode(const CHARSET_INFO *cs, const char *str, const char *str_end, const char *wildstr, const char *wildend, int escape, int w_one, int w_many, const MY_UNICASE_INFO *weights)

    extern my_bool my_parse_charset_xml(MY_CHARSET_LOADER *loader, const char *buf, size_t buflen)
    extern char *my_strchr(const CHARSET_INFO *cs, const char *str, const char *end, pchar c)
    extern size_t my_strcspn(const CHARSET_INFO *cs, const char *str, const char *end, const char *reject, size_t reject_length)

    my_bool my_propagate_simple(const CHARSET_INFO *cs, const uchar *str, size_t len)
    my_bool my_propagate_complex(const CHARSET_INFO *cs, const uchar *str, size_t len)


    uint my_string_repertoire(const CHARSET_INFO *cs, const char *str, size_t len)
    my_bool my_charset_is_ascii_based(const CHARSET_INFO *cs)
    my_bool my_charset_is_8bit_pure_ascii(const CHARSET_INFO *cs)
    uint my_charset_repertoire(const CHARSET_INFO *cs)


    uint my_strxfrm_flag_normalize(uint flags, uint nlevels)
    void my_strxfrm_desc_and_reverse(uchar *str, uchar *strend, uint flags, uint level)
    size_t my_strxfrm_pad_desc_and_reverse(const CHARSET_INFO *cs, uchar *str, uchar *frmend, uchar *strend, uint nweights, uint flags, uint level)

    my_bool my_charset_is_ascii_compatible(const CHARSET_INFO *cs)

    const MY_CONTRACTIONS *my_charset_get_contractions(const CHARSET_INFO *cs, int level)

    extern size_t my_vsnprintf_ex(const CHARSET_INFO *cs, char *to, size_t n, const char* fmt, va_list ap)

    size_t my_convert(char *to, size_t to_length, const CHARSET_INFO *to_cs, const char *from, size_t from_length, const CHARSET_INFO *from_cs, uint *errors)

    uint my_mbcharlen_ptr(const CHARSET_INFO *cs, const char *s, const char *e)

    _MY_U = 01 /* Upper case */
    _MY_L = 02 /* Lower case */
    _MY_NMR = 04 /* Numeral (digit) */
    _MY_SPC = 010 /* Spacing character */
    _MY_PNT = 020 /* Punctuation */
    _MY_CTR = 040 /* Control character */
    _MY_B = 0100 /* Blank */
    _MY_X = 0200 /* heXadecimal digit */


    my_isascii = lambda c: (not ((c) & ~0177))
    my_toascii = lambda c: ((c) & 0177)
    my_tocntrl = lambda c: ((c) & 31)
    my_toprint = lambda c: ((c) | 64)
    my_toupper = lambda s,c: ((s).to_upper[(c)])
    my_tolower = lambda s,c: ((s).to_lower[(c)])
    my_isalpha = lambda s, c: (((s).ctype+1)[(c)] & (_MY_U | _MY_L))
    my_isupper = lambda s, c: (((s).ctype+1)[(c)] & _MY_U)
    my_islower = lambda s, c: (((s).ctype+1)[(c)] & _MY_L)
    my_isdigit = lambda s, c: (((s).ctype+1)[(c)] & _MY_NMR)
    my_isxdigit = lambda s, c: (((s).ctype+1)[(c)] & _MY_X)
    my_isalnum = lambda s, c: (((s).ctype+1)[(c)] & (_MY_U | _MY_L | _MY_NMR))
    my_isspace = lambda s, c: (((s).ctype+1)[(c)] & _MY_SPC)
    my_ispunct = lambda s, c: (((s).ctype+1)[(c)] & _MY_PNT)
    my_isprint = lambda s, c: (((s).ctype+1)[(c)] & (_MY_PNT | _MY_U | _MY_L | _MY_NMR | _MY_B))
    my_isgraph = lambda s, c: (((s).ctype+1)[(c)] & (_MY_PNT | _MY_U | _MY_L | _MY_NMR))
    my_iscntrl = lambda s, c: (((s).ctype+1)[(c)] & _MY_CTR)

    # Some macros that should be cleaned up a little
    my_isvar = lambda s,c: (my_isalnum(s,c) or (c) == '_')
    my_isvar_start = lambda s,c: (my_isalpha(s,c) or (c) == '_')

    my_binary_compare = lambda s: ((s).state & MY_CS_BINSORT)
    use_strnxfrm = lambda s: ((s).state & MY_CS_STRNXFRM)
    my_strnxfrm = lambda cs, d, dl, s, sl: None
    ((cs).coll.strnxfrm((cs), (d), (dl), (dl), (s), (sl), MY_STRXFRM_PAD_WITH_SPACE))
    my_strnncoll = lambda s, a, b, c, d: ((s).coll.strnncoll((s), (a), (b), (c), (d), 0))
    my_like_range = lambda s, a, b, c, d, e, f, g, h, i, j: None
    ((s).coll.like_range((s), (a), (b), (c), (d), (e), (f), (g), (h), (i), (j)))
    my_wildcmp = lambda cs,s,se,w,we,e,o,m: ((cs).coll.wildcmp((cs),(s),(se),(w),(we),(e),(o),(m)))
    my_strcasecmp = lambda s, a, b: ((s).coll.strcasecmp((s), (a), (b)))
    my_charpos = lambda cs, b, e, num: (cs).cset.charpos((cs), (b), (e), (num))


    use_mb = lambda s: ((s).cset.ismbchar != None)
    my_ismbchar = lambda s, a, b: ((s).cset.ismbchar((s), (a), (b)))
    my_mbcharlen = lambda s, a: ((s).cset.mbcharlen((s),(a)))
    #
    # Get the length of gb18030 code by the given two leading bytes
    #
    # @param[in] s charset_info
    # @param[in] a first byte of gb18030 code
    # @param[in] b second byte of gb18030 code
    # @return    the length of gb18030 code starting with given two bytes,
    # the length would be 2 or 4 for valid gb18030 code,
    # or 0 for invalid gb18030 code
    my_mbcharlen_2 = lambda s, a, b: ((s).cset.mbcharlen((s),((((a) & 0xFF) << 8) + ((b) & 0xFF))))
    #
    # Get the maximum length of leading bytes needed to determine the length of a
    # multi-byte gb18030 code
    #
    # @param[in] s charset_info
    # @return    number of leading bytes we need, would be 2 for gb18030
    # and 1 for all other charsets
    my_mbmaxlenlen = lambda s: ((s).mbmaxlenlen)
    #
    # Judge if the given byte is a possible leading byte for a charset.
    # For gb18030 whose mbmaxlenlen is 2, we can't determine the length of
    # a multi-byte character by looking at the first byte only
    #
    # @param[in] s charset_info
    # @param[in] i possible leading byte
    # @return    true if it is, otherwise false
    my_ismb1st = lambda s, i: None
    (my_mbcharlen((s), (i)) > 1 or \ (my_mbmaxlenlen((s)) == 2 and my_mbcharlen((s), (i)) == 0))

    my_caseup_str = lambda s, a: ((s).cset.caseup_str((s), (a)))
    my_casedn_str = lambda s, a: ((s).cset.casedn_str((s), (a)))
    my_strntol = lambda s, a, b, c, d, e: ((s).cset.strntol((s),(a),(b),(c),(d),(e)))
    my_strntoul = lambda s, a, b, c, d, e: ((s).cset.strntoul((s),(a),(b),(c),(d),(e)))
    my_strntoll = lambda s, a, b, c, d, e: ((s).cset.strntoll((s),(a),(b),(c),(d),(e)))
    my_strntoull = lambda s, a, b, c,d, e: ((s).cset.strntoull((s),(a),(b),(c),(d),(e)))
    my_strntod = lambda s, a, b, c, d: ((s).cset.strntod((s),(a),(b),(c),(d)))

    # #ifdef	__cplusplus
# #endif

# #endif /* _m_ctype_h */

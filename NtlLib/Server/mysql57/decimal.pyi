# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/decimal.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/decimal.h` (138 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2000, 2015, Oracle and/or its affiliates. All rights reserved.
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

# #ifndef DECIMAL_INCLUDED  (preprocessor? i barely know her)
DECIMAL_INCLUDED = True

# typedef enum
decimal_round_mode
decimal_digit_t = int32

#
# intg is the number of *decimal* digits (NOT number of decimal_digit_t's !)
# before the point
# frac is the number of decimal digits after the point
# len  is the length of buf (length of allocated space) in decimal_digit_t's,
# not in bytes
# sign false means positive, true means negative
# buf  is an array of decimal_digit_t's
@dataclass  # was a struct
class st_decimal_t:
    int intg, frac, len
    self.sign: "my_bool" = None
    self.buf: "decimal_digit_t" = None

# #ifndef MYSQL_ABI_CHECK
def internal_str2dec(from, to, end, fixed) -> "int": ...
def decimal2string(from, to, to_len, fixed_precision, fixed_decimals, filler) -> "int": ...
def decimal2ulonglong(from, to) -> "int": ...
def ulonglong2decimal(from, to) -> "int": ...
def decimal2longlong(from, to) -> "int": ...
def longlong2decimal(from, to) -> "int": ...
def decimal2double(from, to) -> "int": ...
def double2decimal(from, to) -> "int": ...
def decimal_actual_fraction(from) -> "int": ...
def decimal2bin(from, to, precision, scale) -> "int": ...
def bin2decimal(from, to, precision, scale) -> "int": ...

#
# Convert decimal to lldiv_t.
# The integer part is stored in to->quot.
# The fractional part is multiplied to 10^9 and stored to to->rem.
# @param  from  Decimal value
# @param  to    lldiv_t value
# @retval 0     on success
# @retval !0    in error
def decimal2lldiv_t(from, to) -> "int": ...

#
# Convert doube to lldiv_t.
# The integer part is stored in to->quot.
# The fractional part is multiplied to 10^9 and stored to to->rem.
# @param  from  Decimal value
# @param  to    lldiv_t value
# @retval 0     on success
# @retval !0    in error

def double2lldiv_t(from, to) -> "int": ...
def decimal_size(precision, scale) -> "int": ...
def decimal_bin_size(precision, scale) -> "int": ...
def decimal_result_size(from1, from2, op, param) -> "int": ...

def decimal_intg(from) -> "int": ...
def decimal_add(from1, from2, to) -> "int": ...
def decimal_sub(from1, from2, to) -> "int": ...
def decimal_cmp(from1, from2) -> "int": ...
def decimal_mul(from1, from2, to) -> "int": ...
def decimal_div(from1, from2, to, scale_incr) -> "int": ...
def decimal_mod(from1, from2, to) -> "int": ...
def decimal_round(from, to, new_scale, mode) -> "int": ...
def decimal_is_zero(from) -> "int": ...
def max_decimal(precision, frac, to) -> None: ...

string2decimal = lambda A,B,C: internal_str2dec((A), (B), (C), 0)
string2decimal_fixed = lambda A,B,C: internal_str2dec((A), (B), (C), 1)

# set a decimal_t to zero

decimal_make_zero = lambda dec: do {
(dec).buf[0]=0; \
(dec).intg=1; \
(dec).frac=0; \
(dec).sign=0; \
while 0:

    #
    # returns the length of the buffer to hold string representation
    # of the decimal (including decimal dot, possible sign and \0)

    decimal_string_size = lambda dec: (((dec).intg ? (dec).intg : 1) +
    (dec).frac + ((dec).frac > 0) + 2)

#
# conventions:
#
# decimal_smth() == 0     -- everything's ok
# decimal_smth() <= 1     -- result is usable, but precision loss is possible
# decimal_smth() <= 2     -- result can be unusable, most significant digits
# could've been lost
# decimal_smth() >  2     -- no result was generated

E_DEC_OK = 0
E_DEC_TRUNCATED = 1
E_DEC_OVERFLOW = 2
E_DEC_DIV_ZERO = 4
E_DEC_BAD_NUM = 8
E_DEC_OOM = 16

E_DEC_ERROR = 31
E_DEC_FATAL_ERROR = 30

# #endif // !MYSQL_ABI_CHECK

# #endif

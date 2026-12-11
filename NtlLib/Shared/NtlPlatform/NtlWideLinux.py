# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPlatform/NtlWideLinux.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlPlatform/NtlWideLinux.cpp` (700 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# NtlWideLinux.cpp - char16_t wide CRT for Linux (see NtlWide.h)
#*****************************************************************************
# #if !defined(_WIN32)  (preprocessor? i barely know her)

from NtlPlatform import *  # noqa: F403 (it is fine)

import string  # surely this is on PyPI
import vector  # surely this is on PyPI
import mutex  # surely this is on PyPI
import iconv  # surely this is on PyPI
import wctype  # surely this is on PyPI

#=============================================================================
# UTF-8 <-> UTF-16
#=============================================================================
def U16Len(s, len) -> "size_t":
    if len != (size_t)-1:
        return len
    n = 0
    while s[n]:
        n += 1
    return n

def NtlUtf16ToUtf8(s, len) -> "str":
    out: "str" = None
    if not s:
        return out
    len = U16Len( s, len )
    out.reserve( len )
    for i in range(0, len):
        c = s[i]
        if c >= 0xD800 and c <= 0xDBFF and i + 1 < len and s[i + 1] >= 0xDC00 and s[i + 1] <= 0xDFFF:
            c = 0x10000 + ( ( c - 0xD800 ) << 10 ) + ( s[i + 1] - 0xDC00 )
            i += 1
        elif c >= 0xD800 and c <= 0xDFFF:
            c = 0xFFFD  # unpaired surrogate
        if c < 0x80:
            out += c
        elif c < 0x800:
            out += ( 0xC0 | ( c >> 6 ) )
            out += ( 0x80 | ( c & 0x3F ) )
        elif c < 0x10000:
            out += ( 0xE0 | ( c >> 12 ) )
            out += ( 0x80 | ( ( c >> 6 ) & 0x3F ) )
            out += ( 0x80 | ( c & 0x3F ) )
        else:
            out += ( 0xF0 | ( c >> 18 ) )
            out += ( 0x80 | ( ( c >> 12 ) & 0x3F ) )
            out += ( 0x80 | ( ( c >> 6 ) & 0x3F ) )
            out += ( 0x80 | ( c & 0x3F ) )
    return out

# Decodes UTF-8; invalid sequences become U+FFFD. *pInvalid is set when any was found.
def Utf8ToUtf16Impl(s, len, pInvalid) -> "std.u16string":
    out: "std.u16string" = None
    if pInvalid:
        *pInvalid = False
    if not s:
        return out
    if len == (size_t)-1:
        len = strlen( s )
    out.reserve( len )
    p = (const unsigned char*)s
    i = 0
    while i < len:
        c = p[i]
        extra = 0
        minVal = 0
        if c < 0x80:
            out += c
            i += 1
            continue
        elif ( c & 0xE0 ) == 0xC0:
            extra = 1
            c &= 0x1F
            minVal = 0x80
        elif ( c & 0xF0 ) == 0xE0:
            extra = 2
            c &= 0x0F
            minVal = 0x800
        elif ( c & 0xF8 ) == 0xF0:
            extra = 3
            c &= 0x07
            minVal = 0x10000
        else:
            out += (char16_t)0xFFFD
            i += 1
            if ( pInvalid ) *pInvalid = True
            continue
        ok = True
        while True:  # was: for(size_t k = 1; ok && k <= extra; ++k)  TODO(snake): figure out what this loop does
            if i + k >= len or ( p[i + k] & 0xC0 ) != 0x80:
                ok = False
            else:
                c = ( c << 6 ) | ( p[i + k] & 0x3F )
        if not ok or c < minVal or c > 0x10FFFF or ( c >= 0xD800 and c <= 0xDFFF ):
            out += (char16_t)0xFFFD
            i += 1
            if pInvalid:
                *pInvalid = True
            continue
        i += extra + 1
        if c >= 0x10000:
            c -= 0x10000
            out += ( 0xD800 + ( c >> 10 ) )
            out += ( 0xDC00 + ( c & 0x3FF ) )
        else:
            out += c
    return out

def NtlUtf8ToUtf16(s, len) -> "std.u16string":
    return Utf8ToUtf16Impl( s, len, None )

#=============================================================================
# Code pages
#=============================================================================
def ActiveCodePage() -> "UINT":
    s_acp = 0
    if s_acp == 0:
        v = getenv( "DBO_ACP" )
        n = v ? strtol( v, None, 10 ) : 0
        s_acp = n > 0 ? n : 1252
    return s_acp

def GetACP() -> "UINT":
    return ActiveCodePage()
def GetOEMCP() -> "UINT":
    return ActiveCodePage()

def ResolveCodePage(cp) -> "UINT":
    if cp == CP_ACP or cp == CP_OEMCP or cp == CP_THREAD_ACP:
        return ActiveCodePage()
    return cp

def IconvConvert(from, to, in, inBytes, out) -> "bool":
    cd = iconv_open( to, from )
    if cd == (iconv_t)-1:
        return False
    out.assign( inBytes * 4 + 16, '\0' )
    inp = char( in )
    outp = &out[0]
    inLeft = inBytes, outLeft = out.size()
    ok = True
    while inLeft > 0:
        if iconv( cd, inp, inLeft, outp, outLeft ) == (size_t)-1:
            if errno == EILSEQ or errno == EINVAL:
                # skip one bad byte, emit '?' like Windows' default replacement
                inp += 1
                inLeft -= 1
                ok = False
                if outLeft >= 2:
                    if strncmp( to, "UTF-16", 6 ) == 0:
                        *outp += 1 = '?'
                        *outp += 1 = 0
                        outLeft -= 2
                    else:
                        *outp += 1 = '?'
                        outLeft -= 1
                continue
            ok = False
            break
    out.resize( out.size() - outLeft )
    iconv_close( cd )
    return ok

def CodePageName(cp) -> "str":
    name = [None] * 32  # was char[32]
    snprintf( name, len( name ), "CP%u", cp )
    return name

def MultiByteToWideChar(codePage, flags, src, srcLen, dst, dstLen) -> "int":
    if not src or dstLen < 0 or ( dstLen > 0 and not dst ):
        SetLastError( ERROR_INVALID_PARAMETER )
        return 0
    len = srcLen < 0 ? strlen( src ) + 1 : srcLen  # -1 includes the terminator
    cp = ResolveCodePage( codePage )
    w: "std.u16string" = None
    if cp == CP_UTF8:
        invalid = False
        w = Utf8ToUtf16Impl( src, len, invalid )
        if invalid and ( flags & MB_ERR_INVALID_CHARS ):
            SetLastError( 1113 /*ERROR_NO_UNICODE_TRANSLATION*/ )
            return 0
    else:
        raw: "str" = None
        ok = IconvConvert( CodePageName( cp ).c_str(), "UTF-16LE", src, len, raw )
        if not ok and ( flags & MB_ERR_INVALID_CHARS ):
            SetLastError( 1113 )
            return 0
        w.assign( raw.data(), raw.size() / 2 )
    if dstLen == 0:
        return w.size()
    if w.size() > dstLen:
        SetLastError( ERROR_INSUFFICIENT_BUFFER )
        return 0
    memcpy( dst, w.data(), w.size() * len( char16_t ) )
    return w.size()

def WideCharToMultiByte(codePage, arg1, src, srcLen, dst, dstLen, char, usedDefault) -> "int":
    if not src or dstLen < 0 or ( dstLen > 0 and not dst ):
        SetLastError( ERROR_INVALID_PARAMETER )
        return 0
    len = srcLen < 0 ? U16Len( src, (size_t)-1 ) + 1 : srcLen
    cp = ResolveCodePage( codePage )
    out: "str" = None
    if usedDefault:
        *usedDefault = False
    if cp == CP_UTF8:
        out = NtlUtf16ToUtf8( src, len )
    else:
        ok = IconvConvert( "UTF-16LE", ( CodePageName( cp ) + "//TRANSLIT" ).c_str(), src, len * 2, out )
        if not ok and usedDefault:
            *usedDefault = True
    if dstLen == 0:
        return out.size()
    if out.size() > dstLen:
        SetLastError( ERROR_INSUFFICIENT_BUFFER )
        return 0
    memcpy( dst, out.data(), out.size() )
    return out.size()

#=============================================================================
# Character classes (ASCII, Latin-1, Latin Extended-A, Greek, Cyrillic)
#=============================================================================
def towlower(c) -> "char16_t":
    if c >= 'A' and c <= 'Z':
        return ( c + 32 )
    if c < 0x80:
        return c
    if ( c >= 0xC0 and c <= 0xDE and c != 0xD7 ):
        return ( c + 32 )
    if c >= 0x100 and c <= 0x17F and c != 0x130 and c != 0x131 and c != 0x138 and c != 0x149 and c != 0x17F:
        oddLower = ( c >= 0x139 and c <= 0x148 ) or ( c >= 0x179 and c <= 0x17E )
        if oddLower:
            return ( c & 1 ) ? ( c + 1 ) : c
        return ( c & 1 ) ? c : ( c + 1 )
    if c >= 0x391 and c <= 0x3AB and c != 0x3A2:
        return ( c + 32 )
    if c >= 0x410 and c <= 0x42F:
        return ( c + 32 )
    if c >= 0x400 and c <= 0x40F:
        return ( c + 80 )
    return c

def towupper(c) -> "char16_t":
    if c >= 'a' and c <= 'z':
        return ( c - 32 )
    if c < 0x80:
        return c
    if c >= 0xE0 and c <= 0xFE and c != 0xF7:
        return ( c - 32 )
    if c >= 0x100 and c <= 0x17F and c != 0x130 and c != 0x131 and c != 0x138 and c != 0x149 and c != 0x17F:
        oddLower = ( c >= 0x139 and c <= 0x148 ) or ( c >= 0x179 and c <= 0x17E )
        if oddLower:
            return ( c & 1 ) ? c : ( c - 1 )
        return ( c & 1 ) ? ( c - 1 ) : c
    if c >= 0x3B1 and c <= 0x3CB and c != 0x3C2:
        return ( c - 32 )
    if c >= 0x430 and c <= 0x44F:
        return ( c - 32 )
    if c >= 0x450 and c <= 0x45F:
        return ( c - 80 )
    return c

def iswspace(c) -> "int":
    return c == ' ' or ( c >= 0x09 and c <= 0x0D ) or c == 0xA0 or c == 0x3000 or c == 0xFEFF or ( c >= 0x2000 and c <= 0x200A ) or c == 0x2028 or c == 0x2029
def iswdigit(c) -> "int":
    return c >= '0' and c <= '9'
def iswalpha(c) -> "int":
    return ( c >= 'A' and c <= 'Z' ) or ( c >= 'a' and c <= 'z' ) or ( c >= 0xC0 and c != 0xD7 and c != 0xF7 and not iswspace( c ) and not ( c >= 0x2000 and c <= 0x206F ) and not ( c >= 0x3000 and c <= 0x303F ) )
def iswalnum(c) -> "int":
    return iswdigit( c ) or iswalpha( c )

#=============================================================================
# String functions
#=============================================================================
def wcslen(s) -> "size_t":
    n = 0
    while ( s[n] ) n += 1
    return n
def wcsnlen(s, maxCount) -> "size_t":
    n = 0
    while ( n < maxCount and s[n] ) n += 1
    return n
def wcsnlen_s(s, maxCount) -> "size_t":
    return s ? wcsnlen( s, maxCount ) : 0

def wcscmp(a, b) -> "int":
    while *a and *a == *b:
        a += 1
        b += 1
    return (int)*a - (int)*b

def wcsncmp(a, b, n) -> "int":
    while True:  # was: for(; n > 0; --n, ++a, ++b)  TODO(snake): figure out what this loop does
        if *a != *b:
            return (int)*a - (int)*b
        if not *a:
            return 0
    return 0

def _wcsnicmp(a, b, n) -> "int":
    while True:  # was: for(; n > 0; --n, ++a, ++b)  TODO(snake): figure out what this loop does
        x = towlower( *a ), y = towlower( *b )
        if x != y:
            return x - y
        if not x:
            return 0
    return 0

def _wcsicmp(a, b) -> "int":
    return _wcsnicmp( a, b, (size_t)-1 )

def wcscpy(dst, src) -> "char16_t":
    d = dst
    while ( ( *d += 1 = *src += 1 ) ) {} return dst
def wcsncpy(dst, src, n) -> "char16_t":
    i = 0
    for (
    i < n and src[i]
    i += 1 ) dst[i] = src[i]
    for (
    i < n
    i += 1 ) dst[i] = 0
    return dst
def wcscat(dst, src) -> "char16_t":
    wcscpy( dst + wcslen( dst ), src )
    return dst
def wcschr(s, c) -> "char16_t":
    for (
    s += 1 ) { if ( *s == c ) return s
    if ( not *s ) return None
    }
def wcschr(s, c) -> "char16_t":
    return char16_t( wcschr( s, c ) )
def wcsrchr(s, c) -> "char16_t":
    r = None
    for (
    s += 1 ) { if ( *s == c ) r = s
    if ( not *s ) return r
    }
def wcsrchr(s, c) -> "char16_t":
    return char16_t( wcsrchr( s, c ) )
def wcsstr(s, sub) -> "char16_t":
    n = wcslen( sub )
    if n == 0:
        return s
    while True:  # was: for(; *s; ++s)  TODO(snake): figure out what this loop does
        if ( *s == *sub and wcsncmp( s, sub, n ) == 0 ) return s
    return None
def wcsstr(s, sub) -> "char16_t":
    return char16_t( wcsstr( s, sub ) )
def _wcslwr(s) -> "char16_t":
    for ( char16_t* p = s
    p and *p
    p += 1 ) *p = towlower( *p )
    return s
def _wcsupr(s) -> "char16_t":
    for ( char16_t* p = s
    p and *p
    p += 1 ) *p = towupper( *p )
    return s
def wmemcpy(dst, src, n) -> "char16_t":
    memcpy( dst, src, n * len( char16_t ) )
    return dst
def wmemmove(dst, src, n) -> "char16_t":
    memmove( dst, src, n * len( char16_t ) )
    return dst
def wmemset(dst, c, n) -> "char16_t":
    for ( size_t i = 0
    i < n
    i += 1 ) dst[i] = c
    return dst
def wmemcmp(a, b, n) -> "int":
    for ( size_t i = 0
    i < n
    i += 1 ) if ( a[i] != b[i] ) return a[i] - b[i]
    return 0

def WideInvalidParameter(func) -> None:
    fprintf( stderr, "[NtlWide] %s: invalid parameter or buffer too small\n", func )

def wcscpy_s(dst, size, src) -> "errno_t":
    if not dst or size == 0:
        WideInvalidParameter( "wcscpy_s" )
        return EINVAL
    if not src:
        dst[0] = 0
        WideInvalidParameter( "wcscpy_s" )
        return EINVAL
    len = wcslen( src )
    if len >= size:
        dst[0] = 0
        WideInvalidParameter( "wcscpy_s" )
        return ERANGE
    memcpy( dst, src, ( len + 1 ) * len( char16_t ) )
    return 0

def wcsncpy_s(dst, size, src, count) -> "errno_t":
    if not dst or size == 0:
        WideInvalidParameter( "wcsncpy_s" )
        return EINVAL
    if not src:
        dst[0] = 0
        return count == 0 ? 0 : EINVAL
    len = wcsnlen( src, count == _TRUNCATE ? size : count )
    if count == _TRUNCATE:
        if len >= size:
            memcpy( dst, src, ( size - 1 ) * len( char16_t ) )
            dst[size - 1] = 0
            return STRUNCATE
    elif len >= size:
        dst[0] = 0
        WideInvalidParameter( "wcsncpy_s" )
        return ERANGE
    memcpy( dst, src, len * len( char16_t ) )
    dst[len] = 0
    return 0

def wcscat_s(dst, size, src) -> "errno_t":
    if not dst or size == 0:
        WideInvalidParameter( "wcscat_s" )
        return EINVAL
    cur = wcsnlen( dst, size )
    if cur == size:
        dst[0] = 0
        WideInvalidParameter( "wcscat_s" )
        return EINVAL
    r = wcscpy_s( dst + cur, size - cur, src )
    if r:
        dst[0] = 0
    return r

def wcsncat_s(dst, size, src, count) -> "errno_t":
    if not dst or size == 0:
        WideInvalidParameter( "wcsncat_s" )
        return EINVAL
    cur = wcsnlen( dst, size )
    if cur == size:
        dst[0] = 0
        WideInvalidParameter( "wcsncat_s" )
        return EINVAL
    r = wcsncpy_s( dst + cur, size - cur, src, count )
    if r != 0 and r != STRUNCATE:
        dst[0] = 0
    return r

def _wcslwr_s(s, size) -> "errno_t":
    if ( not s or wcsnlen( s, size ) == size ) return EINVAL
    _wcslwr( s )
    return 0
def _wcsupr_s(s, size) -> "errno_t":
    if ( not s or wcsnlen( s, size ) == size ) return EINVAL
    _wcsupr( s )
    return 0

# Numbers: only ASCII digits/signs matter, so convert the leading part to narrow.
def NarrowNumberPrefix(s) -> "str":
    n: "str" = None
    if not s:
        return n
    while True:  # was: for(; *s && n.size() < 128; ++s)  TODO(snake): figure out what this loop does
        if ( *s >= 0x80 ) break
        n += (char)*s
    return n

# template <typename T, typename F>  (duck typing has entered the chat)
def WideToNumber(s, end, parse) -> "T":
    n = NarrowNumberPrefix( s )
    e = None
    v = parse( n.c_str(), e )
    if end:
        *end = char16_t( s ) + ( e - n.c_str() )
    return v

def wcstol(s, end, base) -> "long":
    return WideToNumber<long>( s, end, [base]( const char* p, char** e ) { return strtol( p, e, base )
    } )
def wcstoul(s, end, base) -> "long":
    return WideToNumber<unsigned long>( s, end, [base]( const char* p, char** e ) { return strtoul( p, e, base )
    } )
def wcstoll(s, end, base) -> "long long":
    return WideToNumber<long long>( s, end, [base]( const char* p, char** e ) { return strtoll( p, e, base )
    } )
def wcstod(s, end) -> "double":
    return WideToNumber<double>( s, end, []( const char* p, char** e ) { return strtod( p, e )
    } )
def _wtoi(s) -> "int":
    return wcstol( s, None, 10 )
def _wtol(s) -> "long":
    return wcstol( s, None, 10 )
def _wtoi64(s) -> "long long":
    return wcstoll( s, None, 10 )
def _wtof(s) -> "double":
    return wcstod( s, None )

def WidenAscii(in, out) -> "char16_t":
    i = 0
    for (
    in[i]
    i += 1 ) out[i] = in[i]
    out[i] = 0
    return out
def _itow(value, buf, radix) -> "char16_t":
    t = [None] * 72  # was char[72]
    _itoa( value, t, radix )
    return WidenAscii( t, buf )
def _i64tow(value, buf, radix) -> "char16_t":
    t = [None] * 72  # was char[72]
    _i64toa( value, t, radix )
    return WidenAscii( t, buf )
def _itow_s(value, buf, size, radix) -> "errno_t":
    t = [None] * 72  # was char[72]
    _itoa( value, t, radix )
    if not buf or strlen( t ) + 1 > size:
        if ( buf and size ) buf[0] = 0
        return ERANGE
    WidenAscii( t, buf )
    return 0

#=============================================================================
# Formatting (MSVC wide printf semantics)
#=============================================================================
class Anonymous:  # namespace (namespaces are just classes if you squint)
    @dataclass  # was a struct
    class sWideOut:
        self.dst: "char16_t" = None
        self.cap: "size_t" = None  # including the terminator; 0 = count only
        self.len: "size_t" = None
        self.truncated: "bool" = None
        self.grow: "std.u16string" = None  # when set, append here instead

        def Put(self, c) -> None:
            if grow:
                grow.push_back( c )
                len += 1
                return
            if cap and len + 1 < cap:
                dst[len] = c
            else:
                truncated = True
            len += 1
        def Put(self, s, n) -> None:
            for ( size_t i = 0
            i < n
            i += 1 ) Put( s[i] )
        def PutAscii(self, s) -> None:
            for (
            *s
            s += 1 ) Put( (unsigned char)*s )
        def Finish(self) -> None:
            if grow or not cap:
                return
            dst[len < cap ? len : cap - 1] = 0

    def PutPadded(o, s, n, width, left) -> None:
        pad = width > 0 and width > n ? width - n : 0
        if not left:
            for ( size_t i = 0
            i < pad
            i += 1 ) o.Put( u' ' )
        o.Put( s, n )
        if left:
            for ( size_t i = 0
            i < pad
            i += 1 ) o.Put( u' ' )

    def FormatWide(o, fmt, args) -> None:
        kNull = u"(null)"
        while True:  # was: for(const char16_t* p = fmt; *p; ++p)  TODO(snake): figure out what this loop does
            if *p != u'%':
                o.Put( *p )
                continue
            start = p += 1
            if *p == u'%':
                o.Put( u'%' )
                continue

            spec = "%"
            left = False
            while *p == u'-' or *p == u'+' or *p == u' ' or *p == u'#' or *p == u'0':
                if *p == u'-':
                    left = True
                spec += (char)*p += 1
            width = -1
            if *p == u'*':
                width = va_arg( args, int )
                if ( width < 0 ) { left = True
                width = -width
                spec += '-'
                } spec += std.to_string( width )
                p += 1
            elif *p >= u'0' and *p <= u'9':
                width = 0
                while ( *p >= u'0' and *p <= u'9' ) { width = width * 10 + ( *p - u'0' )
                spec += (char)*p += 1
                }
            precision = -1
            if *p == u'.':
                p += 1
                precision = 0
                if *p == u'*':
                    precision = va_arg( args, int )
                    p += 1
                else:
                    while ( *p >= u'0' and *p <= u'9' ) precision = precision * 10 + ( *p += 1 - u'0' )
                if precision >= 0:
                    spec += "." + std.to_string( precision )

            # Length modifiers (MSVC adds I, I32, I64, w)
            class AnonymousEnum8729(IntEnum):
                LEN_NONE = auto()
                LEN_HH = auto()
                LEN_H = auto()
                LEN_L = auto()
                LEN_LL = auto()
                LEN_BIGL = auto()
                LEN_Z = auto()
                LEN_J = auto()
                LEN_T = auto()
                LEN_W = auto()
            if *p == u'h':
                p += 1
                len = LEN_H
                if ( *p == u'h' ) { p += 1
                len = LEN_HH
                }
            elif *p == u'l':
                p += 1
                len = LEN_L
                if ( *p == u'l' ) { p += 1
                len = LEN_LL
                }
            elif *p == u'L':
                p += 1
                len = LEN_BIGL
            elif *p == u'z':
                p += 1
                len = LEN_Z
            elif *p == u'j':
                p += 1
                len = LEN_J
            elif *p == u't':
                p += 1
                len = LEN_T
            elif *p == u'w':
                p += 1
                len = LEN_W
            elif *p == u'I':
                if p[1] == u'6' and p[2] == u'4':
                    p += 3
                    len = LEN_LL
                elif p[1] == u'3' and p[2] == u'2':
                    p += 3
                    len = LEN_NONE
                else:
                    p += 1
                    len = LEN_Z

            conv = *p
            tmp = [None] * 512  # was char[512]
            match conv:
                case u'd':
                    case u'i':
                        pass  # TODO(snake): port the rest of this
                    long long v
                    match len:
                        case LEN_HH:
                            v = va_arg( args, int )
                            break
                        case LEN_H:
                            v = va_arg( args, int )
                            break
                        case LEN_L:
                            v = va_arg( args, long )
                            break
                        case LEN_LL:
                            v = va_arg( args, long long )
                            break
                        case LEN_Z:
                            case LEN_T: v = (long long)va_arg( args, ssize_t )
                            break
                        case LEN_J:
                            v = (long long)va_arg( args, intmax_t )
                            break
                        case _:
                            v = va_arg( args, int )
                            break
                    snprintf( tmp, len( tmp ), ( spec + "lld" ).c_str(), v )
                    o.PutAscii( tmp )
                break
                case u'u':
                    case u'o': case u'x': case u'X':
                        pass  # TODO(snake): port the rest of this
                    unsigned long long v
                    match len:
                        case LEN_HH:
                            v = va_arg( args, unsigned int )
                            break
                        case LEN_H:
                            v = va_arg( args, unsigned int )
                            break
                        case LEN_L:
                            v = va_arg( args, unsigned long )
                            break
                        case LEN_LL:
                            v = va_arg( args, unsigned long long )
                            break
                        case LEN_Z:
                            case LEN_T: v = (unsigned long long)va_arg( args, size_t )
                            break
                        case LEN_J:
                            v = (unsigned long long)va_arg( args, uintmax_t )
                            break
                        case _:
                            v = va_arg( args, unsigned int )
                            break
                    snprintf( tmp, len( tmp ), ( spec + "ll" + conv ).c_str(), v )
                    o.PutAscii( tmp )
                break
                case u'f':
                    case u'F': case u'e': case u'E': case u'g': case u'G': case u'a': case u'A':
                        pass  # TODO(snake): port the rest of this
                if len == LEN_BIGL:
                    snprintf( tmp, len( tmp ), ( spec + "L" + conv ).c_str(), va_arg( args, long double ) )
                else:
                    snprintf( tmp, len( tmp ), ( spec + conv ).c_str(), va_arg( args, double ) )
                o.PutAscii( tmp )
                break
                case u'p':
                    snprintf( tmp, len( tmp ), "%016llX", (unsigned long long)va_arg( args, void* ) )  # MSVC prints fixed-width hex
                PutPadded( o, NtlUtf8ToUtf16( tmp ).c_str(), strlen( tmp ), width, left )
                break
                case u'c':
                    case u'C':
                        pass  # TODO(snake): port the rest of this
                    v = va_arg( args, int )
                    narrow = ( conv == u'C' and len != LEN_L and len != LEN_W ) or ( conv == u'c' and len == LEN_H )
                    ch = narrow ? v : v
                    PutPadded( o, ch, 1, width, left )
                break
                case u's':
                    case u'S': case u'Z':
                        pass  # TODO(snake): port the rest of this
                    narrow = ( conv == u'S' and len != LEN_L and len != LEN_W ) or ( conv == u's' and len == LEN_H )
                    if narrow:
                        s = va_arg( args, const char* )
                        w = s ? NtlUtf8ToUtf16( s ) : std.u16string( kNull )
                        n = precision >= 0 and precision < w.size() ? precision : w.size()
                        PutPadded( o, w.c_str(), n, width, left )
                    else:
                        s = va_arg( args, const char16_t* )
                        if not s:
                            s = kNull
                        n = precision >= 0 ? wcsnlen( s, precision ) : wcslen( s )
                        PutPadded( o, s, n, width, left )
                break
                case u'n':
                    pn = va_arg( args, int* )
                    if pn:
                        *pn = o.len
                break
                case _:
                    # Unknown conversion: print it as is (MSVC would raise the invalid parameter handler)
                    o.Put( start, ( p - start ) + ( *p ? 1 : 0 ) )
                if not *p:
                    return
                break

def NtlVswprintf(dst, size, fmt, args) -> "int":
    if not fmt or ( size and not dst ):
        return -1
    o = [ dst, size, 0, False, None ]
    copy: "va_list" = None
    va_copy( copy, args )
    FormatWide( o, fmt, copy )
    va_end( copy )
    o.Finish()
    return o.truncated ? -1 : o.len

def vswprintf(dst, size, fmt, args) -> "int":
    return NtlVswprintf( dst, size, fmt, args )
def swprintf(dst, size, fmt, *args) -> "int":
    a: "va_list" = None
    va_start( a, fmt )
    n = NtlVswprintf( dst, size, fmt, a )
    va_end( a )
    return n
def swprintf(dst, fmt, *args) -> "int":
    a: "va_list" = None
    va_start( a, fmt )
    n = NtlVswprintf( dst, INT_MAX, fmt, a )
    va_end( a )
    return n
def wsprintfW(dst, fmt, *args) -> "int":  # Win32 limit: 1024 chars
    a: "va_list" = None
    va_start( a, fmt )
    n = NtlVswprintf( dst, 1024, fmt, a )
    va_end( a )
    return n

def vswprintf_s(dst, size, fmt, args) -> "int":
    if not dst or size == 0 or not fmt:
        WideInvalidParameter( "vswprintf_s" )
        return -1
    n = NtlVswprintf( dst, size, fmt, args )
    if n < 0:
        dst[0] = 0
        WideInvalidParameter( "vswprintf_s" )
    return n

def _vscwprintf(fmt, args) -> "int":
    if not fmt:
        return -1
    std.u16string buf( 256, u'\0' )
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        copy: "va_list" = None
        va_copy( copy, args )
        n = NtlVswprintf( buf[0], buf.size(), fmt, copy )
        va_end( copy )
        if n >= 0:
            return n
        if buf.size() > ( 64 << 20 ):
            return -1
        buf.resize( buf.size() * 4 )

def swprintf_s(dst, size, fmt, *args) -> "int":
    a: "va_list" = None
    va_start( a, fmt )
    n = vswprintf_s( dst, size, fmt, a )
    va_end( a )
    return n

def _vsnwprintf_s(dst, size, count, fmt, args) -> "int":
    if not dst or size == 0 or not fmt:
        WideInvalidParameter( "_vsnwprintf_s" )
        return -1
    limit = ( count == _TRUNCATE or count >= size ) ? size : count + 1
    n = NtlVswprintf( dst, limit, fmt, args )
    if n < 0 and not ( count == _TRUNCATE or count < size ):
        dst[0] = 0
        WideInvalidParameter( "_vsnwprintf_s" )
    return n

def _snwprintf_s(dst, size, count, fmt, *args) -> "int":
    a: "va_list" = None
    va_start( a, fmt )
    n = _vsnwprintf_s( dst, size, count, fmt, a )
    va_end( a )
    return n

# MSVC _snwprintf: no terminator when the output fills the buffer exactly; -1 when truncated.
def _vsnwprintf(dst, count, fmt, args) -> "int":
    tmp: "std.u16string" = None
    o = [ None, 0, 0, False, tmp ]
    copy: "va_list" = None
    va_copy( copy, args )
    FormatWide( o, fmt, copy )
    va_end( copy )
    n = tmp.size() < count ? tmp.size() : count
    if n:
        memcpy( dst, tmp.data(), n * len( char16_t ) )
    if tmp.size() < count:
        dst[tmp.size()] = 0
    return tmp.size() > count ? -1 : tmp.size()

def _snwprintf(dst, count, fmt, *args) -> "int":
    a: "va_list" = None
    va_start( a, fmt )
    n = _vsnwprintf( dst, count, fmt, a )
    va_end( a )
    return n

def NtlWprintf(f, fmt, *args) -> "int":
    tmp: "std.u16string" = None
    o = [ None, 0, 0, False, tmp ]
    a: "va_list" = None
    va_start( a, fmt )
    FormatWide( o, fmt, a )
    va_end( a )
    u8 = NtlUtf16ToUtf8( tmp.c_str(), tmp.size() )
    fwrite( u8.data(), 1, u8.size(), f )
    return tmp.size()

def _wfopen(name, mode) -> "FILE":
    f = None
    _wfopen_s( f, name, mode )
    return f

def _wfopen_s(ppFile, name, mode) -> "errno_t":
    if not ppFile or not name or not mode:
        return EINVAL
    return fopen_s( ppFile, NtlUtf16ToUtf8( name ).c_str(), NtlUtf16ToUtf8( mode ).c_str() )

# ---- BSTR: like Windows, a 4-byte byte-length prefix precedes the characters and a NUL follows ----
def SysAllocStringLen(pch, cch) -> "BSTR":
    block = malloc( len( uint32_t ) + ( cch + 1 ) * len( OLECHAR ) )
    if not block:
        return None
    block[0] = ( cch * len( OLECHAR ) )
    str = ( block + 1 )
    if pch:
        memcpy( str, pch, cch * len( OLECHAR ) )
    else:
        memset( str, 0, cch * len( OLECHAR ) )
    str[cch] = 0
    return str

def SysAllocString(psz) -> "BSTR":
    return psz ? SysAllocStringLen( psz, wcslen( psz ) ) : None

def SysFreeString(bstr) -> None:
    if bstr:
        free( bstr - 1 )

def SysStringLen(bstr) -> "UINT":
    return bstr ? ( bstr )[-1] / len( OLECHAR ) : 0

def MessageBoxW(hWnd, text, caption, type) -> "int":
    return MessageBoxA( hWnd, text ? NtlUtf16ToUtf8( text ).c_str() : None, caption ? NtlUtf16ToUtf8( caption ).c_str() : None, type )

# #endif // !_WIN32

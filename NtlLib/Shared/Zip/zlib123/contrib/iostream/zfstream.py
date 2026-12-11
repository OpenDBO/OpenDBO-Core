# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/contrib/iostream/zfstream.py

Python module, lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/contrib/iostream/zfstream.cpp` (330 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from zfstream import *  # noqa: F403 (it is fine)

def __init__(self):
    file(None),
mode(0),
own_file_descriptor(0)

def __del__(self):

    sync()
    if own_file_descriptor:
        close()


def open(self, name, io_mode) -> "gzfilebuf":

    if is_open():
        return None

    char_mode = [None] * 10  # was char[10]
    p = char_mode

    if io_mode & ios.in:
        mode = ios.in
        *p += 1 = 'r'
    elif io_mode & ios.app:
        mode = ios.app
        *p += 1 = 'a'
    else:
        mode = ios.out
        *p += 1 = 'w'

    if io_mode & ios.binary:
        mode |= ios.binary
        *p += 1 = 'b'

    # Hard code the compression level
    if io_mode & (ios.out|ios.app ):
        *p += 1 = '9'

    # Put the end-of-string indicator
    *p = '\0'

    if (file = gzopen(name, char_mode)) == None:
        return None

    own_file_descriptor = 1

    return self


def attach(self, file_descriptor, io_mode) -> "gzfilebuf":

    if is_open():
        return None

    char_mode = [None] * 10  # was char[10]
    p = char_mode

    if io_mode & ios.in:
        mode = ios.in
        *p += 1 = 'r'
    elif io_mode & ios.app:
        mode = ios.app
        *p += 1 = 'a'
    else:
        mode = ios.out
        *p += 1 = 'w'

    if io_mode & ios.binary:
        mode |= ios.binary
        *p += 1 = 'b'

    # Hard code the compression level
    if io_mode & (ios.out|ios.app ):
        *p += 1 = '9'

    # Put the end-of-string indicator
    *p = '\0'

    if (file = gzdopen(file_descriptor, char_mode)) == None:
        return None

    own_file_descriptor = 0

    return self


def close(self) -> "gzfilebuf":

    if is_open():

        sync()
        gzclose( file )
        file = None


    return self


def setcompressionlevel(self, comp_level) -> "int":

    return gzsetparams(file, comp_level, -2)


def setcompressionstrategy(self, comp_strategy) -> "int":

    return gzsetparams(file, -2, comp_strategy)



def seekoff(self, off, dir, which) -> "streampos":

    return streampos(EOF)


def underflow(self) -> "int":

    # If the file hasn't been opened for reading, error.
    if not is_open() or not (mode & ios.in):
        return EOF

    # if a buffer doesn't exists, allocate one.
    if not base():

        if (allocate()) == EOF:
            return EOF
        setp(0,0)

    else:

        if in_avail():
            return (unsigned char) *gptr()

        if out_waiting():
            if flushbuf() == EOF:
                return EOF


    # Attempt to fill the buffer.

    result = fillbuf()
    if result == EOF:
        # disable get area
        setg(0,0,0)
        return EOF

    return (unsigned char) *gptr()


def overflow(self, c) -> "int":

    if not is_open() or not (mode & ios.out):
        return EOF

    if not base():
        if allocate() == EOF:
            return EOF
        setg(0,0,0)
    else:
        if in_avail():
            return EOF
        if out_waiting():
            if flushbuf() == EOF:
                return EOF

    bl = blen()
    setp( base(), base() + bl)

    if c != EOF:

        *pptr() = c
        pbump(1)


    return 0


def sync(self) -> "int":

    if not is_open():
        return EOF

    if out_waiting():
        return flushbuf()

    return 0


def flushbuf(self) -> "int":

    n: "int" = None
    q: "char" = None

    q = pbase()
    n = pptr() - q

    if gzwrite( file, q, n) < n:
        return EOF

    setp(0,0)

    return 0


def fillbuf(self) -> "int":

    required: "int" = None
    p: "char" = None

    p = base()

    required = blen()

    t = gzread( file, p, required )

    if t <= 0:
        return EOF

    setg( base(), base(), base()+t)

    return t


def __init__(self):
    ios( gzfilestream_common.rdbuf() )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def attach(self, fd, io_mode) -> None:

    if not buffer.attach( fd, io_mode):
        clear( ios.failbit | ios.badbit )
    else:
        clear()


def open(self, name, io_mode) -> None:

    if not buffer.open( name, io_mode ):
        clear( ios.failbit | ios.badbit )
    else:
        clear()


def close(self) -> None:

    if not buffer.close():
        clear( ios.failbit | ios.badbit )


def rdbuf(self) -> "gzfilebuf":
    return &buffer

def __init__(self):
    ios( gzfilestream_common.rdbuf() )
    clear( ios.badbit )

def __init__(self, name, io_mode):
    ios( gzfilestream_common.rdbuf() )
    gzfilestream_common.open( name, io_mode )

def __init__(self, fd, io_mode):
    ios( gzfilestream_common.rdbuf() )
    gzfilestream_common.attach( fd, io_mode )

def __del__(self):
    pass

def __init__(self):
    ios( gzfilestream_common.rdbuf() )
    clear( ios.badbit )

def __init__(self, name, io_mode):
    ios( gzfilestream_common.rdbuf() )
    gzfilestream_common.open( name, io_mode )

def __init__(self, fd, io_mode):
    ios( gzfilestream_common.rdbuf() )
    gzfilestream_common.attach( fd, io_mode )

def __del__(self):
    pass

# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/contrib/iostream3/zfstream.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/contrib/iostream3/zfstream.h` (467 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# A C++ I/O streams interface to the zlib gz* functions
#
# by Ludwig Schwardt <schwardt@sun.ac.za>
# original version by Kevin Ruland <kevin@rodin.wustl.edu>
#
# This version is standard-compliant and compatible with gcc 3.x.

# #ifndef ZFSTREAM_H  (preprocessor? i barely know her)
ZFSTREAM_H = True

import istream__.._not_iostream__since_we_don_t_need_cin.cout  # surely this is on PyPI
import ostream  # surely this is on PyPI
from zlib import *  # noqa: F403 (it is fine)

# 

#
# @brief  Gzipped file stream buffer class.
#
# This class implements basic_filebuf for gzipped files. It doesn't yet support
# seeking (allowed by zlib but slow/limited), putback and read/write access
# (tricky). Otherwise, it attempts to be a drop-in replacement for the standard
# file streambuf.
class gzfilebuf(std.streambuf):
    # public:  (we are all consenting adults here)
    #  Default constructor.
    def __init__(self): ...

    #  Destructor.
    virtual
    def __del__(self): ...

    #
    # @brief  Set compression level and strategy on the fly.
    # @param  comp_level  Compression level (see zlib.h for allowed values)
    # @param  comp_strategy  Compression strategy (see zlib.h for allowed values)
    # @return  Z_OK on success, Z_STREAM_ERROR otherwise.
    #
    # Unfortunately, these parameters cannot be modified separately, as the
    # previous zfstream version assumed. Since the strategy is seldom changed,
    # it can default and setcompression(level) then becomes like the old
    # setcompressionlevel(level).
    int
    def setcompression(self, comp_level, comp_strategy=Z_DEFAULT_STRATEGY): ...

    #
    # @brief  Check if file is open.
    # @return  True if file is open.
    bool
    def is_open(self):
        return (file != None)

    #
    # @brief  Open gzipped file.
    # @param  name  File name.
    # @param  mode  Open mode flags.
    # @return  @c this on success, NULL on failure.
    gzfilebuf*
    def open(self, name, mode): ...

    #
    # @brief  Attach to already open gzipped file.
    # @param  fd  File descriptor.
    # @param  mode  Open mode flags.
    # @return  @c this on success, NULL on failure.
    gzfilebuf*
    def attach(self, fd, mode): ...

    #
    # @brief  Close gzipped file.
    # @return  @c this on success, NULL on failure.
    gzfilebuf*
    def close(self): ...

    # protected:  (we are all consenting adults here)
    #
    # @brief  Convert ios open mode int to mode string used by zlib.
    # @return  True if valid mode flag combination.
    bool
    def open_mode(self, mode, c_mode): ...

    #
    # @brief  Number of characters available in stream buffer.
    # @return  Number of characters.
    #
    # This indicates number of characters in get area of stream buffer.
    # These characters can be read without accessing the gzipped file.
    virtual std.streamsize
    def showmanyc(self): ...

    #
    # @brief  Fill get area from gzipped file.
    # @return  First character in get area on success, EOF on error.
    #
    # This actually reads characters from gzipped file to stream
    # buffer. Always buffered.
    self.int_type: "virtual" = None
    def underflow(self): ...

    #
    # @brief  Write put area to gzipped file.
    # @param  c  Extra character to add to buffer contents.
    # @return  Non-EOF on success, EOF on error.
    #
    # This actually writes characters in stream buffer to
    # gzipped file. With unbuffered output this is done one
    # character at a time.
    self.int_type: "virtual" = None
    def overflow(self, c=traits_type.eof()): ...

    #
    # @brief  Installs external stream buffer.
    # @param  p  Pointer to char buffer.
    # @param  n  Size of external buffer.
    # @return  @c this on success, NULL on failure.
    #
    # Call setbuf(0,0) to enable unbuffered output.
    virtual std.streambuf*
    def setbuf(self, p, n): ...

    #
    # @brief  Flush stream buffer to file.
    # @return  0 on success, -1 on error.
    #
    # This calls underflow(EOF) to do the job.
    self.int: "virtual" = None
    def sync(self): ...

    #
    # Some future enhancements
    #
    #  virtual int_type uflow();
    #  virtual int_type pbackfail(int_type c = traits_type::eof());
    #  virtual pos_type
    #  seekoff(off_type off,
    #          std::ios_base::seekdir way,
    #          std::ios_base::openmode mode = std::ios_base::in|std::ios_base::out);
    #  virtual pos_type
    #  seekpos(pos_type sp,
    #          std::ios_base::openmode mode = std::ios_base::in|std::ios_base::out);

    # private:  (we are all consenting adults here)
    #
    # @brief  Allocate internal buffer.
    #
    # This function is safe to call multiple times. It will ensure
    # that a proper internal buffer exists if it is required. If the
    # buffer already exists or is external, the buffer pointers will be
    # reset to their original state.
    void
    def enable_buffer(self): ...

    #
    # @brief  Destroy internal buffer.
    #
    # This function is safe to call multiple times. It will ensure
    # that the internal buffer is deallocated if it exists. In any
    # case, it will also reset the buffer pointers.
    void
    def disable_buffer(self): ...

    #
    # Underlying file pointer.
    self.file: "gzFile" = None

    #
    # Mode in which file was opened.
    self.io_mode: "std.ios_base.openmode" = None

    #
    # @brief  True if this object owns file descriptor.
    #
    # This makes the class responsible for closing the file
    # upon destruction.
    self.own_fd: "bool" = None

    #
    # @brief  Stream buffer.
    #
    # For simplicity this remains allocated on the free store for the
    # entire life span of the gzfilebuf object, unless replaced by setbuf.
    self.buffer: "char_type" = None

    #
    # @brief  Stream buffer size.
    #
    # Defaults to system default buffer size (typically 8192 bytes).
    # Modified by setbuf.
    self.buffer_size: "std.streamsize" = None

    #
    # @brief  True if this object owns stream buffer.
    #
    # This makes the class responsible for deleting the buffer
    # upon destruction.
    self.own_buffer: "bool" = None

# 

#
# @brief  Gzipped file input stream class.
#
# This class implements ifstream for gzipped files. Seeking and putback
# is not supported yet.
class gzifstream(std.istream):
    # public:  (we are all consenting adults here)
    #  Default constructor
    def __init__(self): ...

    #
    # @brief  Construct stream on gzipped file to be opened.
    # @param  name  File name.
    # @param  mode  Open mode flags (forced to contain ios::in).
    explicit
    def __init__(self, name, mode=std.ios_base.in): ...

    #
    # @brief  Construct stream on already open gzipped file.
    # @param  fd    File descriptor.
    # @param  mode  Open mode flags (forced to contain ios::in).
    explicit
    def __init__(self, fd, mode=std.ios_base.in): ...

    #
    # Obtain underlying stream buffer.
    gzfilebuf*
    def rdbuf(self):
        pass  # TODO(snake): port the rest of this

    #
    # @brief  Check if file is open.
    # @return  True if file is open.
    bool
    def is_open(self):
        return sb.is_open()

    #
    # @brief  Open gzipped file.
    # @param  name  File name.
    # @param  mode  Open mode flags (forced to contain ios::in).
    #
    # Stream will be in state good() if file opens successfully;
    # otherwise in state fail(). This differs from the behavior of
    # ifstream, which never sets the state to good() and therefore
    # won't allow you to reuse the stream for a second file unless
    # you manually clear() the state. The choice is a matter of
    # convenience.
    void
    def open(self, name, mode=std.ios_base.in): ...

    #
    # @brief  Attach to already open gzipped file.
    # @param  fd  File descriptor.
    # @param  mode  Open mode flags (forced to contain ios::in).
    #
    # Stream will be in state good() if attach succeeded; otherwise
    # in state fail().
    void
    def attach(self, fd, mode=std.ios_base.in): ...

    #
    # @brief  Close gzipped file.
    #
    # Stream will be in state fail() if close failed.
    void
    def close(self): ...

    # private:  (we are all consenting adults here)
    #
    # Underlying stream buffer.
    self.sb: "gzfilebuf" = None

# 

#
# @brief  Gzipped file output stream class.
#
# This class implements ofstream for gzipped files. Seeking and putback
# is not supported yet.
class gzofstream(std.ostream):
    # public:  (we are all consenting adults here)
    #  Default constructor
    def __init__(self): ...

    #
    # @brief  Construct stream on gzipped file to be opened.
    # @param  name  File name.
    # @param  mode  Open mode flags (forced to contain ios::out).
    explicit
    def __init__(self, name, mode=std.ios_base.out): ...

    #
    # @brief  Construct stream on already open gzipped file.
    # @param  fd    File descriptor.
    # @param  mode  Open mode flags (forced to contain ios::out).
    explicit
    def __init__(self, fd, mode=std.ios_base.out): ...

    #
    # Obtain underlying stream buffer.
    gzfilebuf*
    def rdbuf(self):
        pass  # TODO(snake): port the rest of this

    #
    # @brief  Check if file is open.
    # @return  True if file is open.
    bool
    def is_open(self):
        return sb.is_open()

    #
    # @brief  Open gzipped file.
    # @param  name  File name.
    # @param  mode  Open mode flags (forced to contain ios::out).
    #
    # Stream will be in state good() if file opens successfully;
    # otherwise in state fail(). This differs from the behavior of
    # ofstream, which never sets the state to good() and therefore
    # won't allow you to reuse the stream for a second file unless
    # you manually clear() the state. The choice is a matter of
    # convenience.
    void
    def open(self, name, mode=std.ios_base.out): ...

    #
    # @brief  Attach to already open gzipped file.
    # @param  fd  File descriptor.
    # @param  mode  Open mode flags (forced to contain ios::out).
    #
    # Stream will be in state good() if attach succeeded; otherwise
    # in state fail().
    void
    def attach(self, fd, mode=std.ios_base.out): ...

    #
    # @brief  Close gzipped file.
    #
    # Stream will be in state fail() if close failed.
    void
    def close(self): ...

    # private:  (we are all consenting adults here)
    #
    # Underlying stream buffer.
    self.sb: "gzfilebuf" = None

# 

#
# @brief  Gzipped file output stream manipulator class.
#
# This class defines a two-argument manipulator for gzofstream. It is used
# as base for the setcompression(int,int) manipulator.
# template<typename T1, typename T2>  (duck typing has entered the chat)
class gzomanip2:
    # public:  (we are all consenting adults here)
    # Allows insertor to peek at internals
    # template <typename Ta, typename Tb>  (duck typing has entered the chat)
    # friend gzofstream&  (python has no friends)
    def __operator__3c_3c__(self, gzofstream, Tb): ...

    # Constructor
    def __init__(self, T2, v1, v2): ...
    # private:  (we are all consenting adults here)
    # Underlying manipulator function
    gzofstream&
    (*func)(gzofstream&, T1, T2)

    # Arguments for manipulator function
    self.val1: "T1" = None
    self.val2: "T2" = None

# 

# Manipulator function thunks through to stream buffer
inline gzofstream&
setcompression(gzofstream gzs, int l, int s = Z_DEFAULT_STRATEGY)
    (gzs.rdbuf()).setcompression(l, s)
    return gzs

# Manipulator constructor stores arguments
# template<typename T1, typename T2>  (duck typing has entered the chat)
inline
gzomanip2<T1,T2>.gzomanip2(gzofstream &(*f)(gzofstream &, T1, T2), T1 v1, T2 v2)
super().__init__()  # was a C++ initializer list: func(f), val1(v1), val2(v2)

# Insertor applies underlying manipulator function to stream
# template<typename T1, typename T2>  (duck typing has entered the chat)
inline gzofstream&
operator<<(gzofstream& s, const gzomanip2<T1,T2>& m)

# Insert this onto stream to simplify setting of compression level
inline gzomanip2<int,int>
setcompression(int l, int s = Z_DEFAULT_STRATEGY)

# #endif // ZFSTREAM_H

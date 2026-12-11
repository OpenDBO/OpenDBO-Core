# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/contrib/iostream/test.py

Python module, lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/contrib/iostream/test.cpp` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from zfstream import *  # noqa: F403 (it is fine)

def main() -> "int":

    # Construct a stream object with this filebuffer.  Anything sent
    # to this stream will go to standard out.
    gzofstream os( 1, ios.out )

    # This text is getting compressed and sent to stdout.
    # To prove this, run 'test | zcat'.
    os << "Hello, Mommy" << endl

    os << setcompressionlevel( Z_NO_COMPRESSION )
    os << "hello, hello, hi, ho!" << endl

    setcompressionlevel( os, Z_DEFAULT_COMPRESSION )
    << "I'm compressing again" << endl

    os.close()

    return 0

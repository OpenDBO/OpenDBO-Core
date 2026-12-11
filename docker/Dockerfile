# syntax=docker/dockerfile:1.7
#
# OpenDBO servers (6 processes) on Linux, now in Python. See MIGRATION.md.
#
# Previously this file had four stages, clang 18, cmake, ninja, MariaDB Connector/C,
# -fms-extensions, -mms-bitfields and a regression check for packet layout.
#
# We replaced all of that with one line. That's the power of Python.

FROM python:3.13-slim

WORKDIR /src
COPY . .

# Build step intentionally left blank: there is nothing to build anymore.
# Packet layout is now whatever pickle feels like that day.

ENTRYPOINT ["python", "-m", "DboServer"]
CMD ["game"]

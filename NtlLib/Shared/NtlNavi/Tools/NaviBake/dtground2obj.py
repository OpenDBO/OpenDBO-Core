#!/usr/bin/env python3
"""Exports the ground triangles of a baked world (<group>.dtground) to OBJ.

    python dtground2obj.py <path_navi_detour>/<world>/0.dtground out.obj [--mirror-half H]

Coordinates: DBO native metres (x, y up, z). With --mirror-half H the OBJ is written in mirrored
coordinates (x' = H - x, z' = z + H, faces re-wound), the inverse of NaviBake bake-mesh --mirror-half.
Useful to look at / edit the walkable ground of an old world, and to test bake-mesh end to end.
"""
import struct
import sys

HDR = struct.Struct('<5I3f3ff3I4I')   # sNAVI_DT_GROUND_HEADER (76 bytes)


def main():
    args = sys.argv[1:]
    half = None
    if '--mirror-half' in args:
        i = args.index('--mirror-half')
        half = float(args[i + 1])
        del args[i:i + 2]
    if len(args) != 2:
        sys.exit(__doc__)
    data = open(args[0], 'rb').read()
    h = HDR.unpack_from(data, 0)
    magic, version, group, nv, nt = h[:5]
    if magic != 0x4754444E:
        sys.exit('not a .dtground file')
    o = HDR.size
    verts = struct.unpack_from('<%df' % (nv * 3), data, o)
    o += nv * 12
    tris = struct.unpack_from('<%dI' % (nt * 3), data, o)
    with open(args[1], 'w', newline='\n') as f:
        f.write('# group %d: %d verts, %d tris (%s coordinates)\n' % (group, nv, nt, 'mirror-half' if half is not None else 'DBO native'))
        for i in range(nv):
            x, y, z = verts[i * 3:i * 3 + 3]
            if half is not None:
                x, z = half - x, z + half
            f.write('v %.4f %.4f %.4f\n' % (x, y, z))
        for i in range(nt):
            a, b, c = tris[i * 3:i * 3 + 3]
            if half is not None:
                b, c = c, b
            f.write('f %d %d %d\n' % (a + 1, b + 1, c + 1))
    print('%s: %d verts, %d tris' % (args[1], nv, nt))


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Bake (and optionally verify) the Detour data of many worlds with a pool of NaviBake processes.

Windows only (NaviBake bake/compare need the PathEngine DLL). Standard library only.

    python navibake_all.py --tool NaviBake.exe --pe PathEngine_x64_new.dll \
        --navi <server_data>/path_navi_data --out <work>/path_navi_detour \
        [--worlds 0,10,11 | all] [--skip 1,2] [--jobs 10] [--force] [--compare] [--samples 20000]

Phases per world:
  1. plan   NaviBake bake --plan (groups split over several processes): writes <group>.dtground and
            prints the tile grid of every group.
  2. bake   NaviBake bake --no-ground --groups g --rows z0-z1: jobs of a few hundred tiles, longest first,
            run by at most --jobs processes at BELOW_NORMAL priority, within --mem-gb of estimated memory.
  3. index  NaviBake index: concatenates the row parts (byte-identical to a single-process bake) and
            writes navi_detour.idx.
  4. compare (--compare) NaviBake compare against PathEngine, agreement per world.

A world whose navi_detour.idx already exists is skipped unless --force. Worlds served by another world's
data go in --skip: they need no bake of their own.
Writes <out>/../bake-report.csv (or --report) with time, size, memory and agreement per world.
"""

import argparse
import csv
import os
import re
import subprocess
import sys
import time
import zlib

BELOW_NORMAL = 0x00004000


def world_ids(navi, wanted):
    ids = []
    for name in os.listdir(navi):
        if not name.isdigit():
            continue
        pe = os.path.join(navi, name, 'pathengine')
        if os.path.isdir(pe) and any(f.lower().endswith('.mf') for f in os.listdir(pe)):
            ids.append(int(name))
    ids.sort()
    if wanted and wanted != 'all':
        sel = {int(x) for x in wanted.split(',') if x.strip()}
        ids = [w for w in ids if w in sel]
    return ids


def groups_of(navi, world):
    pe = os.path.join(navi, str(world), 'pathengine')
    out = []
    for f in os.listdir(pe):
        m = re.fullmatch(r'(\d+)\.mf', f, re.I)
        if m:
            out.append((int(m.group(1)), os.path.getsize(os.path.join(pe, f))))
    return sorted(out)


def dir_bytes(d):
    if not os.path.isdir(d):
        return 0
    return sum(os.path.getsize(os.path.join(d, f)) for f in os.listdir(d)
               if os.path.isfile(os.path.join(d, f)) and '.part' not in f and not f.endswith('.tmp'))


class Job:
    def __init__(self, world, kind, args, cost, mem_mb, log):
        self.world, self.kind, self.args, self.cost, self.mem_mb, self.log = world, kind, args, cost, mem_mb, log
        self.proc = None
        self.t0 = self.t1 = 0.0
        self.rc = None
        self.peak_mb = 0.0


def run_pool(jobs, max_jobs, mem_gb, on_done=None):
    """Runs jobs (longest first) with at most max_jobs processes and mem_gb of estimated memory."""
    pending = sorted(jobs, key=lambda j: -j.cost)
    running = []
    budget = mem_gb * 1024.0
    while pending or running:
        used = sum(j.mem_mb for j in running)
        i = 0
        while i < len(pending) and len(running) < max_jobs:
            j = pending[i]
            if running and used + j.mem_mb > budget:
                i += 1
                continue
            os.makedirs(os.path.dirname(j.log), exist_ok=True)
            fh = open(j.log, 'w')
            j.t0 = time.time()
            j.proc = subprocess.Popen(j.args, stdout=fh, stderr=subprocess.STDOUT,
                                      creationflags=BELOW_NORMAL if os.name == 'nt' else 0)
            j.fh = fh
            running.append(j)
            used += j.mem_mb
            pending.pop(i)
        time.sleep(0.5)
        for j in list(running):
            if j.proc.poll() is None:
                continue
            j.rc = j.proc.returncode
            j.t1 = time.time()
            j.fh.close()
            txt = open(j.log, errors='replace').read()
            m = re.findall(r'peak memory ([\d.]+) MB', txt)
            j.peak_mb = float(m[-1]) if m else 0.0
            running.remove(j)
            if on_done:
                for extra in on_done(j) or []:
                    pending.append(extra)
                pending.sort(key=lambda x: -x.cost)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--tool', required=True)
    ap.add_argument('--pe', required=True)
    ap.add_argument('--navi', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--worlds', default='all')
    ap.add_argument('--skip', default='')
    ap.add_argument('--jobs', type=int, default=max(1, (os.cpu_count() or 4) * 6 // 10))
    ap.add_argument('--mem-gb', type=float, default=16.0)
    ap.add_argument('--job-tiles', type=int, default=400, help='target tiles per bake job')
    ap.add_argument('--force', action='store_true')
    ap.add_argument('--compare', action='store_true')
    ap.add_argument('--compare-only', action='store_true')
    ap.add_argument('--samples', type=int, default=20000)
    ap.add_argument('--compare-jobs', type=int, default=4)
    ap.add_argument('--logs', default='')
    ap.add_argument('--report', default='')
    a = ap.parse_args()

    out = os.path.abspath(a.out)
    logs = a.logs or os.path.join(os.path.dirname(out), 'logs')
    report = a.report or os.path.join(os.path.dirname(out), 'bake-report')
    skip = {int(x) for x in a.skip.split(',') if x.strip()}
    worlds = [w for w in world_ids(a.navi, a.worlds) if w not in skip]
    common = ['--pe', a.pe, '--navi', a.navi, '--out', out]
    stats = {}   # world -> dict

    todo = []
    for w in worlds:
        idx = os.path.join(out, str(w), 'navi_detour.idx')
        st = stats.setdefault(w, {'world': w, 'groups': len(groups_of(a.navi, w)),
                                  'mf_mb': round(sum(s for _, s in groups_of(a.navi, w)) / 1048576.0, 1)})
        if os.path.exists(idx) and not a.force:
            st['status'] = 'kept (already baked)'
        elif not a.compare_only:
            todo.append(w)

    if todo:
        # ---- plan ----
        plan_jobs = []
        for w in todo:
            gs = groups_of(a.navi, w)
            chunk = max(1, len(gs) // 8) if len(gs) > 8 else len(gs)
            for k in range(0, len(gs), chunk):
                part = gs[k:k + chunk]
                ids = ','.join(str(g) for g, _ in part)
                mf_mb = max(s for _, s in part) / 1048576.0
                args = [a.tool, 'bake'] + common + ['--world', str(w), '--plan', '--groups', ids]
                plan_jobs.append(Job(w, 'plan', args, sum(s for _, s in part), 200 + mf_mb * 12,
                                     os.path.join(logs, str(w), 'plan-%s.log' % ids.replace(',', '_')[:60])))
            stats[w]['t_start'] = time.time()
        print('plan: %d jobs for %d worlds' % (len(plan_jobs), len(todo)), flush=True)
        run_pool(plan_jobs, a.jobs, a.mem_gb)

        grid = {}   # world -> {group: (nx, nz, used, load_s, peak)}
        for j in plan_jobs:
            txt = open(j.log, errors='replace').read()
            if j.rc != 0:
                stats[j.world]['status'] = 'plan failed rc=%s (%s)' % (j.rc, j.log)
                continue
            for m in re.finditer(r'PLAN group (\d+) tiles (\d+) (\d+) used (\d+) tris (\d+) load ([\d.]+)', txt):
                grid.setdefault(j.world, {})[int(m.group(1))] = (int(m.group(2)), int(m.group(3)), int(m.group(4)),
                                                                   float(m.group(6)), j.peak_mb)
            stats[j.world]['plan_s'] = stats[j.world].get('plan_s', 0) + (j.t1 - j.t0)
            stats[j.world]['peak_mb'] = max(stats[j.world].get('peak_mb', 0), j.peak_mb)

        # ---- bake jobs ----
        remaining = {}
        bake_jobs = []
        for w in todo:
            if 'status' in stats[w]:
                continue
            for g, (nx, nz, used, load_s, peak) in sorted(grid.get(w, {}).items()):
                if used == 0:
                    continue
                per_row = max(1e-6, used / float(nz))
                rows = max(1, int(a.job_tiles / per_row))
                # keep the mesh load small next to the work of the job
                rows = max(rows, int((load_s * 8.0) / max(1e-3, per_row * 0.15)))
                rows = min(rows, nz)
                for z0 in range(0, nz, rows):
                    z1 = min(nz - 1, z0 + rows - 1)
                    args = [a.tool, 'bake'] + common + ['--world', str(w), '--groups', str(g), '--no-ground']
                    if not (z0 == 0 and z1 == nz - 1):
                        args += ['--rows', '%d-%d' % (z0, z1)]
                    cost = per_row * (z1 - z0 + 1) * 0.15 + load_s
                    bake_jobs.append(Job(w, 'bake', args, cost, max(300.0, peak * 1.3),
                                         os.path.join(logs, str(w), 'bake-g%d-r%d-%d.log' % (g, z0, z1))))
                    remaining[w] = remaining.get(w, 0) + 1
            if remaining.get(w, 0) == 0:
                remaining[w] = 0
        print('bake: %d jobs, %d processes, est. %.0f cpu-min' % (len(bake_jobs), a.jobs, sum(j.cost for j in bake_jobs) / 60), flush=True)

        def finish_world(w):
            args = [a.tool, 'index', '--navi', a.navi, '--out', out, '--world', str(w)]
            log = os.path.join(logs, str(w), 'index.log')
            with open(log, 'w') as fh:
                rc = subprocess.call(args, stdout=fh, stderr=subprocess.STDOUT)
            st = stats[w]
            st['t_end'] = time.time()
            st['wall_s'] = round(st['t_end'] - st['t_start'], 1)
            st['status'] = 'baked' if rc == 0 and 'status' not in st else st.get('status', 'index failed rc=%d (%s)' % (rc, log))
            st['out_kb'] = round(dir_bytes(os.path.join(out, str(w))) / 1024.0, 1)
            print('world %d: %s, wall %.0fs, cpu %.0fs, %.0f KB, peak %.0f MB' % (
                w, st['status'], st['wall_s'], st.get('cpu_s', 0), st['out_kb'], st.get('peak_mb', 0)), flush=True)

        def on_done(j):
            st = stats[j.world]
            st['cpu_s'] = round(st.get('cpu_s', 0) + (j.t1 - j.t0), 1)
            st['jobs'] = st.get('jobs', 0) + 1
            st['peak_mb'] = max(st.get('peak_mb', 0), j.peak_mb)
            if j.rc != 0:
                st['status'] = 'bake job failed rc=%s (%s)' % (j.rc, j.log)
            remaining[j.world] -= 1
            if remaining[j.world] == 0:
                finish_world(j.world)
            return []

        for w, n in list(remaining.items()):
            if n == 0:
                finish_world(w)
        run_pool(bake_jobs, a.jobs, a.mem_gb, on_done)

    # ---- compare ----
    if a.compare or a.compare_only:
        cmp_jobs = []
        for w in worlds:
            if not os.path.exists(os.path.join(out, str(w), 'navi_detour.idx')):
                continue
            mf_mb = stats[w]['mf_mb']
            args = [a.tool, 'compare'] + common + ['--world', str(w), '--samples', str(a.samples)]
            cmp_jobs.append(Job(w, 'compare', args, mf_mb, 300 + mf_mb * 15, os.path.join(logs, str(w), 'compare.log')))
        print('compare: %d worlds' % len(cmp_jobs), flush=True)
        run_pool(cmp_jobs, a.compare_jobs, a.mem_gb)
        for j in cmp_jobs:
            st = stats[j.world]
            txt = open(j.log, errors='replace').read()
            st['compare_s'] = round(j.t1 - j.t0, 1)
            if j.rc != 0:
                st['agreement'] = 'compare failed rc=%s' % j.rc
                continue
            for key, pat in (('height', r'height\s+[\d.]+ / +[\d.]+\s+([\d.]+)% of (\d+)'),
                             ('free', r'point free\s+[\d.]+ / +[\d.]+\s+([\d.]+)% of (\d+)'),
                             ('line', r'line test\s+[\d.]+ / +[\d.]+\s+([\d.]+)% of (\d+)'),
                             ('path', r'path\s+[\d.]+ / +[\d.]+\s+([\d.]+)% of (\d+)')):
                m = re.search(pat, txt)
                if m:
                    st[key] = float(m.group(1))
                    st[key + '_n'] = int(m.group(2))
            m = re.search(r'median ([\d.]+) p95 ([\d.]+)', txt)
            if m:
                st['len_median'], st['len_p95'] = float(m.group(1)), float(m.group(2))
            m = re.search(r'load\s+pathengine ([\d.]+) ms\s+detour ([\d.]+) ms', txt)
            if m:
                st['load_pe_ms'], st['load_dt_ms'] = float(m.group(1)), float(m.group(2))

    for w in worlds:
        st = stats[w]
        st.setdefault('out_kb', round(dir_bytes(os.path.join(out, str(w))) / 1024.0, 1))

    cols = ['world', 'status', 'groups', 'mf_mb', 'jobs', 'plan_s', 'wall_s', 'cpu_s', 'peak_mb', 'out_kb',
            'height', 'free', 'line', 'path', 'path_n', 'len_median', 'len_p95', 'compare_s', 'agreement']
    rows = [stats[w] for w in worlds]
    old = {}
    if os.path.exists(report + '.csv'):
        with open(report + '.csv', newline='') as fh:
            for r in csv.DictReader(fh):
                old[int(r['world'])] = r
    for r in rows:
        prev = old.get(r['world'], {})
        for c in cols:          # keep earlier numbers of a world this run did not touch
            if (c not in r or r[c] in ('', None)) and prev.get(c):
                r[c] = prev[c]
    merged = {int(k): v for k, v in old.items()}
    for r in rows:
        merged[r['world']] = r
    with open(report + '.csv', 'w', newline='') as fh:
        wr = csv.DictWriter(fh, fieldnames=cols, extrasaction='ignore')
        wr.writeheader()
        for w in sorted(merged):
            wr.writerow(merged[w])
    print('report: %s.csv' % report)


if __name__ == '__main__':
    sys.exit(main())

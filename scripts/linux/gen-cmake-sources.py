#!/usr/bin/env python3
"""Generate CMake source/flag lists from the server .vcxproj files (Linux port, phase L1).

The Visual Studio projects stay the source of truth. This script reads them
(Release|x64 only) and writes cmake/generated/*.cmake, so the CMake build picks
up files that people add in Visual Studio. Run it again after editing a .vcxproj.

What is extracted per project:
  * ClCompile items (minus per-file ExcludedFromBuild for Release|x64)
  * per-file PrecompiledHeader mode (Use/Create/NotUsing) and the PCH header name
  * AdditionalIncludeDirectories, PreprocessorDefinitions, LanguageStandard,
    CharacterSet (-> _MBCS / UNICODE), ConfigurationType
  * ProjectReference closure (dependency graph)

Linux is case-sensitive and the vcxproj files use backslashes and whatever case
the author typed. Every path is resolved case-insensitively against the real
filesystem; each mismatch is reported (cmake/generated/case-mismatches.txt)
and the generated lists use the real on-disk spelling. Files are never renamed.

It also scans #include directives of every project file and reports includes
that only resolve case-insensitively (cmake/generated/include-case-report.txt).

Usage:  python3 scripts/linux/gen-cmake-sources.py [--root <worktree>]
Only uses the Python standard library.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

NS = "{http://schemas.microsoft.com/developer/msbuild/2003}"
CONFIG = "Release|x64"
SERVERS = [
    "DboServer/Server/AuthServer/AuthServer.vcxproj",
    "DboServer/Server/CharServer/CharServer.vcxproj",
    "DboServer/Server/ChatServer/ChatServer.vcxproj",
    "DboServer/Server/MasterServer/MasterServer.vcxproj",
    "DboServer/Server/QueryServer/QueryServer.vcxproj",
    "DboServer/Server/GameServer/GameServer.vcxproj",
]
# Include dirs that point at third-party trees which are not in every checkout.
# They are rewritten to a CMake variable instead of a path.
EXTERNAL_DIRS = {"boost_1_64_0": "${DBO_BOOST_ROOT}"}

LANG_STD = {"": "14", "default": "14", "stdcpp14": "14", "stdcpp17": "17",
            "stdcpp20": "20", "stdcpplatest": "20"}


# ---------------------------------------------------------------- case resolver
class CaseResolver:
    """Resolve Windows-style paths case-insensitively against the filesystem."""

    def __init__(self, root: Path):
        self.root = root
        self._listing: dict[Path, dict[str, str]] = {}

    def _children(self, d: Path) -> dict[str, str]:
        if d not in self._listing:
            try:
                names = os.listdir(d)
            except OSError:
                names = []
            m: dict[str, str] = {}
            for n in names:
                m.setdefault(n.lower(), n)
            self._listing[d] = m
        return self._listing[d]

    def resolve(self, base: Path, rel: str):
        """Return (real_path or None, exact_case: bool)."""
        rel = rel.replace("\\", "/").strip()
        cur = base if not os.path.isabs(rel) else Path("/")
        exact = True
        for part in rel.split("/"):
            if part in ("", "."):
                continue
            if part == "..":
                cur = cur.parent
                continue
            kids = self._children(cur)
            if part in kids.values():
                cur = cur / part
                continue
            real = kids.get(part.lower())
            if real is None:
                return None, False
            exact = False
            cur = cur / real
        return cur, exact


# ---------------------------------------------------------------- vcxproj model
def cond_ok(elem) -> bool:
    c = elem.get("Condition")
    if not c:
        return True
    m = re.search(r"==\s*'([^']*)'", c)
    if "$(Configuration)" in c and m:
        return m.group(1) == CONFIG
    return True  # exists(...) and similar: assume true


def text_of(elem) -> str:
    return (elem.text or "").strip()


class Project:
    def __init__(self, path: Path, root: Path, resolver: CaseResolver, report: list):
        self.path = path
        self.dir = path.parent
        self.root = root
        self.res = resolver
        self.report = report
        self.name = path.stem
        tree = ET.parse(path)
        self.xml = tree.getroot()
        self.config_type = "StaticLibrary"
        self.charset = "MultiByte"
        self.cl: dict[str, str] = {}
        self.sources: list[dict] = []
        self.headers: list[Path] = []
        self.refs: list[Path] = []
        self.has_config = False
        self._parse()

    def rel(self, p: Path) -> str:
        return os.path.relpath(p, self.root).replace("\\", "/")

    def _resolve_item(self, inc: str, kind: str):
        real, exact = self.res.resolve(self.dir, inc)
        if real is None:
            self.report.append(f"MISSING  {self.name}: {kind} '{inc}' (not on disk)")
            return None
        if not exact:
            want = os.path.normpath(os.path.join(self.dir, inc.replace("\\", "/")))
            self.report.append(f"CASE     {self.name}: {kind} '{inc}' -> '{self.rel(real)}'"
                               f" (vcxproj says '{self.rel(Path(want))}')")
        return real

    def _parse(self):
        x = self.xml
        for pc in x.iter(NS + "ProjectConfiguration"):
            if pc.get("Include") == CONFIG:
                self.has_config = True
        for pg in x.iter(NS + "PropertyGroup"):
            if not cond_ok(pg):
                continue
            for e in pg:
                tag = e.tag.replace(NS, "")
                if tag == "ConfigurationType" and cond_ok(e):
                    self.config_type = text_of(e)
                elif tag == "CharacterSet" and cond_ok(e):
                    self.charset = text_of(e)
        for idg in x.iter(NS + "ItemDefinitionGroup"):
            if not cond_ok(idg):
                continue
            cl = idg.find(NS + "ClCompile")
            if cl is None:
                continue
            for e in cl:
                if cond_ok(e):
                    self.cl[e.tag.replace(NS, "")] = text_of(e)
        for ig in x.iter(NS + "ItemGroup"):
            if not cond_ok(ig):
                continue
            for e in ig:
                tag = e.tag.replace(NS, "")
                inc = e.get("Include")
                if inc is None or not cond_ok(e):
                    continue
                if tag == "ClCompile":
                    meta = {}
                    for m in e:
                        if cond_ok(m):
                            meta[m.tag.replace(NS, "")] = text_of(m)
                    if meta.get("ExcludedFromBuild", "").lower() == "true":
                        self.report.append(f"EXCLUDED {self.name}: '{inc}' (ExcludedFromBuild in {CONFIG})")
                        continue
                    real = self._resolve_item(inc, "ClCompile")
                    if real is None:
                        continue
                    pch = meta.get("PrecompiledHeader", self.cl.get("PrecompiledHeader", ""))
                    self.sources.append({"path": real, "pch": pch or "NotUsing",
                                         "pch_file": meta.get("PrecompiledHeaderFile")})
                elif tag == "ClInclude":
                    real = self._resolve_item(inc, "ClInclude")
                    if real is not None:
                        self.headers.append(real)
                elif tag == "ProjectReference":
                    real = self._resolve_item(inc, "ProjectReference")
                    if real is not None:
                        self.refs.append(real.resolve())

    # ---- derived settings
    @property
    def pch_header(self) -> str:
        return self.cl.get("PrecompiledHeaderFile") or "stdafx.h"

    @property
    def cxx_std(self) -> str:
        return LANG_STD.get(self.cl.get("LanguageStandard", "").lower(), "14")

    def include_dirs(self) -> list[str]:
        out: list[str] = []
        raw = self.cl.get("AdditionalIncludeDirectories", "")
        for d in raw.split(";"):
            d = d.strip()
            if not d or d.startswith("%("):
                continue
            d = d.replace("$(ProjectDir)", "./")
            if "$(" in d:
                self.report.append(f"MACRO    {self.name}: include dir '{d}' skipped (unknown macro)")
                continue
            leaf = d.replace("\\", "/").rstrip("/").split("/")[-1].lower()
            ext = next((v for k, v in EXTERNAL_DIRS.items() if k.lower() == leaf), None)
            if ext:
                out.append(ext)
                continue
            real, exact = self.res.resolve(self.dir, d)
            if real is None:
                self.report.append(f"MISSING  {self.name}: include dir '{d}' (not on disk, dropped)")
                continue
            if not exact:
                self.report.append(f"CASE     {self.name}: include dir '{d}' -> '{self.rel(real)}'")
            out.append("${DBO_SOURCE_ROOT}/" + self.rel(real) if self.rel(real) != "." else "${DBO_SOURCE_ROOT}")
        return out

    def defines(self) -> list[str]:
        out = []
        for d in self.cl.get("PreprocessorDefinitions", "").split(";"):
            d = d.strip()
            if d and not d.startswith("%("):
                out.append(d)
        # Implicit MSVC defines that come from project properties.
        if self.charset.lower() == "unicode":
            out += ["UNICODE", "_UNICODE"]
        elif self.charset.lower() == "multibyte":
            out += ["_MBCS"]
        return out


# ---------------------------------------------------------------- include scan
INC_RE = re.compile(r'^\s*#\s*include\s*([<"])([^>"]+)[>"]', re.M)


def scan_includes(proj: Project, inc_dirs_abs: list[Path], res: CaseResolver, out: list,
                  seen: set):
    files = [s["path"] for s in proj.sources] + proj.headers
    for f in files:
        if f in seen:
            continue
        seen.add(f)
        try:
            txt = f.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for m in INC_RE.finditer(txt):
            name = m.group(2).strip()
            bases = ([f.parent] if m.group(1) == '"' else []) + inc_dirs_abs
            exact_hit = False
            ci_hit = None
            # Directory listings are cached by the resolver: avoids one stat per
            # (include, base dir) pair, which is very slow on /mnt/<drive>.
            for b in bases:
                real, exact = res.resolve(b, name)
                if real is None:
                    continue
                if exact and "\\" not in name:
                    exact_hit = True
                    break
                if ci_hit is None:
                    ci_hit = real
            if not exact_hit and ci_hit is not None:
                line = txt.count("\n", 0, m.start()) + 1
                close = '"' if m.group(1) == '"' else '>'
                out.append(f"{proj.rel(f)}:{line}: #include {m.group(1)}{name}{close} -> "
                           f"real file is '{proj.rel(ci_hit)}'")
            elif not exact_hit and "\\" in name:
                line = txt.count("\n", 0, m.start()) + 1
                out.append(f"{proj.rel(f)}:{line}: #include with backslash '{name}' (unresolved)")


# ---------------------------------------------------------------- main
def cmake_list(items) -> str:
    return "\n".join(f'  "{i}"' for i in items)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(Path(__file__).resolve().parents[2]))
    args = ap.parse_args()
    root = Path(args.root).resolve()
    res = CaseResolver(root)
    report: list[str] = []
    projects: dict[Path, Project] = {}

    def load(p: Path):
        p = p.resolve()
        if p in projects:
            return projects[p]
        pr = Project(p, root, res, report)
        projects[p] = pr
        for r in pr.refs:
            load(r)
        return pr

    servers = [load(root / s) for s in SERVERS]

    # Topological order (deps first).
    order: list[Project] = []
    state: dict[Path, int] = {}

    def visit(pr: Project):
        if state.get(pr.path) == 2:
            return
        state[pr.path] = 1
        for r in pr.refs:
            if state.get(r) != 1:
                visit(projects[r])
        state[pr.path] = 2
        order.append(pr)

    for s in servers:
        visit(s)

    names: dict[Path, str] = {}
    for pr in order:
        n = pr.name
        if n in names.values():
            n = pr.dir.name + "_" + n
        names[pr.path] = n

    gen = root / "cmake" / "generated"
    gen.mkdir(parents=True, exist_ok=True)
    include_report: list[str] = []
    seen_files: set = set()
    manifest = []
    for pr in order:
        t = names[pr.path]
        kind = {"Application": "EXECUTABLE", "StaticLibrary": "STATIC",
                "DynamicLibrary": "SHARED"}.get(pr.config_type, "STATIC")
        if not pr.sources:
            kind = "INTERFACE"
        incs = pr.include_dirs()
        # MSVC never needs the PCH header to be on the include path (it is
        # substituted by name); clang does, so add the PCH header directory.
        pch_dirs = []
        pch_path = ""
        if any(s["pch"] in ("Use", "Create") for s in pr.sources):
            for cand in [pr.dir] + [Path(i.replace("${DBO_SOURCE_ROOT}", str(root)))
                                   for i in incs if i.startswith("${DBO_SOURCE_ROOT}")]:
                real, _ = res.resolve(cand, pr.pch_header)
                if real is not None:
                    pch_dirs.append("${DBO_SOURCE_ROOT}/" + pr.rel(real.parent))
                    pch_path = "${DBO_SOURCE_ROOT}/" + pr.rel(real)
                    break
        proj_dir = "${DBO_SOURCE_ROOT}/" + pr.rel(pr.dir)
        srcs = ["${DBO_SOURCE_ROOT}/" + pr.rel(s["path"]) for s in pr.sources]
        pch_use = ["${DBO_SOURCE_ROOT}/" + pr.rel(s["path"]) for s in pr.sources if s["pch"] == "Use"]
        deps = [names[r] for r in pr.refs]
        incs_abs = [Path(i.replace("${DBO_SOURCE_ROOT}", str(root))) for i in incs
                    if i.startswith("${DBO_SOURCE_ROOT}")]
        scan_includes(pr, incs_abs + [pr.dir], res, include_report, seen_files)

        body = f"""# GENERATED by scripts/linux/gen-cmake-sources.py from {pr.rel(pr.path)} ({CONFIG}).
# Do not edit: change the .vcxproj and re-run the generator.
set(DBO_{t}_VCXPROJ "{pr.rel(pr.path)}")
set(DBO_{t}_KIND {kind})
set(DBO_{t}_DIR "{proj_dir}")
set(DBO_{t}_CXX_STANDARD {pr.cxx_std})
set(DBO_{t}_PCH_HEADER "{pr.pch_header}")
set(DBO_{t}_PCH_HEADER_PATH "{pch_path}")
set(DBO_{t}_DEPENDS {' '.join(deps)})
set(DBO_{t}_DEFINES
{cmake_list(pr.defines())}
)
set(DBO_{t}_INCLUDE_DIRS
{cmake_list(incs + pch_dirs)}
)
set(DBO_{t}_SOURCES
{cmake_list(srcs)}
)
# Sources compiled with /Yu (PrecompiledHeader=Use) in MSVC.
set(DBO_{t}_PCH_USE_SOURCES
{cmake_list(pch_use)}
)
"""
        (gen / f"{t}.cmake").write_text(body, encoding="utf-8", newline="\n")
        manifest.append({"target": t, "vcxproj": pr.rel(pr.path), "kind": kind,
                         "sources": len(srcs), "pch_use": len(pch_use),
                         "pch_header": pr.pch_header, "cxx_std": pr.cxx_std,
                         "depends": deps, "server": pr in servers})

    lines = ["# GENERATED by scripts/linux/gen-cmake-sources.py. Targets in dependency order.",
             "set(DBO_ALL_TARGETS " + " ".join(m["target"] for m in manifest) + ")",
             "set(DBO_SERVER_TARGETS " + " ".join(m["target"] for m in manifest if m["server"]) + ")"]
    for m in manifest:
        lines.append(f'include("${{CMAKE_CURRENT_LIST_DIR}}/{m["target"]}.cmake")')
    (gen / "targets.cmake").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    (gen / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8", newline="\n")
    (gen / "case-mismatches.txt").write_text(
        "# vcxproj items whose path only matches the filesystem case-insensitively,\n"
        "# missing items and skipped include dirs. Generated lists use the real spelling.\n"
        + "\n".join(sorted(set(report))) + "\n", encoding="utf-8", newline="\n")
    (gen / "include-case-report.txt").write_text(
        "# #include directives that only resolve case-insensitively (break on Linux)\n"
        "# or use backslashes. Static scan of the project files listed in the vcxproj.\n"
        + "\n".join(sorted(set(include_report))) + "\n", encoding="utf-8", newline="\n")

    total = sum(m["sources"] for m in manifest)
    print(f"targets: {len(manifest)}  sources: {total}")
    print(f"vcxproj case/missing notes: {len(set(report))}  include case issues: {len(set(include_report))}")
    for m in manifest:
        print(f"  {m['target']:<14} {m['kind']:<10} c++{m['cxx_std']} src={m['sources']:<4} "
              f"pch={m['pch_header']} deps={','.join(m['depends'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

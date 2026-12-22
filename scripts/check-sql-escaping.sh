#!/usr/bin/env bash
# Fails when a SQL statement in the server code puts a string parameter into the query text without escaping it.
#
#   scripts/check-sql-escaping.sh [paths...]     (default: DboServer/Server NtlLib/Server)
#
# The servers build SQL with printf-style formats (Execute / Query / ...). A string that came from a client
# (names, chat, mail text, reasons) must go through EscapeString / EscapeWideString before it reaches '%s';
# %ls (a raw wide string) must never be used in SQL at all. The check works per C++ statement (up to the
# next ';'), so calls spread over several lines are covered:
#   - a statement with SQL in a string literal and a %ls anywhere in its literals fails;
#   - a statement with SQL and a quoted '%s' fails unless it also calls Escape... or passes GetRemoteIP()
#     (a dotted IPv4 the server formats itself).
# Comments are ignored. Exit code 1 lists every offending statement as file:line.
set -euo pipefail

cd "$(dirname "$0")/.."
[ "$#" -gt 0 ] || set -- DboServer/Server NtlLib/Server

find "$@" -type f \( -name '*.cpp' -o -name '*.h' \) -print0 | xargs -0 perl -e '
  my $bad = 0;
  for my $file (@ARGV) {
    open(my $fh, "<", $file) or next;
    local $/; my $src = <$fh>; close $fh;
    # blank out comments, keep newlines so line numbers stay right
    $src =~ s{//[^\n]*}{}g;
    $src =~ s{/\*.*?\*/}{ my $c = $&; $c =~ s/[^\n]//g; $c }gse;
    my $pos = 0;
    for my $stmt (split /;/, $src) {
      my $start = $pos; $pos += length($stmt) + 1;
      my $lits = join " ", ($stmt =~ /"((?:[^"\\\n]|\\.)*)"/g);
      next unless $lits =~ /\b(SELECT|INSERT|UPDATE|DELETE|REPLACE|CALL)\b/;
      my $why;
      if ($lits =~ /%ls/) { $why = "%ls in SQL (escape with EscapeWideString and use %s)"; }
      elsif ($lits =~ /\x27%s\x27/ && $stmt !~ /Escape\w*\s*\(/ && $stmt !~ /GetRemoteIP\s*\(/) {
        $why = "\x27%s\x27 without EscapeString / EscapeWideString";
      }
      next unless $why;
      my $at = $stmt =~ /"[^"\n]*\b(?:SELECT|INSERT|UPDATE|DELETE|REPLACE|CALL)\b/ ? $-[0] : 0;
      my $line = 1 + (substr($src, 0, $start + $at) =~ tr/\n//);
      print "$file:$line: $why\n";
      $bad = 1;
    }
  }
  exit $bad;
' && echo "check-sql-escaping: ok"

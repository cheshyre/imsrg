#!/usr/bin/env python3
"""Strip an HTML page to plain text (used to snapshot NERSC docs and status pages)."""
import sys, html, re
t = open(sys.argv[1], errors="replace").read()
t = re.sub(r'(?s)<(script|style|nav|header|footer)[^>]*>.*?</\1>', '', t)
t = re.sub(r'<(br|p|li|tr|h\d|div)[^>]*>', '\n', t)
t = re.sub(r'<t[dh][^>]*>', ' | ', t)
t = re.sub(r'<[^>]+>', '', t)
t = html.unescape(t)
t = re.sub(r'\n\s*\n+', '\n', t)
print(t)

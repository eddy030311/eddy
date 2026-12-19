"""喵梦的线 check, kept under its old name. The X-002 trial room it used to walk is gone (X-009 replaced it with five
chapters), so this now runs tools/test/w5full.py with the same arguments: all five chapters, effect on / off shots
and frame cost. Use --chapters 1 (or 12, 345 ...) to run only some chapters.
Run: python -I tools/test/w5proto.py [index.html] [outdir] [--chapters 12345] [--no-time] [--no-fx] [--base old.html]"""
import runpy, sys
from pathlib import Path

sys.argv[0] = str(Path(__file__).resolve().parent / 'w5full.py')
runpy.run_path(sys.argv[0], run_name='__main__')

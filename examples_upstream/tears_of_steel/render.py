"""Compatibility entry point; modified from upstream. See NOTICE and docs/MAINTENANCE.md.
No media is read and no subprocess is started when this module is imported.
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts'))
from demo_render import main

if __name__ == '__main__':
    sys.exit(main())

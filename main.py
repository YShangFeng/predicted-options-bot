#!/usr/bin/env python3
import os, shutil, sys
out = sys.argv[1] if len(sys.argv) > 1 else "/output"
os.makedirs(out, exist_ok=True)
shutil.copy("PREDICTED.json", os.path.join(out, "PREDICTED.json"))

#!/usr/bin/env python3
import os
import subprocess

uefi = os.environ["UNIXNU_UEFI"]
dts = os.path.join(uefi, "Resources", "DTBs", "dagu.dts")
os.makedirs("build/dagu", exist_ok=True)
out_dtb = os.path.join("build", "dagu", "dagu.dtb")
subprocess.check_call(["dtc", "-q", "-I", "dts", "-O", "dtb", "-o", out_dtb, dts])
print(f"Built {out_dtb} from {dts}")

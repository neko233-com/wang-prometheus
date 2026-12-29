#!/usr/bin/env python3
"""Verify checked external consumers cannot access concrete registry fields."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

compiler=os.environ.get("WANG_GATE_COMPILER","wang")
repo=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory(prefix="prom-opaque-") as tmp:
    root=Path(tmp); shutil.copyfile(repo/"src/lib.wang",root/"Prom.wang")
    main=root/"Main.wang"
    for label,body in (
        ("items",'const r=prom.NewRegistry(); r.Items.Clear();'),
        ("limits",'const r=prom.NewRegistry(); r.MaxSeries=99;'),
        ("hidden-type",'var r:prom.registryState;'),
        ("hidden-cast",'const r=prom.NewRegistry() as prom.registryState;'),
    ):
        main.write_text('import "Prom.wang" as prom;\nfn main() { '+body+' }\n')
        result=subprocess.run([compiler,"check",str(main)],capture_output=True,text=True,timeout=10)
        assert result.returncode!=0 and any(word in (result.stdout+result.stderr).lower() for word in ("field","interface","private","unknown type","not found")),(label,result)
        print(label,"rejected")
    main.write_text('import "Prom.wang" as prom;\nfn main(){ const r:prom.Registry=prom.NewRegistry(); Assert(prom.CounterInc(r,"x","X",Map.New())); Assert(prom.RenderBounded(r).Ok); }\n')
    subprocess.run([compiler,"check","--ownership",str(main)],check=True,timeout=10)
    subprocess.run([compiler,"run",str(main)],check=True,timeout=10)
print("Opaque checked registry: 4 rejected + 1 valid consumer")

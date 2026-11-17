#!/usr/bin/env python3
"""Build the checked-in source bundle using the SDK supplied by MGU Store."""
import pathlib,zipfile,subprocess,sys,shutil,os
root=pathlib.Path(__file__).resolve().parent
work=root/'.mario-build'
if work.exists(): shutil.rmtree(work)
work.mkdir(exist_ok=True)
with zipfile.ZipFile(root/'source.zip') as z:
    for item in z.infolist():
        target=(work/item.filename).resolve()
        if os.path.commonpath([str(target),str(work.resolve())]) != str(work.resolve()): raise ValueError('Unsafe archive path')
    z.extractall(work)
sdk=root/'oap-sdk'
if not sdk.exists(): raise SystemExit('MGU Store must supply the owner unit SDK')
link=work/'oap-sdk'
if not link.exists(): link.symlink_to(sdk,target_is_directory=True)
subprocess.run([sys.executable,str(work/'kit/tools/build.py'),'mario_msport'],cwd=work,check=True)
shutil.copytree(work/'dist',root/'dist',dirs_exist_ok=True)

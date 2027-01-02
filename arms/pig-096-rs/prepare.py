# SPDX-License-Identifier: Apache-2.0
import os
import shutil
import tarfile

from buffon.arms import manifest
from buffon.arms.prepare_pig import stage_extension_paths, warm_cache


def prepare(ws, arm, base):
    # Stage the fixture inside the workspace, then unpack the vendored crates into it and point CARGO_HOME at an
    # offline config: the official run has no network, so the Cargo cell must build from the vendored sources.
    stage_extension_paths(ws, arm)
    fixture = os.path.join(ws.root, "fixtures", "extensions-rs-pigo")
    vendor = os.path.join(fixture, "vendor")
    if not os.path.isdir(vendor):
        with tarfile.open(os.path.join(manifest.ROOT, "fixtures", "extensions-rs-pigo", "vendor.tar.gz")) as t:
            t.extractall(fixture, filter="data")
    cargo_home = arm.vars.get("shared_dir") or os.path.join(ws.root, "shared")
    cargo_home = os.path.join(cargo_home, "cargo-home")
    os.makedirs(cargo_home, exist_ok=True)
    with open(os.path.join(cargo_home, "config.toml"), "w") as f:
        f.write('[source.crates-io]\nreplace-with = "vendored-sources"\n\n[source.vendored-sources]\ndirectory = %s\n\n[net]\noffline = true\n' % __import__("json").dumps(vendor.replace(os.sep, "/")))
    warm_cache(ws, arm)

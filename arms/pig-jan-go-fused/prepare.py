# SPDX-License-Identifier: Apache-2.0
import os

from buffon.arms.manifest import ROOT
from buffon.arms.prepare_pig import ensure_source, fused_binary


def prepare(ws, arm, base):
    ensure_source(ws, arm, base)
    fused_binary(ws, arm, base, os.path.join(ROOT, "fixtures", "extensions-go-pigo", "pig-ext10.yaml"))

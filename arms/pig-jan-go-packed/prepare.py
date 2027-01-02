# SPDX-License-Identifier: Apache-2.0
from buffon.arms.prepare_pig import ensure_source, warm_cache


def prepare(ws, arm, base):
    ensure_source(ws, arm, base)
    warm_cache(ws, arm)

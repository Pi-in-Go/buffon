from buffon.arms.prepare_opencode import native_binary

# sha256 of bin/opencode in each platform package of @opencode/cli 2.0.29 (@opencode/cli-linux-x64, @opencode/cli-darwin-arm64, ...; the non-baseline x64 builds, which need AVX2).
NATIVE = {
    "linux-x64": "bf3ddd8cf109662af4653847461b6e557dc3cf5b1595af72bfea8dbc837f9f6a",
    "linux-arm64": "e29b27b0ac43d013952c163ad1162c5fed9cf1f5155ecb4dfa66bc3d4321458e",
    "darwin-x64": "7e155f26d0e3878dd5e8c6936db25e50c433758b8ee04d090d310babfd75c5bb",
    "darwin-arm64": "78c50eaf4820dfbd04fb4124aef1102abc80e794a6534ee14fec4a29e1f0c830",
}


def prepare(ws, arm, base):
    native_binary(ws, arm, "@opencode/cli-{platform}", NATIVE)

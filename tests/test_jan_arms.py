# SPDX-License-Identifier: Apache-2.0
"""The January extension arms and their fixtures: the pi-blood plain-JS set, the current-SDK Go factories, the derived pigs, and the offline source-checkout rule."""
import importlib.util
import os
import pathlib
import re
import shutil
import subprocess
import tempfile
import types
import unittest
from unittest import mock

from buffon.arms import manifest, prepare_pig
from buffon.arms.install import InstallError
from buffon.fixtures import benchext
from buffon.workloads import overhead

ROOT = manifest.ROOT
GO_FIXTURES = os.path.join(ROOT, "fixtures", "extensions-go-pigo")
BLOOD_FIXTURES = os.path.join(ROOT, "fixtures", "extensions-blood-js")
GO_SDK = "github.com/Pi-in-Go/PiG/extensions/sdk"


def read(path):
    with open(path) as f:
        return f.read()


def prepare_module(arm_id):
    path = os.path.join(ROOT, "arms", arm_id, "prepare.py")
    spec = importlib.util.spec_from_file_location(f"test_prepare_{arm_id.replace('-', '_')}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Fixtures(unittest.TestCase):
    def test_the_ten_blood_files_are_the_typescript_template_with_only_the_any_annotation_removed(self):
        template = read(benchext.TEMPLATE_PATH)
        self.assertEqual(template.count(": any"), 1)
        self.assertEqual(sorted(os.listdir(BLOOD_FIXTURES)), [f"bench-ext-{n:02d}.js" for n in range(1, 11)])
        for n in range(1, 11):
            text = read(os.path.join(BLOOD_FIXTURES, f"bench-ext-{n:02d}.js"))
            self.assertEqual(text, template.replace(": any", "").replace("{{NN}}", f"{n:02d}"), n)
            self.assertNotIn(": any", text)

    def test_the_go_factories_use_the_current_sdk_and_differ_only_by_their_number(self):
        self.assertIn(f"require {GO_SDK} v0.0.0", read(os.path.join(GO_FIXTURES, "go.mod")))
        self.assertNotIn("github.com/MichaelKinsy/PiG", read(os.path.join(GO_FIXTURES, "go.mod")))
        self.assertIn(f'sdk "{GO_SDK}"', read(os.path.join(GO_FIXTURES, "benchext", "benchext.go")))
        bodies = set()
        for n in range(1, 11):
            text = read(os.path.join(GO_FIXTURES, "factory", f"bench-ext-{n:02d}", "extension.go"))
            self.assertIn(f'sdk "{GO_SDK}"', text)
            self.assertNotIn("github.com/MichaelKinsy/PiG", text)
            bodies.add(re.sub(r"(?<=bench-ext-)\d{2}|(?<=benchext)\d{2}|(?<=New\()\"\d{2}\"", "NN", text))
        self.assertEqual(len(bodies), 1)
        yaml = read(os.path.join(GO_FIXTURES, "pig-ext10.yaml"))
        self.assertIn("extensionRealization: fused", yaml)
        for n in range(1, 11):
            self.assertIn(f"local:factory/bench-ext-{n:02d}", yaml)
            self.assertTrue(os.path.isdir(os.path.join(GO_FIXTURES, "factory", f"bench-ext-{n:02d}")))


class Arms(unittest.TestCase):
    def test_the_go_packed_arm_derives_from_pig_jan_and_lists_the_ten_current_sdk_factories(self):
        arm = manifest.load_arm("pig-jan-go-packed")
        self.assertEqual((arm.install_kind, arm.base), ("derive", "pig-jan"))
        self.assertFalse(arm.loads_template())
        self.assertFalse(arm.runs_by_default)
        self.assertEqual(arm.spec["runtime"]["go"], "1.27.5")
        self.assertEqual(arm.env["PIG_HOME"], "{shared_dir}/pig-home")
        self.assertEqual(arm.env["PIG_SDK_GO_ROOT"], "{source_dir}/extensions/sdk")
        self.assertEqual(arm.extension_spec, {"default": False, "paths": ["fixtures/extensions-go-pigo/factory/bench-ext-*"], "processes": 1})
        own = arm.extension_paths()
        self.assertEqual([os.path.basename(p) for p in own], [f"bench-ext-{n:02d}" for n in range(1, 11)])
        self.assertEqual(len(set(own)), 10)
        ctx = types.SimpleNamespace(work=os.path.join(tempfile.mkdtemp(), "work"))
        self.assertEqual(overhead.sweep_extensions(ctx, arm, 5), own[:5])
        with self.assertRaisesRegex(overhead.Skip, "lists 10 extensions: it cannot load 50"):
            overhead.sweep_extensions(ctx, arm, 50)

    def test_the_go_fused_arm_derives_from_pig_jan_and_embeds_the_same_ten(self):
        arm = manifest.load_arm("pig-jan-go-fused")
        self.assertEqual((arm.install_kind, arm.base), ("derive", "pig-jan"))
        self.assertFalse(arm.runs_by_default)
        self.assertEqual(arm.extension_spec, {"default": False, "embedded": True, "processes": 0})
        self.assertEqual(arm.extension_paths(), [])
        ctx = types.SimpleNamespace(work=os.path.join(tempfile.mkdtemp(), "work"))
        self.assertEqual(overhead.sweep_extensions(ctx, arm, 10), [])
        with self.assertRaisesRegex(overhead.Skip, "built into the binary, 10 of them: it cannot load 5"):
            overhead.sweep_extensions(ctx, arm, 5)
        yaml = os.path.join(ROOT, "fixtures", "extensions-go-pigo", "pig-ext10.yaml")
        from buffon.arms.prepare_pig import yaml_slots
        self.assertEqual(yaml_slots(yaml), [f"bench-ext-{n:02d}" for n in range(1, 11)])

    def test_the_ts_arm_derives_from_pig_jan_and_uses_the_generated_node_packed_set(self):
        arm = manifest.load_arm("pig-jan-ts")
        self.assertEqual((arm.install_kind, arm.base), ("derive", "pig-jan"))
        self.assertTrue(arm.loads_template())
        self.assertFalse(arm.runs_by_default)
        self.assertEqual(arm.extension_spec, {"default": False, "processes": 1, "host": "node"})
        self.assertEqual(arm.extension_paths(), [])
        self.assertEqual(arm.env["PIG_HOME"], "{shared_dir}/pig-home")
        self.assertIn("{extensions}", arm.modes["print"])
        ctx = types.SimpleNamespace(work=os.path.join(tempfile.mkdtemp(), "work"))
        generated = overhead.sweep_extensions(ctx, arm, 10)
        self.assertEqual([os.path.basename(p) for p in generated], [f"bench-ext-{n:02d}.ts" for n in range(1, 11)])
        self.assertEqual(read(generated[0]), benchext.render(1))

    def test_the_blood_extension_arm_is_a_standalone_artifact_with_the_base_blood_binary(self):
        base, arm = manifest.load_arm("blood-jan"), manifest.load_arm("blood-jan-ext")
        self.assertEqual(arm.install_kind, "artifact")
        self.assertIsNone(arm.base)
        self.assertEqual(arm.spec["artifact"], base.spec["artifact"])
        self.assertEqual(arm.spec["artifact"]["linux-x64"]["sha256"], "d41fa6a73319d5c118472e641d0ab6ef7a2397ed30020efff84b2a3b4e6234b8")
        self.assertEqual(arm.spec["artifact"]["linux-x64"]["checksums"], "https://github.com/arhen/pi-blood/releases/download/v0.1.14-alpha/pi-blood-linux-x86_64.tar.gz.sha256")
        self.assertEqual(arm.pi_extensions, "native")
        self.assertFalse(arm.loads_template())
        self.assertFalse(arm.runs_by_default)
        self.assertTrue(os.path.exists(arm.writer_path()))
        self.assertIn("{extensions}", arm.modes["print"])
        self.assertIn("{extensions}", arm.modes["rpc"])
        self.assertEqual(arm.extension_spec["paths"], [f"fixtures/extensions-blood-js/bench-ext-{n:02d}.js" for n in range(1, 11)])
        own = arm.extension_paths()
        self.assertEqual([os.path.basename(p) for p in own], [f"bench-ext-{n:02d}.js" for n in range(1, 11)])
        self.assertTrue(all(os.path.isfile(p) for p in own))
        ctx = types.SimpleNamespace(work=os.path.join(tempfile.mkdtemp(), "work"))
        self.assertEqual(overhead.sweep_extensions(ctx, arm, 5), own[:5])
        with self.assertRaisesRegex(overhead.Skip, "lists 10 extensions: it cannot load 50"):
            overhead.sweep_extensions(ctx, arm, 50)

    def test_the_release_pig_arms_pin_published_archives_and_derive_ts_and_go_sets(self):
        expected = {
            "pig-095": ("0.9.5", "0529a6ddf72a20d13c813df8cdfcafb66640238c3bf22d1c479cf0f302a975fd", "1.9.0"),
            "pig-096": ("0.9.6", "1f94b8cba88cba51cb620e077482bc95d82583877d52d1236f20112a0eb38a42", "1.10.0"),
        }
        for base_id, (ver, sha, pi_ver) in expected.items():
            base = manifest.load_arm(base_id)
            self.assertEqual(base.install_kind, "artifact")
            self.assertFalse(base.runs_by_default)
            self.assertEqual(base.version, ver)
            self.assertEqual(base.spec["artifact"]["linux-x64"]["sha256"], sha)
            self.assertEqual(base.spec["version_check"]["contains"], pi_ver)

            ts = manifest.load_arm(f"{base_id}-ts")
            self.assertEqual((ts.install_kind, ts.base), ("derive", base_id))
            self.assertTrue(ts.loads_template())
            self.assertFalse(ts.runs_by_default)
            self.assertEqual(ts.extension_spec, {"default": False, "processes": 1, "host": "node"})
            self.assertEqual(ts.env["PIG_HOME"], "{shared_dir}/pig-home")

            go_arm = manifest.load_arm(f"{base_id}-go")
            self.assertEqual((go_arm.install_kind, go_arm.base), ("derive", base_id))
            self.assertFalse(go_arm.loads_template())
            self.assertFalse(go_arm.runs_by_default)
            self.assertEqual(go_arm.spec["runtime"]["go"], "1.27.5")
            self.assertEqual(go_arm.env["PIG_HOME"], "{shared_dir}/pig-home")
            self.assertNotIn("PIG_SDK_GO_ROOT", go_arm.env)
            self.assertEqual(go_arm.extension_spec, {"default": False, "paths": ["fixtures/extensions-go-pigo/factory/bench-ext-*"], "processes": 1})
            self.assertEqual([os.path.basename(p) for p in go_arm.extension_paths()], [f"bench-ext-{n:02d}" for n in range(1, 11)])


class OfflineSource(unittest.TestCase):
    ENV = "BUFFON_SOURCE_REPO_PIG_JAN"

    def repo(self):
        root = tempfile.mkdtemp()
        self.addCleanup(lambda: shutil.rmtree(root, ignore_errors=True))
        env = {**os.environ, "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": "/dev/null",
               "GIT_AUTHOR_NAME": "Buffon Test", "GIT_AUTHOR_EMAIL": "test@example.invalid",
               "GIT_COMMITTER_NAME": "Buffon Test", "GIT_COMMITTER_EMAIL": "test@example.invalid"}
        def git(*args):
            return subprocess.run(["git", "-C", root, *args], check=True, capture_output=True, text=True, env=env).stdout.strip()
        subprocess.run(["git", "init", "-q", root], check=True, env=env)
        with open(os.path.join(root, "file"), "w") as f:
            f.write("one\n")
        git("add", "file")
        git("commit", "-qm", "one")
        head, tree = git("rev-parse", "HEAD"), git("rev-parse", "HEAD^{tree}")
        return root, head, tree

    def run_ensure(self, arm_id, ws, base, env):
        saved = os.environ.pop(self.ENV, None)
        self.addCleanup(lambda: saved is not None and os.environ.__setitem__(self.ENV, saved))
        with mock.patch.dict(os.environ, env):
            return prepare_pig.ensure_source(ws, types.SimpleNamespace(id=arm_id), base)

    def workspace(self):
        root = tempfile.mkdtemp()
        self.addCleanup(lambda: shutil.rmtree(root, ignore_errors=True))
        return types.SimpleNamespace(root=root)

    def base(self, head, tree, repo_env=ENV):
        return types.SimpleNamespace(id="pig-jan", spec={"source": {"repo_env": repo_env, "commit": head, "tree": tree}}, record={"commit": head, "tree": tree})

    def test_online_mode_uses_the_workspace_checkout_without_the_environment_variable(self):
        ws = self.workspace()
        head, tree = "a" * 40, "b" * 40
        src = os.path.join(ws.root, "src", "pig-jan")
        os.makedirs(src)
        for arm_id in ("pig-jan-go-packed", "pig-jan-go-fused"):
            self.assertEqual(self.run_ensure(arm_id, ws, self.base(head, tree), {}), src)

    def test_offline_mode_accepts_only_a_clean_checkout_at_the_base_commit_and_tree(self):
        repo, head, tree = self.repo()
        for arm_id in ("pig-jan-go-packed", "pig-jan-go-fused"):
            ws = self.workspace()
            src = self.run_ensure(arm_id, ws, self.base(head, tree), {self.ENV: repo})
            self.assertTrue(os.path.islink(src))
            self.assertEqual(os.path.realpath(src), os.path.realpath(repo))
            self.assertEqual(read(os.path.join(src, "file")), "one\n")

            with self.assertRaisesRegex(InstallError, "not a directory"):
                self.run_ensure(arm_id, self.workspace(), self.base(head, tree), {})
            with self.assertRaisesRegex(InstallError, "base pins"):
                self.run_ensure(arm_id, self.workspace(), self.base("c" * 40, tree), {self.ENV: repo})
            with self.assertRaisesRegex(InstallError, "base pins"):
                self.run_ensure(arm_id, self.workspace(), self.base(head, "d" * 40), {self.ENV: repo})
            nested = os.path.join(repo, "nested")
            os.mkdir(nested)
            with self.assertRaisesRegex(InstallError, "root of a Git checkout"):
                self.run_ensure(arm_id, self.workspace(), self.base(head, tree), {self.ENV: nested})
            os.rmdir(nested)

    def test_the_checkout_variable_comes_from_the_base_manifest(self):
        repo, head, tree = self.repo()
        env_name = "BUFFON_SOURCE_REPO_OTHER"
        saved = os.environ.pop(self.ENV, None)
        self.addCleanup(lambda: saved is not None and os.environ.__setitem__(self.ENV, saved))
        with mock.patch.dict(os.environ, {env_name: repo, self.ENV: os.path.join(repo, "missing")}):
            src = prepare_pig.ensure_source(self.workspace(), types.SimpleNamespace(id="pig-jan-go-packed"), self.base(head, tree, env_name))
        self.assertEqual(os.path.realpath(src), os.path.realpath(repo))

    def test_offline_mode_refuses_a_dirty_checkout(self):
        repo, head, tree = self.repo()
        with open(os.path.join(repo, "file"), "a") as f:
            f.write("two\n")
        for arm_id in ("pig-jan-go-packed", "pig-jan-go-fused"):
            with self.assertRaisesRegex(InstallError, "uncommitted changes"):
                self.run_ensure(arm_id, self.workspace(), self.base(head, tree), {self.ENV: repo})
        os.unlink(os.path.join(repo, "file"))
        with open(os.path.join(repo, "untracked"), "w") as f:
            f.write("x\n")
        for arm_id in ("pig-jan-go-packed", "pig-jan-go-fused"):
            with self.assertRaisesRegex(InstallError, "uncommitted changes"):
                self.run_ensure(arm_id, self.workspace(), self.base(head, tree), {self.ENV: repo})

    def test_prepare_wires_the_verified_checkout_into_the_warm_cache_and_fused_build(self):
        repo, head, tree = self.repo()
        packed, fused = prepare_module("pig-jan-go-packed"), prepare_module("pig-jan-go-fused")
        ws = self.workspace()
        base = self.base(head, tree)
        arm = types.SimpleNamespace(id="pig-jan-go-packed", vars={})
        saved = os.environ.pop(self.ENV, None)
        self.addCleanup(lambda: saved is not None and os.environ.__setitem__(self.ENV, saved))
        with mock.patch.dict(os.environ, {self.ENV: repo}), mock.patch.object(packed, "warm_cache") as warm:
            packed.prepare(ws, arm, base)
            warm.assert_called_once_with(ws, arm)
        ws = self.workspace()
        arm = types.SimpleNamespace(id="pig-jan-go-fused", vars={})
        seen = []
        with mock.patch.dict(os.environ, {self.ENV: repo}), mock.patch.object(fused, "fused_binary", side_effect=lambda *args: seen.append(args)) as build:
            fused.prepare(ws, arm, base)
            build.assert_called_once()
            self.assertEqual(build.call_args.args[3], os.path.join(ROOT, "fixtures", "extensions-go-pigo", "pig-ext10.yaml"))
            self.assertTrue(os.path.isfile(os.path.join(ws.root, "src", "pig-jan", "file")))
            self.assertEqual(seen[0][:3], (ws, arm, base))


class GoEnv(unittest.TestCase):
    """The Go child of fused builds sees a configured prepopulated module cache through a file-only proxy, while its own cache stays writable."""

    KEYS = ("BUFFON_GO_MODULE_CACHE", "GOMODCACHE", "GOPROXY", "GOSUMDB", "GONOSUMDB", "GOPRIVATE", "GONOPROXY", "GOINSECURE")

    def setUp(self):
        saved = {k: os.environ.pop(k, None) for k in self.KEYS}
        def restore():
            for k in self.KEYS:
                os.environ.pop(k, None)
                if saved[k] is not None:
                    os.environ[k] = saved[k]
        self.addCleanup(restore)
        self.root = tempfile.mkdtemp()
        self.addCleanup(lambda: shutil.rmtree(self.root, ignore_errors=True))
        self.ws = types.SimpleNamespace(root=self.root, plain_env=lambda arm: {"HOME": self.root}, cache=types.SimpleNamespace(offline=False), runtime=lambda name: os.path.join(self.root, "go", "bin"))
        self.arm = types.SimpleNamespace(id="pig-jan-go-fused", path_dirs=[])

    def test_online_mode_adds_no_proxy_even_when_a_module_cache_is_configured(self):
        source = os.path.join(self.root, "prepopulated")
        os.makedirs(os.path.join(source, "cache", "download"))
        os.environ["BUFFON_GO_MODULE_CACHE"] = source
        os.environ["GOPROXY"] = "https://proxy.example.invalid"
        env = prepare_pig.go_env(self.ws, self.arm)
        self.assertEqual(env["GOMODCACHE"], os.path.join(self.root, "go-cache", "pig-jan-go-fused", "mod"))
        self.assertEqual(env["GOCACHE"], os.path.join(self.root, "go-cache", "pig-jan-go-fused", "build"))
        self.assertNotIn("GOPROXY", env)

    def test_offline_mode_exposes_only_the_explicit_absolute_module_cache_as_a_file_proxy(self):
        source = os.path.join(self.root, "pre pop ulated")
        os.makedirs(os.path.join(source, "cache", "download"))
        os.environ["BUFFON_GO_MODULE_CACHE"] = source
        os.environ["GOPROXY"] = "https://proxy.example.invalid"
        os.environ["GOPRIVATE"] = "example.invalid/private"
        os.environ["GONOPROXY"] = "example.invalid/private"
        os.environ["GOSUMDB"] = "sum.example.invalid"
        os.environ["GONOSUMDB"] = "example.invalid/private"
        os.environ["GOINSECURE"] = "example.invalid"
        self.ws.cache.offline = True
        env = prepare_pig.go_env(self.ws, self.arm)
        self.assertEqual(env["GOMODCACHE"], os.path.join(self.root, "go-cache", "pig-jan-go-fused", "mod"))
        self.assertEqual(env["GOPROXY"], pathlib.Path(source).resolve().as_uri() + "/cache/download")
        for key in ("GOPRIVATE", "GONOPROXY", "GOSUMDB", "GONOSUMDB", "GOINSECURE"):
            self.assertNotIn(key, env)

    def test_offline_mode_ignores_a_relative_or_unset_module_cache(self):
        self.ws.cache.offline = True
        os.environ["BUFFON_GO_MODULE_CACHE"] = "relative/modcache"
        self.assertNotIn("GOPROXY", prepare_pig.go_env(self.ws, self.arm))
        os.environ.pop("BUFFON_GO_MODULE_CACHE")
        self.assertNotIn("GOPROXY", prepare_pig.go_env(self.ws, self.arm))
        os.environ["GOPROXY"] = "file://" + os.path.join(self.root, "proxy")
        self.assertNotIn("GOPROXY", prepare_pig.go_env(self.ws, self.arm))


if __name__ == "__main__":
    unittest.main()

#!/usr/bin/env python3
"""
Self-check for the Codex bundle generator.

Runs generate.py into a temp folder and validates the output with the standard
tomllib parser: every custom agent is valid TOML with name/description/
developer_instructions, config.toml has the primary instructions and [agents].

Usage:
  python test_generate.py
Exit code 0 = PASS, non-zero = FAIL.
"""
import importlib.util
import os
import subprocess
import sys
import tempfile
import tomllib

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
GENERATE = os.path.join(HERE, "generate.py")


def load_generator():
    spec = importlib.util.spec_from_file_location("codex_generate", GENERATE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def fail(msg):
    print("FAIL: " + msg)
    sys.exit(1)


def main():
    gen = load_generator()
    primary, subagents = gen.collect_agents(REPO)
    skill_root = os.path.join(REPO, "skills")
    expected_skills = sum(
        1 for n in os.listdir(skill_root)
        if os.path.isdir(os.path.join(skill_root, n))
        and os.path.isfile(os.path.join(skill_root, n, "SKILL.md"))
    )

    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "bundle")
        proc = subprocess.run(
            [sys.executable, GENERATE, "--repo", REPO, "--out", out],
            capture_output=True, text=True,
        )
        if proc.returncode != 0:
            fail("generator exited %d\n%s\n%s" % (proc.returncode, proc.stdout, proc.stderr))

        # AGENTS.md
        if not os.path.isfile(os.path.join(out, "AGENTS.md")):
            fail("AGENTS.md missing from bundle")

        # config.toml
        cfg_path = os.path.join(out, ".codex", "config.toml")
        if not os.path.isfile(cfg_path):
            fail("config.toml missing")
        with open(cfg_path, "rb") as f:
            cfg = tomllib.load(f)
        if not cfg.get("developer_instructions", "").strip():
            fail("config.toml: empty developer_instructions")
        if not isinstance(cfg.get("agents"), dict) or cfg["agents"].get("enabled") is not True:
            fail("config.toml: [agents] enabled is not true")

        # subagents
        agents_dir = os.path.join(out, ".codex", "agents")
        files = sorted(n for n in os.listdir(agents_dir) if n.endswith(".toml"))
        if len(files) != len(subagents):
            fail("expected %d agent files, found %d" % (len(subagents), len(files)))
        for name in files:
            with open(os.path.join(agents_dir, name), "rb") as f:
                data = tomllib.load(f)
            for key in ("name", "description", "developer_instructions"):
                if not data.get(key):
                    fail("%s: missing or empty %s" % (name, key))
            if data["name"] + ".toml" != name:
                fail("%s: name %r does not match filename" % (name, data["name"]))

        # skills
        skills_dir = os.path.join(out, ".agents", "skills")
        got_skills = sum(
            1 for n in os.listdir(skills_dir)
            if os.path.isfile(os.path.join(skills_dir, n, "SKILL.md"))
        )
        if got_skills != expected_skills:
            fail("expected %d skills, found %d" % (expected_skills, got_skills))

    print("PASS: Codex bundle valid "
          "(subagents=%d, skills=%d, config ok)" % (len(subagents), expected_skills))
    return 0


if __name__ == "__main__":
    sys.exit(main())

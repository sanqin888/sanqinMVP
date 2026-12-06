"""Offline renderer for a single exact first-install sudoers command grant.

The output is a *review candidate*, never an installation mechanism or an
execution permit. sudoers grants the exact argv for as long as the rule remains
installed; it does NOT provide a one-use token or automatic expiry.
"""
import argparse
import re
import sys

USER = "ubuntu"
INTERPRETER = "/usr/bin/python3"
BOOTSTRAP = "/opt/sanq/install-bootstrap/"
INSTALLER = "/ops/release/install_minimal_executor.py"
COMMANDS = {"submit": "installation-submit",
             "manual-submit": "installation-manual-submit",
            "evidence": "installation-evidence-query"}


def _hex(value, length):
    if type(value) is not str or re.fullmatch("[a-f0-9]{" + str(length) + "}", value) is None:
        raise ValueError("expected exact lowercase hexadecimal identity")
    return value


def fixed_command(source_sha, retention_id, purpose):
    """Literal VM command contract; live sudo 1.9.9 visudo checks are separate."""
    source = _hex(source_sha, 40)
    retained = _hex(retention_id, 64)
    if type(purpose) is not str or purpose not in COMMANDS:
        raise ValueError("unsupported sudoers purpose")
    return (INTERPRETER + " -I -S -B " + BOOTSTRAP + source + INSTALLER
            + " " + COMMANDS[purpose] + " --source-sha " + source
            + " --retention-id " + retained)


def render(source_sha, retention_id, purpose):
    """No wildcards or regex: one exact source/retention/operation tuple only."""
    command = fixed_command(source_sha, retention_id, purpose)
    return ("# SanQ FI-MAC candidate only; not installed and not a one-use token.\n"
            "# Revoke this exact-argv grant after the separately approved window.\n"
            "# Do not merge with broad NOPASSWD rules or replace cloud-init sudo.\n"
            + USER + " ALL=(root) NOPASSWD: " + command + "\n")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--purpose", required=True, choices=tuple(COMMANDS))
    parser.add_argument("--source-sha", required=True)
    parser.add_argument("--retention-id", required=True)
    arguments_list = sys.argv[1:] if argv is None else argv
    flags = [part.partition("=")[0] for part in arguments_list if part.startswith("--")]
    if len(flags) != len(set(flags)):
        parser.error("duplicate options are not accepted")
    try:
        arguments = parser.parse_args(arguments_list)
        values = render(arguments.source_sha, arguments.retention_id, arguments.purpose)
    except ValueError as error:
        parser.error(str(error))
    sys.stdout.write(values)
    return 0


if __name__ == "__main__":
    sys.exit(main())

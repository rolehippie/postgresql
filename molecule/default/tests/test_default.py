import os
import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ["MOLECULE_INVENTORY_FILE"]
).get_hosts("all")


def test_is_installed(host):
    pkg = host.package("postgresql-client-common")
    assert pkg.is_installed


def test_running_and_enabled(host):
    svc = host.service("postgresql")
    assert svc.is_running
    assert svc.is_enabled


def test_is_listening(host):
    assert host.socket("unix:///var/run/postgresql/.s.PGSQL.5432").is_listening

"""
Tests for the CloudFront function, which needs Node.js to run.
"""

import json
import os
import subprocess

import pytest

ROUTER = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                      "cloudfront", "router.js")

SITE = "https://ditd-codes.org"


def route(uri, host="ditd-codes.org"):
    """
    Return the address redirected to, or the file which would be fetched.
    """
    with open(ROUTER, encoding="utf-8") as handle:
        source = handle.read()
    event = {"request": {"method": "GET", "uri": uri, "querystring": {},
                         "headers": {"host": {"value": host}}}}
    script = "{}\nconsole.log(JSON.stringify(handler({})));".format(source, json.dumps(event))
    result = subprocess.run(["node", "-"], input=script, capture_output=True, text=True,
                            timeout=20, env={"PATH": os.environ["PATH"]})
    assert result.returncode == 0, result.stderr
    response = json.loads(result.stdout)
    if "statusCode" in response:
        assert response["statusCode"] == 301
        return response["headers"]["location"]["value"]
    return response["uri"]


@pytest.mark.parametrize("uri, expected", [
    ("/", "/index.html"),
    ("/HJAA/", "/HJAA/index.html"),
    ("/HA--/", "/HA--/index.html"),
    ("/----/", "/----/index.html"),
    ("/trials/2027-01-projects/", "/trials/2027-01-projects/index.html"),
    ("/style.css", "/style.css"),
    ("/404.html", "/404.html"),
    ("/hjax/", "/hjax/index.html"),
])
def test_files_are_found(uri, expected):
    assert route(uri) == expected


@pytest.mark.parametrize("uri, expected", [
    ("/HJAA", "/HJAA/"),
    ("/hjaa", "/HJAA/"),
    ("/hJa-/", "/HJA-/"),
    ("/specification", "/specification/"),
])
def test_addresses_are_put_right(uri, expected):
    assert route(uri) == SITE + expected


@pytest.mark.parametrize("host", ["ditd-codes.com", "www.ditd-codes.com", "www.ditd-codes.org"])
def test_other_hosts_go_to_the_site_in_one_step(host):
    assert route("/", host) == SITE + "/"
    assert route("/hjaa", host) == SITE + "/HJAA/"
    assert route("/style.css", host) == SITE + "/style.css"


def test_redirects_stay_on_the_site():
    assert route("//example.com/x") == SITE + "//example.com/x/"
    assert route("//example.com/x", "ditd-codes.com") == SITE + "//example.com/x/"

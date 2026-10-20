"""Merge FIBO Business Entities (BE), one quarterly release, into one Turtle file, as
rdf/fibo-be.ttl: every BE module, without the regional AllBE-* aggregators. The modules
they import from other FIBO domains (FND etc.) are left out, to keep the example to BE.

The module list comes from the edmcouncil/fibo repository at the release's tag
(master_<release>), the modules themselves from spec.edmcouncil.org, so their
owl:versionIRI names the release.

Usage, from the root of this repository:

    python tools/fibo_merge.py 2026Q2 rdf/fibo-be.ttl

The releases are listed at https://github.com/edmcouncil/fibo/releases (tags named
master_2026Q2 etc.). Needs rdflib.
"""

import json
import sys
import urllib.request

import rdflib

SPEC = "https://spec.edmcouncil.org/fibo/ontology/master/%s/"
TREE = "https://api.github.com/repos/edmcouncil/fibo/git/trees/master_%s?recursive=1"


def fetch(url, accept):
    req = urllib.request.Request(url, headers={"Accept": accept, "User-Agent": "fibo_merge.py"})
    return urllib.request.urlopen(req, timeout=60).read()


def be_modules(release):
    """The paths of the BE modules at the release's tag, eg BE/Trusts/Trusts.rdf"""
    tree = json.loads(fetch(TREE % release, "application/vnd.github+json"))
    if tree.get("truncated"):
        sys.exit("The repository listing came back truncated: list BE/ another way")
    return sorted(x["path"] for x in tree["tree"]
                  if x["path"].startswith("BE/") and x["path"].endswith(".rdf")
                  and not x["path"].startswith("BE/AllBE-"))


def merge(release, out):
    paths = be_modules(release)
    merged = rdflib.Graph()
    for path in paths:
        g = rdflib.Graph().parse(data=fetch(SPEC % release + path, "application/rdf+xml"), format="xml")
        merged += g
        for prefix, ns in g.namespaces():
            merged.bind(prefix, ns, override=False)
    merged.serialize(out, format="turtle")
    print("%d modules, %d triples -> %s" % (len(paths), len(merged), out))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    merge(sys.argv[1], sys.argv[2])

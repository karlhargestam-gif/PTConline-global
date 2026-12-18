#!/usr/bin/env python3
"""Load the four Forerunner courses."""

from forerunner_courses import YT, int1, int2, int3, reviews
from load_exhorter_courses import dump

EXPECTED = [
    "NV8Etkmg2bw", "iZICXoVfzBI", "ra8xwPVNLEw", "KOUV7mWDI34", "VpbWbyx1008",
    "0uf-PgW7rqE", "b0GhR-2kPKI", "zebxH-5o-SQ", "JqOqJlFF_eU", "kOYy8iCfIJ4",
    "SW5SBKc65w4", "BSipS-znHFA", "vvF_dFXppi0", "Hm3JodBR-vs", "QJOju5Dw0V0",
    "YvoWDXNDJgs", "bVFW3wbi9pk", "6smGew7dGto", "q9yp1ZXbsEg", "dpny22k_7uk", "Gab04dPs_uA",
    "gIorXcloIac", "UjGPHF5A6Po", "eAvYmE2YYIU", "edcqUu_BtN0", "d0A6Uchb1F8", "kE6SZ1ogOVU",
    "RSK36cHbrk0", "XzWpa0gcPyo", "9cSC9uobtPM", "JydNSlufRIs", "MkETkRv9tG8",
    "z6cWEcqxhlI", "G_OlRWGLdnw", "_OLezoUvOEQ", "cFEwV77n1Ng", "_unHmAf7INk", "Vb24Lk1Oh5M",
    "oNNZO9i1Gjc", "JQhkWmFJKnA", "oiVAbkINtRU",
    "6md638smQd8", "JlZKIPO136c", "fglsbcGSr3A", "FJsiwOB0Pvg", "ej_6dVdJSIU",
    "Yl8Tc2uz7M0", "xSsQAJm1rHc", "T03TbsSmnR8", "yiHf8klCCc4", "oE9qqW1-BkU",
    "3Zx3PeGevxA", "1b53W0m7I24", "h1iHdze5Ea4", "tEBc2SSW04", "5nvVVcYD-0w", "QpnIrbq2bKo",
    "6Vh_kKNV-Hc",
]


if __name__ == "__main__":
    built = [int1(), int2(), int3(), reviews()]
    if sorted(YT) != sorted(EXPECTED) or len(YT) != len(EXPECTED):
        raise SystemExit("youtube mismatch\nmissing %s\nextra %s\ngot %s" % (
            [item for item in EXPECTED if item not in YT],
            [item for item in YT if item not in EXPECTED],
            YT,
        ))
    for course in built:
        dump(course)
        print(course["id"], course["code"])

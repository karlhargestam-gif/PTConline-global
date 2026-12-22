#!/usr/bin/env python3
"""Load MDP101 into the step player."""

from load_exhorter_courses import dump
from mdp101 import YT, mdp101

EXPECTED = [
    "hf6ihVyd-6s", "jT_q9-el6uk", "hOKtHYL4khM", "Fnv6TDIFH4s", "YMS5QNI4ABU", "8gYVJwrfl3U", "dLIabZc0O4c",
    "qyx5V0X5ndY", "NSK90H8snM0", "HcbGQY0qmOc", "gAmK4d7s0bs", "4gbYFLL5BRg", "uM1RD-9XNm8", "F0ScXH319co",
    "TSg2UCr-gaM", "EUQif48etjs", "Kqf_cUaTSBM", "G6dj7YleD50",
    "c7BWTQInkVo", "TUJyp5tiTFs", "uFRIIA9oAHA", "l-jpc1pU-_w",
    "zy84Y3tvpns", "tdqz2DCkisQ",
    "qwFZGk6PD0g", "7bGSOOfzktM", "YW0H2fm8AqY", "4PzNBwD4Eec", "zt9v_ontY2U",
    "JoIhtgdB7KU", "R5F6udgO8Lk", "wK0WGniMPCU",
    "rfPIcVoA2AI", "qofmPJTJrYI", "mMTQbAHgJTc", "mMYWnOYmBf0",
    "ZH6xPVNgQoE", "niAiPjLIuQM", "EIghOzIZFkE",
    "4sdC5E5n-VE", "9gD1SJQSIu4", "r0lW5Yb19No",
    "RGA_fCVPZOM", "NAMAPhR80Wk", "eG6Gs7DCwE8", "EAejvnV5PxU", "odqKjhCwWu8",
    "7Odo3TmaY4A", "_Q_YFr94p0Y", "UfJcj46K8L8", "pVa_VyCcMnk", "EMRd84DoTqQ",
    "0uLhaq5hcsU", "JhJrL-nDZZ4", "j9V4HYiHk9w", "y8bx27rRZB0", "XZ5rkA8GcDs",
    "_0cbWH6cMnk", "oCrSl8_RcTo", "_NWoev-HBiw", "_65TFsfu5ZY", "I1udN6OShf4", "l_jqWujFuJo",
    "aJ9CljsH5HY", "ktwgJL7xg5Y", "99F9WAYTSNY", "L9PCOZ8CNAI",
    "sFJIxGm_Oc4",
    "GbOM2-a9TFI", "4EgWXFZWRHc", "HP0ueLwVB94",
]


if __name__ == "__main__":
    course = mdp101()
    if YT != EXPECTED:
        missing = [item for item in EXPECTED if item not in YT]
        extra = [item for item in YT if item not in EXPECTED]
        raise SystemExit("youtube mismatch missing=%s extra=%s" % (missing, extra))
    dump(course)
    kinds = {}
    for unit in course["units"]:
        for chap in unit["chapters"]:
            for act in chap["activities"]:
                kind = (act.get("body") or {}).get("kind")
                kinds[kind] = kinds.get(kind, 0) + 1
    print(course["id"], "chapters", len(course["units"][0]["chapters"]), kinds)

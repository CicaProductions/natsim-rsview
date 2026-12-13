import re

with open("./researches.txt", "r") as f:
    od = list(filter(lambda x: "----" not in x, f.read().splitlines()))


def join(x):
    ret = ""
    for y in x:
        ret += y
    return ret


def ISN(s):
    s = str(s).strip().upper()
    if not s:
        return None
    s = s.replace(",", "")

    # Define magnitude multipliers
    multipliers = {
        "%": 0.01,
        "K": 1000,
        "M": 1000000,
        "B": 1000000000,
        "T": 1000000000000,
        "QA": 1000000000000000,
        "QI": 1000000000000000000,
        "SX": 1000000000000000000000,
    }

    # Get the list of suffixes for the regex pattern
    suffix_pattern = "|".join(multipliers.keys())

    # Use regular expression to find numbers with optional suffixes
    match = re.fullmatch(rf"(\d+\.?\d*)\s*({suffix_pattern})", s)

    if match:
        number_part = float(match.group(1))
        suffix = match.group(2)
        return number_part * multipliers[suffix]

    # Fallback for standard numbers with no suffixes
    try:
        if "." in s:
            return float(s)
        else:
            return int(s)
    except ValueError:
        return None


def map_to_int(x):
    ret = []
    flret = []
    for y in x:
        if y == "none":
            ret.append(0)
            flret.append(0)
            continue
        if "fl" in y:
            flret.append(int(y.lstrip("fl")))
            ret.append(0)
            continue
        ret.append(ISN(y))
        flret.append(0)
    return ret, flret


data = []
for line in od:
    ld = line.split("|")
    nd = [join(ld[0].split(",")[1:])]
    nd += map_to_int(ld[1].split(":")[1].lower().strip(" upg").split(", "))
    nd.append(ISN(ld[2].lower().strip(": cost").replace("none", "0")))
    data.append(nd)
print(data)

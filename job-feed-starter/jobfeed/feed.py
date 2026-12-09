"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

# def normalize_city(city):
#     c = city.strip()
#     return CITY_ALIASES.get(c, c.title())

def normalize_city(city):
    c = " ".join(city.split())  
    return CITY_ALIASES.get(c.lower(), c.title())

# def min_years(experience):
#     """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
#     e = experience.lower()
#     if "fresher" in e or "intern" in e:
#         return 0
#     nums = re.findall(r"\d+", e)
#     return int(nums[-1]) if nums else None

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = (experience or "").lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def _clean(text):
    return " ".join(text.split()).lower()

# def dedupe(jobs):
#     """Remove the same post listed twice (same company + title + city)."""
#     seen, out = set(), []
#     for j in jobs:
#         k = (j["company"], j["title"], j["city"])
#         if k not in seen:
#             seen.add(k)
#             out.append(j)
#     return out

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city), ignoring case."""
    seen, out = set(), []
    for j in jobs:
        k = (_clean(j["company"]), _clean(j["title"]), normalize_city(j["city"]).lower())
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Clean, filter and sort jobs. Filters are ANDed; None/blank means 'no filter'. Newest first."""
    wanted = normalize_city(city) if city and city.strip() else None
    needle = role_contains.strip().lower() if role_contains and role_contains.strip() else None
    out = []
    for j in dedupe(jobs):
        if fresher_only and not is_fresher(j):
            continue
        j = dict(j, city=normalize_city(j["city"]))
        if wanted and j["city"] != wanted:
            continue
        if needle and needle not in j["title"].lower():
            continue
        out.append(j)
    return sorted(out, key=lambda j: j.get("posted_on") or "", reverse=True)  # stable: ties keep input order  
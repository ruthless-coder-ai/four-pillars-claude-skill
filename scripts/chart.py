#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Four Pillars (BaZi) chart calculator — English output.

Examples:
  python3 chart.py --date 1990-03-15 --time 14:30 --gender F \
      --longitude -73.9 --utc-offset -5          # New York, EST
  python3 chart.py --date 1995-08-20 --time 15:00 --gender F \
      --longitude 13.4 --utc-offset 2            # Berlin, summer time (CEST)
  python3 chart.py --date 1990-03-15 --gender M   # birth time unknown (3 pillars)

Arguments:
  --date        Birth date YYYY-MM-DD (Gregorian; add --lunar for Chinese lunar)
  --time        Birth time HH:MM, 24h local clock time (omit = unknown)
  --gender      M/F (needed for the 10-year luck cycles; direction of the
                cycle sequence depends on birth sex by traditional convention)
  --longitude   Birth place longitude, east positive / west negative
  --utc-offset  UTC offset of the birth clock IN EFFECT AT BIRTH, in hours
                (mind historical daylight saving time: New York summer = -4,
                winter = -5; Berlin summer = 2, winter = 1; London summer = 1)
  --lunar       Date given is Chinese lunar calendar
  --leap        Lunar leap month
  --sect        Late-night (23:00-01:00) day-boundary school: 2 = day pillar
                stays on the same day (default), 1 = rolls to the next day
"""
import argparse
import json
import math
import sys
from datetime import datetime, timedelta

try:
    from lunar_python import Solar, Lunar
except ImportError:
    print(json.dumps({"error": "Missing dependency. Run: pip install lunar-python"}))
    sys.exit(1)

GAN_EN = {"甲": "Yang Wood", "乙": "Yin Wood", "丙": "Yang Fire", "丁": "Yin Fire",
          "戊": "Yang Earth", "己": "Yin Earth", "庚": "Yang Metal", "辛": "Yin Metal",
          "壬": "Yang Water", "癸": "Yin Water"}
GAN_ELEMENT = {g: e.split()[1] for g, e in GAN_EN.items()}
GAN_POLARITY = {g: e.split()[0] for g, e in GAN_EN.items()}
ZHI_EN = {"子": ("Water", "Rat"), "丑": ("Earth", "Ox"), "寅": ("Wood", "Tiger"),
          "卯": ("Wood", "Rabbit"), "辰": ("Earth", "Dragon"), "巳": ("Fire", "Snake"),
          "午": ("Fire", "Horse"), "未": ("Earth", "Goat"), "申": ("Metal", "Monkey"),
          "酉": ("Metal", "Rooster"), "戌": ("Earth", "Dog"), "亥": ("Water", "Pig")}

# The "Ten Gods" translated as relatable archetypes (traditional CN in comments)
ARCHETYPE = {"比肩": "Friend",        # peer, independence
             "劫财": "Rival",         # bold competitor
             "食神": "Artist",        # gentle creativity, enjoyment
             "伤官": "Maverick",      # brilliant, rule-breaking talent
             "正财": "Steady Wealth", # salary, prudence; conventional spouse star (M)
             "偏财": "Windfall",      # ventures, opportunity
             "正官": "Authority",     # structure, career rank; conventional spouse star (F)
             "七杀": "Challenger",    # pressure, drive
             "正印": "Mentor",        # support, learning, protection
             "偏印": "Sage"}          # unconventional insight

_SHENG = {"木": "火", "火": "土", "土": "金", "金": "水", "水": "木"}
_KE = {"木": "土", "土": "水", "水": "火", "火": "金", "金": "木"}
_WX_CN = {"甲": "木", "乙": "木", "丙": "火", "丁": "火", "戊": "土",
          "己": "土", "庚": "金", "辛": "金", "壬": "水", "癸": "水"}


def archetype_of(day_gan, other_gan):
    me, other = _WX_CN[day_gan], _WX_CN[other_gan]
    same = GAN_POLARITY[day_gan] == GAN_POLARITY[other_gan]
    if other == me:
        cn = "比肩" if same else "劫财"
    elif _SHENG[me] == other:
        cn = "食神" if same else "伤官"
    elif _KE[me] == other:
        cn = "偏财" if same else "正财"
    elif _KE[other] == me:
        cn = "七杀" if same else "正官"
    else:
        cn = "偏印" if same else "正印"
    return ARCHETYPE[cn]


# ---- Notable stars (shen sha) ----
_TIANYI = {"甲": "丑未", "戊": "丑未", "庚": "丑未", "乙": "子申", "己": "子申",
           "丙": "亥酉", "丁": "亥酉", "壬": "卯巳", "癸": "卯巳", "辛": "午寅"}
_GROUP = {z: g for g in ("申子辰", "寅午戌", "巳酉丑", "亥卯未") for z in g}
_TAOHUA = {"申子辰": "酉", "寅午戌": "卯", "巳酉丑": "午", "亥卯未": "子"}
_YIMA = {"申子辰": "寅", "寅午戌": "申", "巳酉丑": "亥", "亥卯未": "巳"}
_HUAGAI = {"申子辰": "辰", "寅午戌": "戌", "巳酉丑": "丑", "亥卯未": "未"}
_YANGREN = {"甲": "卯", "丙": "午", "戊": "午", "庚": "酉", "壬": "子"}
_WENCHANG = {"甲": "巳", "乙": "午", "丙": "申", "戊": "申", "丁": "酉",
             "己": "酉", "庚": "亥", "辛": "子", "壬": "寅", "癸": "卯"}

JIE_EN = {"立春": "Start of Spring", "惊蛰": "Awakening of Insects", "清明": "Clear and Bright",
          "立夏": "Start of Summer", "芒种": "Grain in Ear", "小暑": "Minor Heat",
          "立秋": "Start of Autumn", "白露": "White Dew", "寒露": "Cold Dew",
          "立冬": "Start of Winter", "大雪": "Major Snow", "小寒": "Minor Cold",
          "冬至": "Winter Solstice", "夏至": "Summer Solstice"}

LUNAR_MONTH_NUM = {"正": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6,
                   "七": 7, "八": 8, "九": 9, "十": 10, "冬": 11, "腊": 12}


def stars(day_gan, year_zhi, day_zhi, all_zhi, pillar_names):
    found = []

    def hit(targets, name, note):
        for z, pos in zip(all_zhi, pillar_names):
            if z in targets:
                entry = {"star": name, "location": f"{pos} pillar ({ZHI_EN[z][1]})", "meaning": note}
                if entry not in found:
                    found.append(entry)

    hit(_TIANYI.get(day_gan, ""), "Nobleman Star",
        "helpful people appear at critical moments; trouble tends to resolve")
    for base in (year_zhi, day_zhi):
        g = _GROUP.get(base)
        if not g:
            continue
        hit(_TAOHUA[g], "Peach Blossom", "charm and romantic magnetism")
        hit(_YIMA[g], "Travel Horse", "movement: relocation, travel, job changes")
        hit(_HUAGAI[g], "Canopy Star", "artistic, philosophical, comfortable in solitude")
    if day_gan in _YANGREN:
        hit(_YANGREN[day_gan], "Blade", "intense drive; channel it, avoid recklessness")
    if day_gan in _WENCHANG:
        hit(_WENCHANG[day_gan], "Scholar Star", "quick learner; luck with study, exams, writing")
    return found


def equation_of_time(day_of_year):
    b = 2 * math.pi * (day_of_year - 81) / 364.0
    return 9.87 * math.sin(2 * b) - 7.53 * math.cos(b) - 1.5 * math.sin(b)


def stem_json(gan, day_gan, role=None):
    return {"char": gan, "element": GAN_EN[gan],
            "archetype": role or archetype_of(day_gan, gan)}


def pillar_json(gan_zhi, day_gan, hide_gan, role=None):
    zhi = gan_zhi[1]
    return {
        "ganzhi": gan_zhi,
        "stem": stem_json(gan_zhi[0], day_gan, role),
        "branch": {"char": zhi, "element": ZHI_EN[zhi][0], "animal": ZHI_EN[zhi][1],
                   "hidden_stems": [stem_json(g, day_gan) for g in hide_gan]},
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--date", required=True)
    p.add_argument("--time", default=None)
    p.add_argument("--gender", default=None)
    p.add_argument("--lunar", action="store_true")
    p.add_argument("--leap", action="store_true")
    p.add_argument("--longitude", type=float, default=None)
    p.add_argument("--utc-offset", type=float, default=None)
    p.add_argument("--sect", type=int, default=2, choices=(1, 2))
    args = p.parse_args()

    y, m, d = (int(x) for x in args.date.split("-"))
    time_known = args.time is not None
    hh, mm = (int(x) for x in args.time.split(":")) if time_known else (12, 0)

    notes = []

    if args.lunar:
        lm = -m if args.leap else m
        solar = Lunar.fromYmdHms(y, lm, d, hh, mm, 0).getSolar()
        notes.append(f"Lunar date {y}-{'leap ' if args.leap else ''}{m}-{d} "
                     f"converted to Gregorian {solar.toYmd()}")
        y, m, d = solar.getYear(), solar.getMonth(), solar.getDay()

    clock_dt = datetime(y, m, d, hh, mm)
    used_dt = clock_dt

    solar_time_info = None
    if args.longitude is not None and time_known:
        if args.utc_offset is None:
            print(json.dumps({"error": "--utc-offset is required when --longitude is given "
                              "(the UTC offset of the birth clock, including any daylight "
                              "saving time in effect at birth)"}))
            sys.exit(1)
        lon_min = (args.longitude - args.utc_offset * 15.0) * 4.0
        eot_min = equation_of_time(clock_dt.timetuple().tm_yday)
        used_dt = clock_dt + timedelta(minutes=lon_min + eot_min)
        solar_time_info = {
            "clock_time": clock_dt.strftime("%Y-%m-%d %H:%M"),
            "longitude_correction_min": round(lon_min, 1),
            "equation_of_time_min": round(eot_min, 1),
            "true_solar_time": used_dt.strftime("%Y-%m-%d %H:%M"),
            "why": "The chart uses local solar time, not clock time; the hour pillar "
                   "follows the sun's actual position at the birthplace.",
        }
        if used_dt.date() != clock_dt.date():
            notes.append("Solar-time correction moved the birth across midnight; the day "
                         "pillar follows the corrected time.")

    if time_known:
        minutes = used_dt.hour * 60 + used_dt.minute
        for boundary_h in range(1, 25, 2):
            diff = abs(minutes - boundary_h * 60)
            diff = min(diff, 1440 - diff)
            if diff <= 15:
                notes.append(
                    f"The corrected birth time is only ~{diff} min from a two-hour-block "
                    f"boundary ({boundary_h % 24}:00). The hour pillar is borderline — "
                    "consider showing both possible charts.")
                break
        if used_dt.hour >= 23 or used_dt.hour < 1:
            notes.append(
                "Born in the 23:00-01:00 block. Using the school where the day pillar "
                f"stays on the {'same' if args.sect == 2 else 'next'} day (sect={args.sect}); "
                "another school would assign a different day pillar.")

    solar_obj = Solar.fromYmdHms(used_dt.year, used_dt.month, used_dt.day,
                                 used_dt.hour, used_dt.minute, 0)
    lunar = solar_obj.getLunar()
    ec = lunar.getEightChar()
    ec.setSect(args.sect)
    day_gan = ec.getDayGan()

    # Solar-term boundary check (year pillar flips at Start of Spring, month
    # pillars at each "major" term — not on Jan 1)
    for jq in (lunar.getPrevJie(), lunar.getNextJie()):
        jd = jq.getSolar()
        jq_dt = datetime(jd.getYear(), jd.getMonth(), jd.getDay(), jd.getHour(), jd.getMinute())
        gap_h = abs((used_dt - jq_dt).total_seconds()) / 3600
        if gap_h <= 48:
            en = JIE_EN.get(jq.getName(), jq.getName())
            which = "year AND month pillars" if jq.getName() == "立春" else "month pillar"
            notes.append(
                f"Birth is only ~{gap_h:.0f}h from the solar term '{en}' "
                f"({jq_dt.strftime('%Y-%m-%d %H:%M')}), where the {which} switch(es). "
                "Double-check the birth time; being off by hours could change the chart.")

    pillars = {
        "year": pillar_json(ec.getYear(), day_gan, ec.getYearHideGan()),
        "month": pillar_json(ec.getMonth(), day_gan, ec.getMonthHideGan()),
        "day": pillar_json(ec.getDay(), day_gan, ec.getDayHideGan(), role="Day Master"),
    }
    if time_known:
        pillars["hour"] = pillar_json(ec.getTime(), day_gan, ec.getTimeHideGan())
    else:
        notes.append("Birth time unknown: only three pillars cast. The hour pillar "
                     "(children, later life, fine detail) is unavailable — say so honestly.")

    element_counts = {"Wood": 0, "Fire": 0, "Earth": 0, "Metal": 0, "Water": 0}
    for pi in pillars.values():
        element_counts[GAN_ELEMENT[pi["ganzhi"][0]]] += 1
        element_counts[ZHI_EN[pi["ganzhi"][1]][0]] += 1

    all_zhi = [pi["ganzhi"][1] for pi in pillars.values()]

    result = {
        "input": {
            "gregorian_birth": f"{y}-{m:02d}-{d:02d}",
            "birth_time": args.time if time_known else "unknown",
            "gender": args.gender or "not provided",
            "chinese_zodiac": ZHI_EN[ec.getYear()[1]][1],
            "zodiac_note": "Zodiac year follows the solar calendar here: it changes at "
                           "Start of Spring (~Feb 4), not on Jan 1 or Chinese New Year's Day.",
        },
        "true_solar_time": solar_time_info,
        "four_pillars": pillars,
        "day_master": {"char": day_gan, "element": GAN_EN[day_gan]},
        "element_counts_main": element_counts,
        "month_branch_season": {"char": ec.getMonth()[1],
                                "element": ZHI_EN[ec.getMonth()[1]][0]},
        "void_branches": ec.getDayXunKong(),
        "notable_stars": stars(day_gan, pillars["year"]["ganzhi"][1],
                               pillars["day"]["ganzhi"][1], all_zhi, list(pillars.keys())),
        "notes": notes,
    }

    gender = (args.gender or "").strip().lower()
    if gender in ("m", "male", "man", "男", "1"):
        gender_code = 1
    elif gender in ("f", "female", "woman", "女", "0"):
        gender_code = 0
    else:
        gender_code = None
        notes.append("No gender provided: the 10-year luck cycles were not calculated "
                     "(their direction traditionally depends on birth sex; offer to run "
                     "either direction if the user prefers).")

    if gender_code is not None:
        yun = ec.getYun(gender_code)
        birth_year = y
        cycles = []
        now = datetime.now()
        current_dayun = None
        for dy in yun.getDaYun():
            gz = dy.getGanZhi()
            entry = {"years": f"{dy.getStartYear()}-{dy.getEndYear()}",
                     "age_approx": f"{max(dy.getStartYear() - birth_year, 0)}-{dy.getEndYear() - birth_year}"}
            if gz:
                entry.update({"ganzhi": gz, "stem_element": GAN_EN[gz[0]],
                              "stem_archetype": archetype_of(day_gan, gz[0]),
                              "branch_element": ZHI_EN[gz[1]][0]})
            else:
                entry["ganzhi"] = "(before first cycle)"
            cycles.append(entry)
            if dy.getStartYear() <= now.year <= dy.getEndYear():
                current_dayun = dy
        result["ten_year_cycles"] = {
            "first_cycle_starts": yun.getStartSolar().toYmd(),
            "direction": "forward" if yun.isForward() else "reverse",
            "cycles": cycles,
        }

        if current_dayun is not None:
            cur = {"current_cycle": current_dayun.getGanZhi() or "(before first cycle)",
                   "cycle_years": f"{current_dayun.getStartYear()}-{current_dayun.getEndYear()}"}
            years_out = []
            for ln in current_dayun.getLiuNian():
                if now.year - 1 <= ln.getYear() <= now.year + 3:
                    gz = ln.getGanZhi()
                    item = {"year": ln.getYear(), "ganzhi": gz,
                            "stem_element": GAN_EN[gz[0]],
                            "stem_archetype": archetype_of(day_gan, gz[0]),
                            "branch_animal": ZHI_EN[gz[1]][1]}
                    if ln.getYear() == now.year:
                        item["months"] = [
                            {"lunar_month": LUNAR_MONTH_NUM.get(lm.getMonthInChinese(),
                                                                lm.getMonthInChinese()),
                             "ganzhi": lm.getGanZhi(),
                             "stem_element": GAN_EN[lm.getGanZhi()[0]],
                             "stem_archetype": archetype_of(day_gan, lm.getGanZhi()[0])}
                            for lm in ln.getLiuYue()]
                        item["months_note"] = ("Months follow solar terms, starting ~Feb 4; "
                                               "lunar_month 1 ≈ Feb 4-Mar 5, 2 ≈ Mar 6-Apr 4, etc.")
                    years_out.append(item)
            cur["annual_cycles"] = years_out
            result["current_outlook"] = cur

    print(json.dumps(result, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()

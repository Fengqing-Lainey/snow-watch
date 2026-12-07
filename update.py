import json
import urllib.parse
import urllib.request
import datetime
import pathlib

# Reference monitoring points, not forecasts for every part of each scenic area.
LOCATIONS = [
    ('龙王山', 30.38, 119.40, 1587),
    ('莫干山', 30.607, 119.866, 700),
    ('长白山·天池', 42.006, 128.057, 2189),
    ('黄山·光明顶', 30.13, 118.17, 1860),
    ('庐山·牯岭', 29.57, 115.98, 1164),
]

results = []
for name, lat, lon, elev in LOCATIONS:
    params = urllib.parse.urlencode(dict(
        latitude=lat, longitude=lon, elevation=elev,
        timezone='Asia/Shanghai', forecast_days=5,
        hourly='temperature_2m,snowfall,snow_depth'))
    request = urllib.request.Request(
        'https://api.open-meteo.com/v1/forecast?' + params,
        headers={'User-Agent': 'PersonalSnowWatch/1.0'})
    with urllib.request.urlopen(request, timeout=35) as response:
        data = json.load(response)
    hourly = data['hourly']
    days = []
    for date in sorted(set(t[:10] for t in hourly['time']))[:5]:
        indices = [i for i, t in enumerate(hourly['time']) if t.startswith(date)]
        snowfall = sum(float(hourly['snowfall'][i] or 0) for i in indices)
        depth = max((float(hourly['snow_depth'][i] or 0) * 100 for i in indices), default=0)
        minimum = min(float(hourly['temperature_2m'][i]) for i in indices)
        days.append(dict(date=date, snow_cm=round(snowfall, 1),
                         max_snow_depth_cm=round(depth, 1), min_temp_c=round(minimum, 1)))
    results.append(dict(name=name, model_elevation_m=data.get('elevation'), days=days))

output = dict(updated_at=datetime.datetime.now(
    datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec='minutes'),
    locations=results)
pathlib.Path(__file__).with_name('forecast.json').write_text(
    json.dumps(output, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print('Updated forecast.json for', len(results), 'locations')

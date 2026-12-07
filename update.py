import json, urllib.parse, urllib.request, datetime, pathlib
LOCATIONS=[('龙王山',30.38,119.40,1587),('莫干山',30.607,119.866,700)]
results=[]
for name,lat,lon,elev in LOCATIONS:
    params=urllib.parse.urlencode(dict(latitude=lat,longitude=lon,elevation=elev,timezone='Asia/Shanghai',forecast_days=5,hourly='temperature_2m,snowfall,snow_depth'))
    req=urllib.request.Request('https://api.open-meteo.com/v1/forecast?'+params,headers={'User-Agent':'PersonalSnowWatch/1.0'})
    with urllib.request.urlopen(req,timeout=35) as response: data=json.load(response)
    h=data['hourly']; days=[]
    for date in sorted(set(t[:10] for t in h['time']))[:5]:
        ix=[i for i,t in enumerate(h['time']) if t.startswith(date)]
        snow=sum(float(h['snowfall'][i] or 0) for i in ix)
        depth=max([float(h['snow_depth'][i] or 0)*100 for i in ix],default=0)
        minimum=min(float(h['temperature_2m'][i]) for i in ix)
        days.append(dict(date=date,snow_cm=round(snow,1),max_snow_depth_cm=round(depth,1),min_temp_c=round(minimum,1)))
    results.append(dict(name=name,model_elevation_m=data.get('elevation'),days=days))
out={'updated_at':datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec='minutes'),'locations':results}
pathlib.Path(__file__).with_name('forecast.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Updated forecast.json')

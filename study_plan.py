"""Print a bounded study schedule from the shipped curriculum, without network calls."""
from __future__ import annotations
import argparse
import json
from pathlib import Path


def validate(stages):
    seen=set()
    if not stages or len(stages)>100:
        raise ValueError('Use between one and 100 stages')
    for stage in stages:
        identifier=stage.get('id')
        if not isinstance(identifier,str) or not identifier or identifier in seen:
            raise ValueError('Stage IDs must be unique nonempty strings')
        hours=stage.get('hours')
        if isinstance(hours,bool) or not isinstance(hours,int) or not 1<=hours<=1000:
            raise ValueError('Stage hours must be an integer from one to 1000')
        title=stage.get('title')
        if not isinstance(title,str) or not title:
            raise ValueError('Each stage needs a title')
        required=stage.get('requires')
        if not isinstance(required,list) or any(not isinstance(item,str) or item not in seen for item in required):
            raise ValueError('Prerequisites must refer to earlier stages')
        seen.add(identifier)


def make_plan(stages,hours_per_week):
    validate(stages)
    if isinstance(hours_per_week,bool) or not isinstance(hours_per_week,int) or not 1<=hours_per_week<=40:
        raise ValueError('Choose between one and forty weekly hours')
    weeks=[]
    current=[]
    remaining=hours_per_week
    for stage in stages:
        outstanding=stage['hours']
        while outstanding:
            allocated=min(outstanding,remaining)
            current.append({'stage':stage['id'],'title':stage['title'],'hours':allocated})
            outstanding-=allocated
            remaining-=allocated
            if not remaining:
                weeks.append(current)
                current=[]
                remaining=hours_per_week
    if current:
        weeks.append(current)
    return weeks


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--hours-per-week',type=int,default=6)
    args=parser.parse_args()
    stages=json.loads((Path(__file__).parent/'curriculum.json').read_text())['lessons']
    try:
        plan=make_plan(stages,args.hours_per_week)
    except ValueError as error:
        parser.error(str(error))
    print('Planning estimates only. Slow down, repeat or skip work based on demonstrated understanding.')
    for number,week in enumerate(plan,1):
        print(f'Week {number:02}: '+ '; '.join(f"{item['hours']}h {item['stage']} {item['title']}" for item in week))
    return 0


if __name__=='__main__':
    raise SystemExit(main())

"""Refresh the public activity summary from GitHub's public contribution calendar."""
import json,subprocess
from pathlib import Path
user="RASKOLNIKOV10884498"
query="""query($login:String!) {
 user(login:$login) {
   repositories(privacy:PUBLIC,ownerAffiliations:OWNER,isFork:false){totalCount}
   contributionsCollection {contributionCalendar {weeks {contributionDays {date contributionCount}}}}
 }
}"""
data=json.loads(subprocess.check_output(["gh","api","graphql","-f","query="+query,"-f","login="+user]))["data"]["user"]
weeks=data["contributionsCollection"]["contributionCalendar"]["weeks"][-26:]
days=[d for w in weeks for d in w['contributionDays']]
n=sum(d['contributionCount'] for d in days)
active=sum(d['contributionCount']>0 for d in days)
stats=f"**{data['repositories']['totalCount']}** original public repositories · **{n:,}** contributions across **{active}** active days"
colors=['#202f46','#165361','#198d91','#45c4b0','#9bf3d3']
svg='<svg xmlns="http://www.w3.org/2000/svg" width="884" height="154" viewBox="0 0 884 154"><rect width="884" height="154" rx="12" fill="#0e1932"/>'
for i,w in enumerate(weeks):
 for j,d in enumerate(w['contributionDays']):
  c=d['contributionCount']
  color=colors[sum(c>=v for v in (1,3,6,10))]
  svg+=f'<rect x="{26+32*i}" y="{18+17*j}" width="28" height="14" rx="3" fill="{color}"><title>{d["date"]} · {c}</title></rect>'
Path('assets/activity.svg').write_text(svg+'</svg>\n')
readme=Path("README.md")
start,end="<!-- activity -->","<!-- end activity -->"
a,tail=readme.read_text().split(start)
_,b=tail.split(end)
readme.write_text(f"{a}{start}\n{stats}\n\n![GitHub contribution activity](assets/activity.svg)\n\n_GitHub calendar · {days[0]['date']} to {days[-1]['date']} · brighter cells indicate more contributions._\n{end}{b}")

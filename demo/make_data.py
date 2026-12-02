"""Writes sample.json: the demo board's data (made-up plans for Dec 2026 to Jun 2027, public events from a
Brooklyn events digest, holidays). The demo pins its clock to DEMO_TODAY in build.py so the views always look the same."""
import json
def c(id, name, month, size, cert, date=None, end=None, kind="", when="", who="", nxt="", notes="", status="active", plan="a", source=None, order=1, url=""):
    d = dict(name=name, plan=plan, status=status, month=month, date=date, endDate=end, size=size, cert=cert, kind=kind, when=when, who=who, next=nxt, notes=notes, url=url, order=order)
    if source: d["source"] = source
    return id, d
cards = dict([
 c("hp1","Holiday party","2026-12","local","locked","2026-12-14",order=5),
 c("founder","Founders' holiday party","2026-12","local","idea","2026-12-08",order=3),
 c("botan","Botanical gardens","2026-12","local","idea",when="Dec",who="Family",order=2),
 c("circus","Circus","2026-12","local","idea",when="Dec",who="Family",order=1),
 c("escape","Two-night escape","2026-12","weekend","likely","2026-12-27","2026-12-29",who="The two of us",nxt="Pick a place; line up a sitter",order=2),
 c("formal","Holiday formal","2026-12","local","booked","2026-12-12",who="The two of us",nxt="Book a babysitter",order=1),
 c("g-talk","Evening talk","2026-12","local","locked","2026-12-04",when="5:30 pm",source="Google Calendar",order=0),
 c("g-date","Date night","2026-12","local","locked","2026-12-17",when="7:30 pm",source="Google Calendar",order=0),
 c("g-hp2","Friends' holiday party","2026-12","local","locked","2026-12-19",when="2 pm",source="Google Calendar",order=0),
 c("g-hol","Holidays with family","2026-12","long","locked","2026-12-23","2026-12-27",source="Google Calendar",order=0),
 c("nye","New Year's in NYC","2026-12","local","locked","2026-12-31",who="Family",order=1),
 c("ski","Ski weekend","2027-01","weekend","idea",when="Jan 20-25",order=1),
 c("ski2","Ski weekend with Dad?","2027-01","weekend","idea",order=2),
 c("carib","Caribbean","2027-01","long","maybe",when="Late Jan",who="College friends",nxt="Float dates to the group",order=3),
 c("retreat","Week-long retreat","2027-01","long","idea",kind="class",when="7 days, weekly starts",nxt="Pick a week",order=2),
 c("tennis","Tennis camp","2027-01","weekend","idea",kind="class",when="Flexible",order=1),
 c("wood","Woodworking class","2027-01","local","idea",kind="class",when="Flexible",nxt="Pick a class date",order=1),
 c("ca","Colorado: skiing + hot springs","2027-02","long","locked","2027-02-06","2027-02-13",who="Family",nxt="Buy flights to Denver",order=1),
 c("warriors","Warriors game","2027-02","local","maybe",when="Feb or Mar",nxt="Pick one of the three games",order=1),
 c("bday","Birthday weekend","2027-03","weekend","locked","2027-03-19","2027-03-21",nxt="Decide: camping or a cabin",order=1),
 c("golf","Golf trip","2027-03","weekend","likely",when="Mid-March",who="Friends",order=1),
 c("boot","Leadership bootcamp","2027-03","long","idea","2027-03-01","2027-03-05",kind="class",nxt="Join the waitlist",order=2),
 c("wed1","Family wedding abroad","2027-04","long","likely",when="Mar / Apr, dates TBD",who="Family",nxt="Get the wedding dates",order=2),
 c("seminar","Leadership seminar","2027-04","long","idea","2027-04-18","2027-04-24",kind="class",order=3),
 c("wed2","Wedding in Chicago","2027-05","weekend","locked","2027-05-14","2027-05-16",nxt="Flights + hotel",order=1),
 c("italy","Portugal","2027-06","long","locked","2027-06-03","2027-06-12",who="Family",nxt="Book flights",order=1),
 c("philly","Philly trip","none","weekend","idea",order=1),
 c("sa","San Antonio trip","none","weekend","idea",order=2),
 c("spain","Northern Spain or Chile","none","long","idea",order=3),
 # digest picks
 c("d-barge","Bargemusic concert","2026-12","local","idea","2026-12-05",plan="*",status="suggested",source="Events digest, Dec 1",notes="2:00–3:00 pm · Bargemusic, Fulton Ferry Landing · free, first-come seating · all ages",url="https://brooklynbridgepark.org/",order=0),
 c("d-nature","Nature Journaling: Nests and Dreys","2026-12","local","idea","2026-12-05",plan="*",status="suggested",source="Events digest, Nov 29",notes="90 minutes · Brooklyn Bridge Park · free, 20 spots · adults",url="https://brooklynbridgepark.org/",order=0),
 c("d-design","Holiday Design Studio","2026-12","local","idea","2026-12-05","2026-12-06",plan="*",status="dropped",source="Events digest, Nov 29",notes="Brooklyn Museum, 12–4 pm both days. Ticketed craft tables; family-friendly.",url="https://www.brooklynmuseum.org/calendar",order=0),
 c("d-toy","Joy to the Borough toy giveaway","2026-12","local","idea","2026-12-13",plan="*",status="suggested",source="Events digest, Nov 29",notes="Brooklyn Museum lobby, 11 am–2 pm. Face painting. Drop off new toys any time before.",url="https://www.brooklynmuseum.org/calendar",order=0),
 c("d-water","Watercolor: dry brush","2026-12","local","idea","2026-12-13",kind="class",plan="*",status="dropped",source="Events digest, Nov 29",notes="Environmental Education Center · 25 spots, materials provided · ages 13+",url="https://brooklynbridgepark.org/",order=0),
 c("d-bso","Brooklyn Symphony: Majestic Fifths","2026-12","local","idea","2026-12-20",plan="*",status="suggested",source="Events digest, Nov 29",notes="Brooklyn Museum, 2–4 pm. Beethoven + Tchaikovsky. Adults or a sitter.",url="https://www.brooklynmuseum.org/calendar",order=0),
 c("d-duck","Duck Walk: winter birding","2027-01","local","idea","2027-01-10",plan="*",status="suggested",source="Events digest, Nov 29",notes="Brooklyn Bridge Park, free, all ages, 30 spots; preregister. Stroller-friendly.",url="https://brooklynbridgepark.org/",order=0),
])
hol=[("2026-12-25","Christmas Day"),("2027-01-01","New Year's Day"),("2027-01-18","Martin Luther King Jr. Day"),("2027-02-15","Presidents’ Day"),("2027-03-28","Easter Sunday"),("2027-05-09","Mother's Day"),("2027-05-31","Memorial Day"),("2027-06-19","Juneteenth"),("2027-06-20","Father's Day"),("2027-07-04","Independence Day")]
allDay=[dict(s=d,e=d,h=1,t=t) for d,t in hol]+[
 dict(s="2026-12-23",e="2027-01-01",h=0,t="School closed – winter recess"),
 dict(s="2027-02-08",e="2027-02-12",h=0,t="School closed – mid-winter recess"),
 dict(s="2026-12-13",e="2026-12-13",h=0,t="Tree shopping")]
timed=[dict(d="2026-12-04",h="18:00",t="Evening talk"),dict(d="2026-12-08",h="11:00",t="Coffee"),dict(d="2026-12-10",h="11:00",t="Dentist"),dict(d="2026-12-17",h="19:30",t="Date night"),dict(d="2026-12-15",h="09:00",t="Work call"),dict(d="2026-12-18",h="14:00",t="Catch-up")]
data=dict(cards=cards, plans={"a":{"name":"Base","order":0}},
  settings={"activePlan":"a","digestFeed":True,"rows":"size","showCalendar":True,"showSuggestions":True},
  mirror=dict(allDay=allDay,timed=timed,**{"from":"2026-12-01","to":"2027-08-01","syncedAt":"2026-12-02T15:00:00+00:00"}))
json.dump(data,open("sample.json","w"),indent=1)
print(len(cards),"cards")

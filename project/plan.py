# Online store project: single source of the activities, CPM numbers and the MS Project XML
from datetime import date, datetime, timedelta
from xml.sax.saxutils import escape

START = date(2027, 1, 4)  # Monday
T = [  # id, name, working days, predecessors
 ("A","Requirements Analysis",4,[]),
 ("B","UI/UX Design and Prototype",5,["A"]),
 ("C","Database Design",3,["A"]),
 ("D","Front-End Development",10,["B"]),
 ("E","Back-End Development",12,["C"]),
 ("F","Payment Gateway Integration",4,["E"]),
 ("G","Product Data Collection",5,["A"]),
 ("H","Product Content and Photos",4,["G"]),
 ("I","System Integration",3,["D","F","H"]),
 ("J","Testing and Bug Fixing",5,["I"]),
 ("K","Deployment and Launch",2,["J"]),
]
D = {t[0]:t[2] for t in T}
P = {t[0]:t[3] for t in T}
S = {k:[t[0] for t in T if k in t[3]] for k in D}
ES,EF,LS,LF = {},{},{},{}
for k,*_ in T:
    ES[k] = max([EF[p] for p in P[k]], default=0); EF[k] = ES[k]+D[k]
END = max(EF.values())
for k,*_ in reversed(T):
    LF[k] = min([LS[s] for s in S[k]], default=END); LS[k] = LF[k]-D[k]
TF = {k:LS[k]-ES[k] for k in D}

def paths(k="A"):
    if not S[k]: return [[k]]
    return [[k]+p for s in S[k] for p in paths(s)]
PATHS = paths()

def workday(n):  # n-th working day (0-based) from START, Mon-Fri
    d = START
    while n:
        d += timedelta(1)
        if d.weekday() < 5: n -= 1
    return d

def write_xml(out):
    uid = {t[0]:i+1 for i,t in enumerate(T)}
    day = lambda n: f"<WeekDay><DayType>{n}</DayType><DayWorking>{int(1<n<7)}</DayWorking>" + (
        "<WorkingTimes><WorkingTime><FromTime>08:00:00</FromTime><ToTime>12:00:00</ToTime></WorkingTime>"
        "<WorkingTime><FromTime>13:00:00</FromTime><ToTime>17:00:00</ToTime></WorkingTime></WorkingTimes>" if 1<n<7 else "") + "</WeekDay>"
    x = ['<?xml version="1.0" encoding="UTF-8"?><Project xmlns="http://schemas.microsoft.com/project">',
         f"<Name>Online Store Development</Name><Title>Online Store Development</Title><ScheduleFromStart>1</ScheduleFromStart><StartDate>{START}T08:00:00</StartDate>",
         "<CalendarUID>1</CalendarUID><MinutesPerDay>480</MinutesPerDay><MinutesPerWeek>2400</MinutesPerWeek><DaysPerMonth>20</DaysPerMonth>",
         "<Calendars><Calendar><UID>1</UID><Name>Standard</Name><IsBaseCalendar>1</IsBaseCalendar><WeekDays>",
         "".join(day(n) for n in range(1,8)), "</WeekDays></Calendar></Calendars><Tasks>"]
    for k,name,d,pred in T:
        x.append(f"<Task><UID>{uid[k]}</UID><ID>{uid[k]}</ID><Name>{escape(name)}</Name><Type>1</Type><OutlineLevel>1</OutlineLevel>"
                 f"<Start>{workday(ES[k])}T08:00:00</Start><Finish>{workday(EF[k]-1)}T17:00:00</Finish>"
                 f"<Duration>PT{d*8}H0M0S</Duration><DurationFormat>7</DurationFormat><ConstraintType>0</ConstraintType>")
        x += [f"<PredecessorLink><PredecessorUID>{uid[p]}</PredecessorUID><Type>1</Type><LinkLag>0</LinkLag></PredecessorLink>" for p in pred]
        x.append("</Task>")
    x.append("</Tasks></Project>")
    open(out,"w",encoding="utf-8").write("".join(x))

if __name__ == "__main__":
    write_xml("Online_Store.xml")
    print("Duration", END, "start", START, "finish", workday(END-1))
    for k,*_ in T: print(k, D[k], ES[k], EF[k], LS[k], LF[k], TF[k])
    for p in PATHS: print("-".join(p), sum(D[k] for k in p))

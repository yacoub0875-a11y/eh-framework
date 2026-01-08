import curses
def dashboard(s):
    s.addstr(1,2,"EH DASHBOARD")
    s.addstr(3,2,"Q to quit")
    while s.getch() not in [ord('q'),ord('Q')]: pass

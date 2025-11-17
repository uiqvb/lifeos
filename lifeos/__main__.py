import argparse

def handle_log_session(args):
    A=args.activity
    D=args.duration
    R=args.rating
    if R==None:
        R=""
    N=args.notes
    print(A+str(D)+R+N)
    

def main():
    parser=argparse.ArgumentParser(description="Tool for logging habits")
    subparsers=parser.add_subparsers(dest="command",required=True)
    log_session_parser=subparsers.add_parser("log-session",help="subcommand to log a session")
    log_session_parser.add_argument("--activity",type=str,required=True,help="activity you performed")
    log_session_parser.add_argument("--duration",type=int,required=True,help="time you performed activity for")
    log_session_parser.add_argument("--rating",type=int,choices=[1,2,3,4,5,6,7,8,9,10],required=False,default=None,help="rating you would give the activity from one to 10")
    log_session_parser.add_argument("--notes",type=str,default="",required=False,help="notes on activity")

 
    journal_parser=subparsers.add_parser("journal",help="subcommand to journal your thoughts")
    journal_parser.add_argument("--mood",type=str,required=False,help="feeling's you want to record at this time")
    journal_parser.add_argument("--text",type=str,required=False,help="text you want to record at this time")


    
    args=parser.parse_args()
    if args.command=="log-session":
        handle_log_session(args)
    elif args.command=="journal":
        print(args)
    





if __name__ == "__main__":
    main()

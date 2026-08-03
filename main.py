
from utils.parse_arg import parse_arg

def main():

    print("Select From The Followin Opotions:")

    print("1. Day Trader")
    print("2. Long Term Trader")
    print("3. Backtester")

    bot_type = input("\n Enter Your Choice (1,2,or 3): ")

    try:
        bot_type = int(bot_type)
        parse_arg(bot_type)
    except ValueError:
        print("This is not a number")

if __name__ == "__main__":
    main()



# if len(sys.argv) < 2:
#     print("You Must Sepecify The Task You Want To Run")
#     return

# bot_type = questionary.select(
#     "Select One:",
#     choices = [
#         constants.DAY_TRADER,
#         constants.LONG_TRADER,
#         constants.BACKTESTER
#     ],
#     default=constants.DAY_TRADER
# ).ask()

# bot_type = sys.argv[1]

import sys

def inr_to_usd(inr):
    usd = inr / 98
    return usd

if __name__ == "__main__":
    inr = float(sys.argv[1])
    print(inr_to_usd(inr))

import argparse 

parser = argparse.ArgumentParser(description='Demo For adding a flag')
parser.add_argument('--verbose', '-v', action='store_true', help='Enable verbose output')

args = parser.parse_args()
if args.verbose:
    print("Verbose mode is enabled.")
else:
    print("Verbose mode is disabled.")



# Usage --

# $ python Adding_Flag.py
# Verbose mode is Disabled
# $ python Adding_Flag.py -v
# Verbose mode is Enabled
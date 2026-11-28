import argparse
import sys
from pathlib import Path
import email
import email.policy

parser = argparse.ArgumentParser(description='Decode RFC 2047 encoded subject lines in a raw email message.')
parser.add_argument("file", nargs="?", help="Input file (default: standard input)")
args = parser.parse_args()
try:
    data = Path(args.file).read_text(encoding='utf-8-sig') if args.file else sys.stdin.read()
    message = email.message_from_string(data, policy=email.policy.default)
    if message['subject'] is None:
        raise ValueError('Message has no Subject header')
    print(message['subject'])
except (ValueError, OSError, ArithmeticError) as error:
    parser.exit(2, f"{error}\n")
